"""可靠性模型：威布尔退化、贝叶斯更新、系统可靠性。"""
import numpy as np


def weibull_reliability(t, alpha, beta):
    return np.exp(-((np.asarray(t) / alpha) ** beta))


def bayes_update(prior_H, p_s_given_H, p_s):
    post_H = prior_H * p_s_given_H / max(p_s, 1e-12)
    return post_H, 1.0 - post_H


def system_reliability(R, rho, cov):
    """R: 部件可靠度；rho: 耦合系数矩阵；cov: 协方差矩阵。"""
    base = float(np.prod(R))
    M = len(R)
    correction = 0.0
    for i in range(M):
        for j in range(M):
            correction += rho[i, j] * cov[i, j]
    return float(np.clip(base - correction, 0.0, 1.0))
