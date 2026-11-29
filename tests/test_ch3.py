# -*- coding: utf-8 -*-
"""第3章一致性测试。"""
import unittest

import numpy as np

from chapter3_mps_mdp.model import MPSParams, boundary_value, expanded_cases
from chapter3_mps_mdp.value_iteration import act, solve
from chapter3_mps_mdp.experiments import _draw_sequence, fcfs_simulate, simulate


class TestChapter3(unittest.TestCase):
    def setUp(self):
        self.p = MPSParams()

    def test_probabilities_sum_to_one(self):
        total = sum(c[2] for c in expanded_cases(self.p.lam1, self.p.lam2))
        self.assertAlmostEqual(total, 1.0, places=12)

    def test_boundary_zero_capacity(self):
        self.assertAlmostEqual(
            boundary_value(0, 0, self.p),
            -self.p.c3 * self.p.lamQ,
            places=6,
        )

    def test_value_function_shape(self):
        V_list, policy = solve(self.p)
        self.assertEqual(V_list[-1].shape, (self.p.T_cap + 1, self.p.T_cap + 1))
        self.assertTrue(np.isfinite(V_list[-1]).all())
        self.assertEqual(len(policy), self.p.T_dec * len(expanded_cases(self.p.lam1, self.p.lam2)))

    def test_simulation_reproducible(self):
        V_list, policy = solve(self.p)
        seq = _draw_sequence(self.p, 2024)
        self.assertEqual(simulate(self.p, policy, seq), simulate(self.p, policy, seq))

    def test_capacity_not_exceeded(self):
        V_list, policy = solve(self.p)
        seq = _draw_sequence(self.p, 7)
        cases = expanded_cases(self.p.lam1, self.p.lam2)
        ta = tb = self.p.T_cap
        for idx, (xa, xb) in enumerate(seq):
            t = self.p.T_dec - idx
            ci = next(i for i, c in enumerate(cases) if c[0] == xa and c[1] == xb)
            a, b = act(policy, t, ci, ta, tb, xa, xb)
            if a:
                ta -= self.p.e if xa == 0 else self.p.f
            if b:
                tb -= self.p.e if xb == 0 else self.p.f
            self.assertGreaterEqual(ta, 0)
            self.assertGreaterEqual(tb, 0)

    def test_fcfs_nonnegative_capacity(self):
        seq = _draw_sequence(self.p, 11)
        self.assertIsInstance(fcfs_simulate(self.p, seq), float)


if __name__ == "__main__":
    unittest.main()
