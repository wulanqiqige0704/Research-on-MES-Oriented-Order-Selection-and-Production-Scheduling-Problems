"""紧急插单插入：多候选位置评分后取最优。"""


def rush_insert(S, job, machines, K_insert=10, lam=0.6):
    candidates = []
    for m in machines:
        for t in range(0, 40):
            candidates.append((m, t))
            if len(candidates) >= K_insert:
                break
        if len(candidates) >= K_insert:
            break
    best, best_score = None, float("inf")
    for m, t in candidates:
        score = lam * job["w"] * (t + job["dur"]) + (1 - lam) * job["dur"]
        if score < best_score:
            best, best_score = (m, t), score
    return best
