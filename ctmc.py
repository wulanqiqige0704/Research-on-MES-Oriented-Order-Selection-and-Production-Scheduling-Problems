"""单产线排队系统的 CTMC 生成（演示版）。

完整版需按论文 4.2.3 的“多产线共享队列”建立状态索引映射；
此处给出单产线的生灭过程，供 uniformization 与 VNS 演示使用。
"""
import numpy as np


def build_rate_matrix(K: int, lam: float, mu: float) -> np.ndarray:
    """状态 0..K 的 M/M/1/K 速率矩阵。"""
    Q = np.zeros((K + 1, K + 1), dtype=float)
    for i in range(K + 1):
        if i < K:
            Q[i, i + 1] = lam
        if i > 0:
            Q[i, i - 1] = mu
        Q[i, i] = -Q[i].sum()
    return Q


def stationary(Q: np.ndarray) -> np.ndarray:
    n = Q.shape[0]
    A = Q.T.copy()
    A[-1, :] = 1.0
    b = np.zeros(n)
    b[-1] = 1.0
    return np.linalg.solve(A, b)
