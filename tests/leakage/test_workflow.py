"""TEST-007 and TEST-008: exercise the public SDK and installed CLI."""

import hashlib
import importlib.util
import json
import os
from pathlib import Path
import subprocess
import sysconfig
import tempfile
import unittest


CUTOFF = "2026-12-05T09:00:00Z"
LATE = "2026-12-05T09:12:00Z"
FEATURES = ("account_status", "prior_contacts", "call_duration")
TIMINGS = (
    {"name": FEATURES[0], "available_at": "2026-12-05T08:55:00Z", "source": "synthetic account data"},
    {"name": FEATURES[1], "available_at": CUTOFF, "source": "synthetic contact data"},
    {"name": FEATURES[2], "available_at": LATE, "source": "synthetic call log"},
)


def cli(*args, check=False):
    name = "glassml-xai.exe" if os.name == "nt" else "glassml-xai"
    executable = Path(sysconfig.get_path("scripts")) / name
    return subprocess.run(
        [str(executable), *map(str, args)], capture_output=True, text=True, encoding="utf-8",
        timeout=20, check=check,
    )


def write_json(path, data):
    path.write_text(json.dumps(data), encoding="utf-8")
    return path


class ReplayInputs:
    def __init__(self, directory):
        self.directory = directory
        self.check = directory / "check.json"
        self.candidate = directory / "candidate.json"
        self.timing = directory / "timing.json"
        self.report = directory / "report.json"

    def save(self):
        return cli("check", "save", "--cutoff", CUTOFF, "--out", self.check)

    def set_candidate(self, version, names):
        write_json(self.candidate, {
            "schema_version": 1, "model_version": version, "required_features": list(names),
        })

    def set_timing(self, version, entries):
        write_json(self.timing, {
            "schema_version": 1, "model_version": version, "prediction_cutoff": CUTOFF,
            "features": entries,
        })

    def replay(self, report=None):
        return cli("check", "replay", "--check", self.check, "--candidate", self.candidate,
                   "--timing", self.timing, "--report", report or self.report)


class WorkflowTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.inputs = ReplayInputs(Path(self.temp.name))

    def test_saved_check_replays_four_cases_in_fresh_processes(self):
        saved = self.inputs.save()
        self.assertEqual(saved.returncode, 0, saved.stderr)
        missing = {"name": "prior_contacts", "reason": "missing_entry"}
        for variant, names, entries, verdict, code, violations, gaps in (
            ("clean", FEATURES[:2], TIMINGS[:2], "pass", 0, [], []),
            ("leaky", FEATURES, TIMINGS, "confirmed_leakage", 1, [TIMINGS[2]], []),
            ("inconclusive", FEATURES[:2], TIMINGS[:1], "inconclusive", 1, [], [missing]),
            ("mixed", FEATURES, (TIMINGS[0], TIMINGS[2]), "confirmed_leakage", 1, [TIMINGS[2]], [missing]),
        ):
            with self.subTest(variant=variant):
                self.inputs.set_candidate(variant, names)
                self.inputs.set_timing(variant, entries)
                first, second = (self.inputs.directory / f"{variant}-{index}.json" for index in range(2))
                for report in (first, second):
                    result = self.inputs.replay(report)
                    self.assertEqual(result.returncode, code, result.stderr)
                    data = json.loads(report.read_bytes())
                    self.assertEqual(data["model_version"], variant)
                    self.assertEqual(data["prediction_cutoff"], CUTOFF)
                    self.assertEqual(data["verdict"], verdict)
                    self.assertEqual(data["violations"], violations)
                    self.assertEqual(data["gaps"], gaps)
                    for role in ("check", "candidate", "timing"):
                        digest = hashlib.sha256(getattr(self.inputs, role).read_bytes()).hexdigest()
                        self.assertEqual(data["input_sha256"][role], digest)
                self.assertEqual(first.read_bytes(), second.read_bytes())

    def test_timing_gap_precedence_and_unrelated_feature(self):
        self.assertEqual(self.inputs.save().returncode, 0)
        self.inputs.set_candidate("candidate-v1", (FEATURES[2],))
        for index, entries, verdict, gaps in (
            (0, [{**TIMINGS[2], "source": 123}], "inconclusive", ["invalid_source"]),
            (1, [{**TIMINGS[2], "available_at": None}], "inconclusive", ["invalid_availability"]),
            (2, [TIMINGS[2], TIMINGS[2]], "inconclusive", ["duplicate_entries"]),
            (3, [{**TIMINGS[2], "available_at": "2026-12-05T09:00:00.000001Z"},
                 {"name": "extra", "source": 123}], "confirmed_leakage", []),
        ):
            with self.subTest(case=index):
                self.inputs.set_timing("candidate-v1", entries)
                output = self.inputs.directory / f"gap-{index}.json"
                status = self.inputs.replay(output)
                self.assertEqual(status.returncode, 1, status.stderr)
                report = json.loads(output.read_bytes())
                self.assertEqual(report["verdict"], verdict)
                self.assertEqual([gap["reason"] for gap in report["gaps"]], gaps)

    @unittest.skipUnless(importlib.util.find_spec("shap"), "requires the investigation extra")
    def test_explanation_and_export_feed_replay(self):
        import pandas as pd
        from sklearn.tree import DecisionTreeClassifier

        from glassml_xai import explain_prediction, export_candidate

        rows = []
        labels = []
        for index in range(64):
            label = (index // 2) % 2
            labels.append(label)
            rows.append((1 - label if index % 8 == 0 else label, index % 2, 30 + 90 * label + index % 5))
        data = pd.DataFrame(rows, columns=FEATURES)
        model = DecisionTreeClassifier(max_depth=1, random_state=42).fit(data.iloc[:48], labels[:48])
        references = dict(model_version="leaky-v1", evaluation_reference="synthetic64:eval",
                          row_reference="synthetic64:48", background_reference="synthetic64:train")
        row = data.iloc[[48]]
        background = data.iloc[:48]
        for label, probability in ((0, 1.0), (1, 0.0)):
            explanation = explain_prediction(
                model, row[list(reversed(FEATURES))], background=background[list(reversed(FEATURES))],
                selected_class=label, **references,
            )
            self.assertEqual(explanation["selected_class"], label)
            self.assertEqual(explanation["output_space"], "probability")
            self.assertEqual(explanation["selected_probability"], probability)
            self.assertEqual([item["name"] for item in explanation["attributions"]], list(FEATURES))
            self.assertAlmostEqual(explanation["baseline"], 0.5, delta=1e-6)
            values = [item["contribution"] for item in explanation["attributions"]]
            self.assertAlmostEqual(explanation["baseline"] + sum(values), probability, delta=1e-6)
            self.assertAlmostEqual(values[2], probability - 0.5, delta=1e-6)
            for key, value in references.items():
                self.assertEqual(explanation[key], value)
            self.assertEqual(explanation["background_rows"], 48)
            self.assertLessEqual(explanation["reconstruction_error"], 1e-6)
        self.assertEqual(export_candidate(model, model_version="leaky-v1", out=self.inputs.candidate), "leaky-v1")
        self.inputs.set_timing("leaky-v1", (TIMINGS[0], TIMINGS[2]))
        self.assertEqual(self.inputs.save().returncode, 0)
        status = self.inputs.replay()
        self.assertEqual(status.returncode, 1, status.stderr)
        self.assertEqual(json.loads(self.inputs.report.read_bytes())["verdict"], "confirmed_leakage")

        clean = DecisionTreeClassifier(max_depth=1, random_state=42).fit(data.iloc[:48, :2], labels[:48])
        export_candidate(clean, model_version="clean-v1", out=self.inputs.directory / "clean-candidate.json")
        clean_timing = write_json(self.inputs.directory / "clean-timing.json", {
            "schema_version": 1, "model_version": "clean-v1", "prediction_cutoff": CUTOFF, "features": TIMINGS[:2],
        })
        clean_report = self.inputs.directory / "clean-report.json"
        result = cli(
            "check", "replay", "--check", self.inputs.check,
            "--candidate", self.inputs.directory / "clean-candidate.json",
            "--timing", clean_timing, "--report", clean_report,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(json.loads(clean_report.read_bytes())["verdict"], "pass")

    @unittest.skipUnless(importlib.util.find_spec("shap"), "requires the investigation extra")
    def test_investigation_enforces_inclusive_limits(self):
        import numpy as np
        import pandas as pd
        from sklearn.tree import DecisionTreeClassifier

        from glassml_xai import GlassMLError, explain_prediction, export_candidate

        references = dict(model_version="tree", evaluation_reference="eval", row_reference="row",
                          background_reference="train")
        base = pd.DataFrame({"feature": [0, 1]})
        fitted = DecisionTreeClassifier().fit(base, ["no", "yes"])
        background = pd.concat([base] * 50)
        result = explain_prediction(fitted, base.iloc[[0]], background=background,
                                    selected_class="no", **references)
        self.assertEqual(result["background_rows"], 100)
        for invalid_background, label, expected in (
            (pd.concat([background, base.iloc[[0]]]), "no", "limit_exceeded"),
            (background, "unknown", "invalid_input"),
            (pd.DataFrame({"different": [0, 1]}), "no", "invalid_input"),
        ):
            with self.subTest(expected=expected):
                with self.assertRaises(GlassMLError) as failed:
                    explain_prediction(fitted, base.iloc[[0]], background=invalid_background,
                                       selected_class=label, **references)
                self.assertEqual(failed.exception.code, expected)

        for invalid_model in (
            DecisionTreeClassifier(),
            DecisionTreeClassifier().fit(base.to_numpy(), [0, 1]),
            DecisionTreeClassifier().fit(base, [[0, 0], [1, 1]]),
        ):
            with self.subTest(model=invalid_model):
                with self.assertRaises(GlassMLError) as failed:
                    explain_prediction(invalid_model, base.iloc[[0]], background=base,
                                       selected_class=0, **references)
                self.assertEqual(failed.exception.code, "invalid_input")

        for columns in (128, 129):
            named = pd.DataFrame(np.zeros((2, columns)), columns=[str(i) for i in range(columns)])
            fitted = DecisionTreeClassifier().fit(named, [0, 1])
            if columns == 128:
                result = explain_prediction(fitted, named.iloc[[0]], background=named,
                                            selected_class=1, **references)
                self.assertEqual(len(result["attributions"]), columns)
            else:
                with self.assertRaises(GlassMLError) as failed:
                    export_candidate(fitted, model_version="too-wide", out=self.inputs.candidate)
                self.assertEqual(failed.exception.code, "limit_exceeded")

        with self.assertRaises(GlassMLError) as failed:
            export_candidate(DecisionTreeClassifier().fit(base, [0, 1]),
                             model_version="x" * (1024 * 1024), out=self.inputs.candidate)
        self.assertEqual(failed.exception.code, "limit_exceeded")
        self.assertFalse(self.inputs.candidate.exists())

        # Alternating labels on a single ordered feature create a chain of splits.
        for depth in (16, 17):
            chain = pd.DataFrame({"feature": range(depth + 1)})
            fitted = DecisionTreeClassifier(random_state=42).fit(chain, (np.arange(len(chain)) % 2))
            self.assertEqual(fitted.tree_.max_depth, depth)
            if depth == 16:
                explain_prediction(fitted, chain.iloc[[0]], background=chain, selected_class=0, **references)
            else:
                with self.assertRaises(GlassMLError) as failed:
                    explain_prediction(fitted, chain.iloc[[0]], background=chain, selected_class=0, **references)
                self.assertEqual(failed.exception.code, "limit_exceeded")

        # A ten-bit parity fixture permits at least 513 leaves while staying below the depth limit.
        bits = np.arange(1024)[:, None] >> np.arange(10) & 1
        frame = pd.DataFrame(bits, columns=[f"bit-{i}" for i in range(10)])
        labels = bits.sum(axis=1) % 2
        for leaf_count in (512, 513):
            fitted = DecisionTreeClassifier(max_leaf_nodes=leaf_count, random_state=42).fit(frame, labels)
            self.assertEqual(fitted.tree_.node_count, 2 * leaf_count - 1)
            if leaf_count == 512:
                explain_prediction(fitted, frame.iloc[[0]], background=frame.iloc[:10],
                                   selected_class=0, **references)
            else:
                with self.assertRaises(GlassMLError) as failed:
                    explain_prediction(fitted, frame.iloc[[0]], background=frame.iloc[:10],
                                       selected_class=0, **references)
                self.assertEqual(failed.exception.code, "limit_exceeded")
