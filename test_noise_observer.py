# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
import unittest

import numpy as np

from noise_observer import SIGMAS, run_one, score, sweep


class TestNoiseObserver(unittest.TestCase):
    def test_readonly_state_diff_exactly_zero_all_sigma(self):
        for sigma in SIGMAS:
            base = run_one(25122000, 0.0, "none")
            obs = run_one(25122000, sigma, "readonly")
            self.assertEqual(float(np.abs(obs["x"] - base["x"]).mean()), 0.0)

    def test_sigma_zero_reading_equals_truth(self):
        r = run_one(25122001, 0.0, "readonly")
        self.assertEqual(r["est_acc"], r["true_acc"])

    def test_leaky_control_moves_state(self):
        base = run_one(25122002, 0.0, "none")
        leaky = run_one(25122002, 1.0, "leaky")
        self.assertGreater(float(np.abs(leaky["x"] - base["x"]).mean()), 0.05)

    def test_sham_reads_near_chance(self):
        accs = [run_one(25122000 + i, 1.0, "sham")["est_acc"] for i in range(16)]
        self.assertTrue(0.40 <= float(np.mean(accs)) <= 0.60)

    def test_small_sweep_scores(self):
        res = sweep(n=16)
        checks, _ = score(res)
        self.assertTrue(checks["H1_readonly_diff_exactly_0"])
        self.assertTrue(checks["H2_true_acc_identical_across_sigma"])
        self.assertTrue(checks["H5_leaky_detectable"])


if __name__ == "__main__":
    unittest.main()
