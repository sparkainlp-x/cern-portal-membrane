# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Gate-metrics checklist as executable tests. See GATE_METRICS_CHECKLIST.md."""
import unittest
import numpy as np
from sim import check_fail_closed, compute_results, run
from noise_observer import run_one

class TestGateMetrics(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.res = compute_results(n=16)

    def test_open_portal_is_accuracy_not_coupling(self):
        # acc = fraction of sites with correct final sign, in [0,1]
        for arm in ('aligned','none','foreign','mimicry','open_foreign'):
            self.assertTrue(0.0 <= self.res[arm]['acc'] <= 1.0)
        self.assertLess(self.res['open_foreign']['acc'], self.res['none']['acc'])
        self.assertLess(self.res['none']['acc'], self.res['aligned']['acc'])

    def test_foreign_trusted_zero_is_hard_fail_closed(self):
        self.assertEqual(self.res['foreign']['trusted'], 0.0)
        self.assertEqual(self.res['mimicry']['trusted'], 0.0)
        self.assertTrue(check_fail_closed(self.res))
        bad = {k: dict(v) if isinstance(v, dict) else v for k, v in self.res.items()}
        bad['foreign']['trusted'] = 0.01
        with self.assertRaises(AssertionError):
            check_fail_closed(bad)

    def test_observer_diff_full_state_paired(self):
        _,_,x_base = run(25121000,'aligned',observer=False)
        _,_,x_obs = run(25121000,'aligned',observer=True)
        self.assertEqual(x_base.shape, (16,16))
        self.assertEqual(float(np.abs(x_obs-x_base).mean()), 0.0)
        self.assertEqual(self.res['observer_diff'], 0.0)

    def test_noise_observer_diff_full_state_and_leaky_alert(self):
        base = run_one(25122000, 0.0, "none")
        ro = run_one(25122000, 1.0, "readonly")
        leaky = run_one(25122000, 1.0, "leaky")
        self.assertEqual(float(np.abs(ro["x"]-base["x"]).mean()), 0.0)
        self.assertGreater(float(np.abs(leaky["x"]-base["x"]).mean()), 0.05)

if __name__ == '__main__':
    unittest.main()
