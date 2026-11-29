"""重调度触发阈值表。"""
import numpy as np


def build_trigger_table(theta, states, deltas, phi, cost_resched=1.0):
    """输出 {(state, delta): bool}；True 表示触发重调度。"""
    table = {}
    for s in states:
        base = float(theta @ phi(s, 0.0))
        for d in deltas:
            val = float(theta @ phi(s, d))
            table[(s, d)] = (val - base - cost_resched) >= 0
    return table
