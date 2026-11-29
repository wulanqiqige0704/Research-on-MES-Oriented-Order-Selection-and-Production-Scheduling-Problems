"""LSPI（最小二乘策略迭代）核心实现。"""
import numpy as np


def lspi(samples, phi, gamma=0.9, eps=1e-4, max_iter=50):
    """samples: list of (s, a, r, s2)；phi: 特征函数 (s) -> 向量。"""
    theta = np.zeros(phi(samples[0][0]).shape[0])
    for _ in range(max_iter):
        A = np.zeros((theta.size, theta.size))
        b = np.zeros(theta.size)
        for s, a, r, s2 in samples:
            x = phi(s)
            y = phi(s2)
            A += np.outer(x, x - gamma * y)
            b += x * r
        try:
            theta_new = np.linalg.solve(A, b)
        except np.linalg.LinAlgError:
            theta_new = np.linalg.lstsq(A, b, rcond=None)[0]
        if np.max(np.abs(theta_new - theta)) < eps:
            return theta_new
        theta = theta_new
    return theta
