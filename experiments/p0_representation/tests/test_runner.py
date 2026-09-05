import json
import unittest
from pathlib import Path
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from run_p0 import (
    clopper_pearson_zero_upper,
    decide,
    evaluate_fixed,
    evaluate_known_limitations,
    evaluate_random,
    sha256_file,
    wilson_upper,
)

CONFIG = json.loads((ROOT / "config.json").read_text(encoding="utf-8"))


class ConfidenceBoundTests(unittest.TestCase):
    def test_zero_failures_in_150_has_upper_bound_below_two_percent(self):
        upper = clopper_pearson_zero_upper(150, confidence=0.95)
        self.assertAlmostEqual(upper, 0.019773438, places=8)
        self.assertLess(upper, 0.02)

    def test_wilson_upper_is_conservative_for_nonzero_failures(self):
        self.assertGreater(wilson_upper(1, 150, confidence=0.95), 1 / 150)
        self.assertLess(wilson_upper(1, 150, confidence=0.95), 0.05)

    def test_sha256_file_records_exact_input(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "input.txt"
            path.write_bytes(b"abc")
            self.assertEqual(
                sha256_file(path),
                "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad",
            )


class VerdictRegressionTests(unittest.TestCase):
    def test_resolved_strong_basis_counterexample_allows_p0_verdict(self):
        config = dict(CONFIG)
        config["random_legal_cases"] = 8
        config["random_chiral_mirror_cases"] = 8
        fixed = evaluate_fixed(config)
        random_results = evaluate_random(config)
        known = evaluate_known_limitations(config)
        self.assertTrue(known["adaptive_enumeration_strong_SL3Z"]["invariance_pass"])
        verdict = decide(fixed, random_results, known, config)
        self.assertIn(verdict["candidate_verdict"], {"P0 GO", "P0 DOWNGRADE"})


if __name__ == "__main__":
    unittest.main()
