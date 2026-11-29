"""有限时域 MDP 逆向递推（T_dec 步，无 ε 收敛）。"""
import numpy as np

from .model import MPSParams, boundary_value, expanded_cases

NEED = {-1: 0, 0: "e", 1: "f"}
GAIN = {-1: 0.0, 0: "pi1", 1: "pi2"}
PENALTY = {-1: 0.0, 0: "c1", 1: "c2"}


def solve(p: MPSParams):
    """返回 (V_list, policy)。

    V_list[t] 为第 t 步递推后的值函数，V_list[0] 为边界；
    policy[(t, case_idx)] = (a_array, b_array)，元素为 0/1。
    """
    S = p.T_cap + 1
    grid = np.arange(S)
    need = {-1: 0, 0: p.e, 1: p.f}
    gain = {-1: 0.0, 0: p.pi1, 1: p.pi2}
    penalty = {-1: 0.0, 0: p.c1, 1: p.c2}

    V = np.empty((S, S))
    for ta in range(S):
        for tb in range(S):
            V[ta, tb] = boundary_value(ta, tb, p)
    V_list = [V.copy()]
    policy = {}
    cases = expanded_cases(p.lam1, p.lam2)

    for t in range(1, p.T_dec + 1):
        nxt = np.zeros_like(V)
        for ci, (xa, xb, prob) in enumerate(cases):
            best = None
            ba = np.zeros(V.shape, dtype=np.int8)
            bb = np.zeros(V.shape, dtype=np.int8)
            for a in ([0, 1] if xa >= 0 else [0]):
                for b in ([0, 1] if xb >= 0 else [0]):
                    na, nb = a * need[xa], b * need[xb]
                    shifted = np.full_like(V, -1e18)
                    shifted[na:, nb:] = V[: S - na, : S - nb]
                    feasible = (grid[:, None] >= na) & (grid[None, :] >= nb)
                    value = a * gain[xa] + b * gain[xb]
                    value -= (1 - a) * penalty[xa] + (1 - b) * penalty[xb]
                    cand = np.where(feasible, value + shifted, -1e18)
                    if best is None:
                        best, ba[:], bb[:] = cand, a, b
                    else:
                        upd = cand > best
                        best = np.where(upd, cand, best)
                        ba[upd] = a
                        bb[upd] = b
            nxt += prob * best
            policy[(t, ci)] = (ba, bb)
        V = nxt
        V_list.append(V.copy())
    return V_list, policy


def act(policy, t: int, ci: int, ta: int, tb: int, xa: int, xb: int):
    ba, bb = policy[(t, ci)]
    a = int(ba[ta, tb]) if xa >= 0 else 0
    b = int(bb[ta, tb]) if xb >= 0 else 0
    return a, b
