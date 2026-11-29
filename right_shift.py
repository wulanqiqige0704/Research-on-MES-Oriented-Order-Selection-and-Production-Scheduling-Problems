"""右移重调度：保持工序顺序，将受影响工序整体右移。"""


def right_shift(S0, affected_ops, delay=3.0):
    """将受影响工序整体后移 delay，保持相互顺序。"""
    Sr = {k: dict(v) for k, v in S0.items()}
    for op in affected_ops:
        Sr[op]["start"] += delay
    return Sr
