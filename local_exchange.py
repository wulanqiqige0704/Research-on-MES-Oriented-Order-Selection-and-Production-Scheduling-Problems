"""局部任务交换：同一设备上相邻工序交换。"""


def local_exchange(S0, L=5, max_rounds=20):
    S = {k: dict(v) for k, v in S0.items()}
    items = sorted(S.items(), key=lambda kv: kv[1]["start"])
    for i in range(len(items)):
        for j in range(i + 1, min(i + L, len(items))):
            o1, o2 = items[i][0], items[j][0]
            if S[o1]["machine"] != S[o2]["machine"]:
                continue
            S[o1]["start"], S[o2]["start"] = S[o2]["start"], S[o1]["start"]
            return S
    return S
