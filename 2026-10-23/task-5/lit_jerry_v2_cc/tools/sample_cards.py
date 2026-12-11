# -*- coding: utf-8 -*-
"""按固定种子 20261110 抽取至少三分之一的卡片（去重后），再并上全部 A 级卡片。只用标准库。"""
import math, random
ids = []
ids += [f"S1-{i:02d}" for i in range(1, 19)]            # S1-19 与 S2-17 是同一篇，并入 S2-17
ids += [f"S2-{i:02d}" for i in range(1, 19)]
ids += [f"S3-{i:02d}" for i in range(1, 22)]
ids += [f"S4-{i:02d}" for i in range(1, 17)]            # S6-06 与 S4-14 是同一篇，并入 S4-14
ids += [f"S5-{i:02d}" for i in range(1, 12) if i != 7]  # S5-07 与 S3-01 是同一篇，并入 S3-01
ids += [f"S6-{i:02d}" for i in range(1, 15) if i != 6]
ids += ["S6-S1", "S6-S2", "S6-S3"]
A = ["S1-01","S1-02","S1-04","S1-05","S1-16","S2-01","S2-08","S2-16","S2-17","S2-18",
     "S3-01","S3-02","S3-03","S3-04","S3-05","S4-02","S4-03","S4-04","S4-05","S4-13",
     "S5-06","S6-01","S6-S1"]
n = len(ids); k = math.ceil(n / 3)
rng = random.Random(20261110)
sample = sorted(rng.sample(ids, k), key=ids.index)
union = [x for x in ids if x in set(sample) | set(A)]
print("unique cards:", n, "| sample size:", k, "| A cards:", len(A), "| union:", len(union))
print("SAMPLE:", " ".join(sample))
print("A_ONLY:", " ".join(x for x in A if x not in sample))
print("UNION:", " ".join(union))
