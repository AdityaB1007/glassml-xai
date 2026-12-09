"""TEST-009: verify that failures block CI and preserve report integrity."""

import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
from time import monotonic, sleep
import unittest

from test_workflow import CUTOFF, FEATURES, ReplayInputs, TIMINGS, cli


class FailureTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.inputs = ReplayInputs(Path(self.temp.name))
        self.assertEqual(self.inputs.save().returncode, 0)
        self.inputs.set_candidate("candidate-v1", FEATURES[:2])
        self.inputs.set_timing("candidate-v1", TIMINGS[:2])

    def test_invalid_envelopes_and_incompatible_bindings_are_safe(self):
        marker = "private-source-token-sentinel"
        initial = json.loads(self.inputs.timing.read_bytes())
        invalid = (
            (b"\xff", "invalid_input"),
            (b'{"schema_version": 1, "schema_version": 1}', "invalid_input"),
            (b'{"schema_version":true}', "invalid_input"),
            (b'{"schema_version":2}', "unsupported_version"),
            (json.dumps({**initial, "model_version": marker}).encode(), "incompatible_inputs"),
            (json.dumps({**initial, "prediction_cutoff": "2026-12-05T09:00:01Z"}).encode(),
             "incompatible_inputs"),
            (json.dumps({**initial, "features": [{"source": marker}]}).encode(), "invalid_input"),
            (json.dumps({**initial, "credential": marker}).encode(), "invalid_input"),
            (b'{"schema_version": 1, "features": [NaN]}', "invalid_input"),
        )
        for contents, error in invalid:
            with self.subTest(error=error, size=len(contents)):
                self.inputs.timing.write_bytes(contents)
                completed = self.inputs.replay()
                self.assertEqual(completed.returncode, 2)
                self.assertTrue(completed.stderr.startswith(f"{error}:"))
                self.assertNotIn(marker, completed.stderr)
                self.assertFalse(self.inputs.report.exists())

    def test_byte_count_includes_trailing_whitespace(self):
        original = self.inputs.timing.read_bytes()
        padded = original.ljust(1024 * 1024, b" ")
        self.inputs.timing.write_bytes(padded)
        self.assertEqual(self.inputs.replay().returncode, 0)
        self.inputs.timing.write_bytes(padded + b" ")
        next_report = self.inputs.directory / "too-large.json"
        completed = self.inputs.replay(next_report)
        self.assertEqual(completed.returncode, 2)
        self.assertIn("limit_exceeded:", completed.stderr)
        self.assertFalse(next_report.exists())

    def test_cardinality_at_limits_and_above(self):
        names = [f"feature-{index}" for index in range(128)]
        self.inputs.set_candidate("candidate-v1", names)
        entries = [
            {"name": name, "available_at": CUTOFF, "source": "fixture"}
            for name in names + [f"extra-{index}" for index in range(128)]
        ]
        self.inputs.set_timing("candidate-v1", entries)
        self.assertEqual(self.inputs.replay().returncode, 0)
        for index in range(2):
            with self.subTest(index=index):
                self.inputs.set_candidate("candidate-v1", names + (["overflow"] if index == 0 else []))
                self.inputs.set_timing("candidate-v1", entries + ([{"name": "overflow"}] if index == 1 else []))
                output = self.inputs.directory / f"overflow-{index}.json"
                result = self.inputs.replay(output)
                self.assertEqual(result.returncode, 2)
                self.assertIn("limit_exceeded:", result.stderr)
                self.assertFalse(output.exists())

    def test_occupied_or_unavailable_destination(self):
        original = b"previous output"
        self.inputs.report.write_bytes(original)
        occupied = self.inputs.replay()
        self.assertEqual(occupied.returncode, 2)
        self.assertIn("publication_failed:", occupied.stderr)
        self.assertEqual(self.inputs.report.read_bytes(), original)
        missing = self.inputs.directory / "missing-parent" / "report.json"
        self.assertEqual(self.inputs.replay(missing).returncode, 2)
        self.assertFalse(missing.exists())

    def test_directory_input_and_safe_cli_diagnostic(self):
        result = cli(
            "check", "replay", "--check", self.inputs.directory, "--candidate", self.inputs.candidate,
            "--timing", self.inputs.timing, "--report", self.inputs.report,
        )
        self.assertEqual(result.returncode, 2)
        self.assertIn("invalid_input:", result.stderr)
        arguments = cli("private-argument-value")
        self.assertEqual(arguments.returncode, 2)
        self.assertNotIn("private-argument-value", arguments.stderr)

    @unittest.skipUnless(hasattr(os, "mkfifo"), "requires an OS with named pipes")
    def test_fifo_is_rejected_without_waiting_for_a_writer(self):
        self.inputs.timing.unlink()
        os.mkfifo(self.inputs.timing)
        result = self.inputs.replay()
        self.assertEqual(result.returncode, 2)
        self.assertIn("regular file", result.stderr)
        self.assertFalse(self.inputs.report.exists())

    def _replay_process(self, output, script=None, *extra):
        command = [sys.executable, "-B", "-m", "glassml_xai.cli"]
        if script is not None:
            command = [sys.executable, "-B", "-c", script, *map(str, extra)]
        return subprocess.Popen(
            [*command, "check", "replay", "--check", self.inputs.check, "--candidate", self.inputs.candidate,
             "--timing", self.inputs.timing, "--report", output],
            stdout=subprocess.PIPE, stderr=subprocess.PIPE,
        )

    def _stop(self, child):
        if child.poll() is None:
            child.kill()
        child.communicate(timeout=10)

    def test_competing_processes_publish_exactly_one_complete_report(self):
        first = self._replay_process(self.inputs.report)
        self.addCleanup(self._stop, first)
        second = self._replay_process(self.inputs.report)
        self.addCleanup(self._stop, second)
        first.communicate(timeout=10)
        second.communicate(timeout=10)
        self.assertEqual(sorted([first.returncode, second.returncode]), [0, 2])
        self.assertEqual(json.loads(self.inputs.report.read_bytes())["verdict"], "pass")

    def test_interruption_before_and_after_report_publication(self):
        # Hold the child at the host filesystem operation to make both cases deterministic.
        script = """
import os
from pathlib import Path
import sys
from time import sleep
from glassml_xai.cli import main

stage, ready = sys.argv[1:3]
original = os.link

def pause_at_publication(src, dst):
    if stage == 'after':
        original(src, dst)
    Path(ready).touch()
    sleep(30)

os.link = pause_at_publication
raise SystemExit(main(sys.argv[3:]))
"""
        for stage in ("before", "after"):
            with self.subTest(stage=stage):
                output = self.inputs.directory / f"interrupted-{stage}.json"
                ready = self.inputs.directory / f"ready-{stage}"
                child = self._replay_process(output, script, stage, ready)
                self.addCleanup(self._stop, child)
                deadline = monotonic() + 10
                while not ready.exists() and child.poll() is None and monotonic() < deadline:
                    sleep(0.01)
                self.assertTrue(ready.exists(), "The child never reached the publication boundary.")
                self._stop(child)
                # Windows process termination may return 1. Neither outcome permits promotion.
                self.assertNotEqual(child.returncode, 0)
                self.assertEqual(output.exists(), stage == "after")
                if output.exists():
                    self.assertEqual(json.loads(output.read_bytes())["verdict"], "pass")
