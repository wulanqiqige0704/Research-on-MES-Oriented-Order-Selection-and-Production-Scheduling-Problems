"""均匀化（uniformization）求解瞬态分布。"""
from math import exp, factorial

import numpy as np


def uniformization_rate(lam_t, active_lines, K, muK):
    return lam_t + active_lines * K * muK


def poisson_trunc(n_max, rate, dt):
    w = np.array([exp(-rate * dt) * (rate * dt) ** n / factorial(n) for n in range(n_max + 1)])
    return w / w.sum()


def transient_distribution(pi0, P, rate, dt, n_max=30):
    w = poisson_trunc(n_max, rate, dt)
    pi = np.zeros_like(pi0)
    Pn = np.eye(P.shape[0])
    for n, wn in enumerate(w):
        if n > 0:
            Pn = Pn @ P
        pi += wn * (pi0 @ Pn)
    return pi
