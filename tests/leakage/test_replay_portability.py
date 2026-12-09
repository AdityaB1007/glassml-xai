"""TEST-010: verify a core-only, offline replay using the installed SDK."""

import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from test_workflow import FEATURES, ReplayInputs, TIMINGS


class ReplayPortabilityTests(unittest.TestCase):
    def test_core_replay_uses_only_input_bytes_and_ignores_unrelated_evidence(self):
        with tempfile.TemporaryDirectory() as temporary:
            inputs = ReplayInputs(Path(temporary))
            self.assertEqual(inputs.save().returncode, 0)
            inputs.set_candidate("portable-v1", FEATURES)
            literal_source = "https://synthetic.invalid/reference"
            sentinel = "private-unrelated-credential-sentinel"
            evidence = [
                TIMINGS[0], {**TIMINGS[2], "source": literal_source},
                {"name": "unrelated_feature", "available_at": sentinel, "source": sentinel},
            ]
            inputs.set_timing("portable-v1", evidence)
            command = """
import json
import sys

def block_extras_or_network(event, values):
    if event == 'import' and values[0].split('.')[0] in {'sklearn', 'shap', 'pandas', 'numpy'}:
        raise AssertionError('replay imported a scientific dependency')
    if event.startswith('socket.'):
        raise AssertionError('replay attempted network access')

sys.addaudithook(block_extras_or_network)
from glassml_xai import replay_check
print(json.dumps(replay_check(check=sys.argv[1], candidate=sys.argv[2], timing=sys.argv[3])))
"""
            first = inputs.replay()
            self.assertEqual(first.returncode, 1, first.stderr)
            expected = json.loads(inputs.report.read_bytes())
            canonical = json.dumps(expected, sort_keys=True, separators=(",", ":")).encode("utf-8")
            print(f"Synthetic replay report SHA-256: {hashlib.sha256(canonical).hexdigest()}", flush=True)
            self.assertNotIn(sentinel, inputs.report.read_text(encoding="utf-8"))
            self.assertEqual(set(expected), {
                "schema_version", "model_version", "prediction_cutoff", "verdict", "violations",
                "gaps", "input_sha256",
            })
            self.assertEqual(expected["violations"][0]["source"], literal_source)
            self.assertEqual(expected["gaps"], [{"name": "prior_contacts", "reason": "missing_entry"}])

            arguments = [sys.executable, "-I", "-B", "-c", command, inputs.check, inputs.candidate, inputs.timing]
            completed = subprocess.run(arguments, capture_output=True, text=True, encoding="utf-8", timeout=20)
            self.assertEqual(completed.returncode, 0, completed.stderr)
            self.assertEqual(json.loads(completed.stdout), expected)

            inputs.timing.write_bytes(inputs.timing.read_bytes() + b" ")
            changed = inputs.directory / "changed.json"
            self.assertEqual(inputs.replay(changed).returncode, 1)
            updated = json.loads(changed.read_bytes())
            updated_hash = updated["input_sha256"]["timing"]
            self.assertEqual(updated_hash, hashlib.sha256(inputs.timing.read_bytes()).hexdigest())
            self.assertNotEqual(updated_hash, expected["input_sha256"]["timing"])
            self.assertEqual(updated["violations"], expected["violations"])
