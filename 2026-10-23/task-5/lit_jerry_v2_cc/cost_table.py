#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""cost_table.py -- 前向次数与 GPU 小时的算力表（LIT_JERRY_V2 第 5.2 节）。

只用 Python 标准库。不连服务器，不用 GPU。
运行:  python cost_table.py        -> 写出 cost_table_output.md 与 cost_table_output.csv（与脚本同目录）

记号（与 PROMPT 第 1 节一致）
  K      非目标 agent 槽位数（AutoBot 14，Wayformer 31）
  N      某窗口原生截断前合格的非目标 agent 数（N_w）
  L      max(N-K, 0)，截断外候选数
  r      一次动作里做的 swap 个数

单 swap (r=1):  A1 = K*L。
多 swap 的候选定义（报告 Q3；这里只做计数，不替用户选定）:
  M-set   同时删除 S0 的 r 个对象、补入 r 个截断外对象；补入对象按一个事先固定的规范顺序
          （例如原生距离序）放在最后 r 个占用槽。            计数 C(K,r)*C(L,r)
  M-ord   同上，但补入对象在末尾 r 个槽内的先后顺序也算作不同动作
          （= 连续做 r 次单 swap、且后一次不删除前一次补入的对象时，能到达的不同终态数）。
                                                              计数 C(K,r)*P(L,r)
  M-path  连续做 r 次单 swap 的"路径"数：每一步可删除当前集合里任一对象（含刚补入的），
          可补入当前截断外任一对象（含刚删除的）。每步恒有 K*L 个选择。
                                                              计数 (K*L)^r   （路径数，不是终态数）
  "至多 r 次" = 对 1..r 求和（弃权另计 1 次 S0 前向）。
精确穷举每窗前向数（r=1，协议 v0.70 草案 §11）: 1 + K + K*L   （S0、K 个删除、K*L 个 swap）。

窗口数上限
  development: 146 recording * 20 = 2,920（协议 v0.70 草案 §1 登记的锚点数为 2,915；这里用上限 2,920）
  confirmation: 243 recording * 20 = 4,860

吞吐
  本地能找到的唯一 AutoBot GPU 实测是训练步（前向+反向+Adam），不是纯推理:
    D:\\Codex\\2026-10-23\\task-5\\cl121_trainspeed_241\\REPORT_CL121.md 第 88 行
    compute_mean_s = 0.1218 秒/批，batch 128，RTX 5090  ->  128/0.1218 = 1050.9 样本/秒（仅计算时间）
    samples_per_s_excl_first3 = 848.7（含等数据时间）
  纯推理前向没有实测。【估计】下面用三档敏感性: 250 / 1000 / 4000 前向/秒。
  1000 档约等于上面的训练步实测；推理不做反向，通常不慢于训练步【推断】。
  Wayformer 没有任何本地实测，三档对它全部是【估计】。
"""
import csv
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))

KS = (14, 31)
NS = (20, 30, 40, 60, 80)
RS = (1, 2, 3)
WINDOWS = (("development", 146 * 20), ("confirmation", 243 * 20))
THROUGHPUTS = (250.0, 1000.0, 4000.0)  # 前向/秒，【估计】三档
MEASURED_TRAIN_STEP = 128 / 0.1218      # 样本/秒，训练步，仅计算时间（REPORT_CL121.md:88）


def counts(K, N, r):
    """返回 (M-set, M-ord, M-path) 三种定义下、恰好 r 次 swap 的每窗动作数。"""
    L = max(N - K, 0)
    if L < r or K < r:
        m_set = 0
        m_ord = 0
    else:
        m_set = math.comb(K, r) * math.comb(L, r)
        m_ord = math.comb(K, r) * math.perm(L, r)
    m_path = (K * L) ** r if L > 0 else 0
    return m_set, m_ord, m_path


def gpu_hours(forwards, thr):
    return forwards / thr / 3600.0


def fmt_int(x):
    return f"{x:,}"


def fmt_h(h):
    if h == 0:
        return "0"
    if h < 0.01:
        return f"{h * 3600:.1f} s"
    if h < 1:
        return f"{h * 60:.1f} min"
    if h < 48:
        return f"{h:.1f} h"
    if h < 24 * 365:
        return f"{h / 24:.1f} d"
    return f"{h / 24 / 365:.3g} y"


def main():
    try:  # Windows 控制台默认编码可能不是 UTF-8
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass
    rows = []
    for K in KS:
        for N in NS:
            L = max(N - K, 0)
            for r in RS:
                m_set, m_ord, m_path = counts(K, N, r)
                rows.append(dict(K=K, N=N, L=L, r=r, m_set=m_set, m_ord=m_ord, m_path=m_path))

    out = []
    out.append("# cost_table.py 输出\n")
    out.append("由 `cost_table.py` 生成；所有数字为脚本计算结果。定义见脚本文件头。\n")
    out.append(f"- 训练步实测（仅计算时间）：128 / 0.1218 = {MEASURED_TRAIN_STEP:.1f} 样本/秒"
               "（`..\\cl121_trainspeed_241\\REPORT_CL121.md` 第 88 行；AutoBot，RTX 5090，batch 128；"
               "前向+反向+Adam，不是纯推理）。")
    out.append("- 纯推理吞吐无实测：下表用 250 / 1000 / 4000 前向/秒三档【估计】。Wayformer 无任何本地实测。")
    out.append("- 窗口数取上限：development 2,920，confirmation 4,860；并假设**每个窗口的 N_w 都等于该列的 N**"
               "（真实逐窗 N_w 分布未登记，所以这是按 N 的敏感性，不是预测）。\n")

    # 表 1：每窗动作数
    out.append("## 表 1  每窗动作数（恰好 r 次 swap）\n")
    out.append("| K | N | L | r | M-set C(K,r)C(L,r) | M-ord C(K,r)P(L,r) | M-path (KL)^r |")
    out.append("|---|---|---|---|---:|---:|---:|")
    for x in rows:
        out.append(f"| {x['K']} | {x['N']} | {x['L']} | {x['r']} | {fmt_int(x['m_set'])} | "
                   f"{fmt_int(x['m_ord'])} | {fmt_int(x['m_path'])} |")
    out.append("")

    # 表 2：r=1 精确穷举（含 S0 与 K 个删除）
    out.append("## 表 2  单 swap 精确穷举：每窗 1 + K + K·L 次前向，全量窗口的 GPU 时间\n")
    out.append("| K | N | 每窗前向 | 数据 | 窗口数 | 总前向 | @250/s | @1000/s | @4000/s |")
    out.append("|---|---|---:|---|---:|---:|---:|---:|---:|")
    csv_rows = []
    for K in KS:
        for N in NS:
            L = max(N - K, 0)
            per = 1 + K + K * L
            for name, W in WINDOWS:
                tot = per * W
                hs = [gpu_hours(tot, t) for t in THROUGHPUTS]
                out.append(f"| {K} | {N} | {fmt_int(per)} | {name} | {fmt_int(W)} | {fmt_int(tot)} | "
                           + " | ".join(fmt_h(h) for h in hs) + " |")
                csv_rows.append(["r1_exact_incl_S0_del", K, N, L, 1, name, W, per, tot] + [f"{h:.6g}" for h in hs])
    out.append("")

    # 表 3：r=2,3 穷举
    for key, label in (("m_set", "M-set"), ("m_ord", "M-ord"), ("m_path", "M-path（路径数）")):
        out.append(f"## 表 3-{label}  恰好 r 次 swap 的穷举：全量窗口的总前向与 GPU 时间\n")
        out.append("| K | N | r | 每窗前向 | 数据 | 总前向 | @250/s | @1000/s | @4000/s |")
        out.append("|---|---|---|---:|---|---:|---:|---:|---:|")
        for x in rows:
            if x["r"] == 1:
                continue
            for name, W in WINDOWS:
                tot = x[key] * W
                hs = [gpu_hours(tot, t) for t in THROUGHPUTS]
                out.append(f"| {x['K']} | {x['N']} | {x['r']} | {fmt_int(x[key])} | {name} | {fmt_int(tot)} | "
                           + " | ".join(fmt_h(h) for h in hs) + " |")
                csv_rows.append([f"r{x['r']}_{key}", x["K"], x["N"], x["L"], x["r"], name, W, x[key], tot]
                                + [f"{h:.6g}" for h in hs])
        out.append("")

    # 表 4：路线 B 的校准子集规模示例
    out.append("## 表 4  路线 B 示例：greedy/beam + 随机校准子集（r=2，M-set 与 M-ord）\n")
    out.append("每窗 greedy 2-swap 约 2·K·L 次前向（第二层在第一层最优动作之后重新枚举，上界）；"
               "宽度 B 的 beam 约 (1+B)·K·L。校准子集抽 W_c 个窗口做 2-swap 穷举。\n")
    out.append("| K | N | 数据 | greedy 全量前向 | beam(B=8) 全量前向 | W_c | 校准穷举前向 M-set | 校准穷举前向 M-ord | 校准 M-ord @1000/s |")
    out.append("|---|---|---|---:|---:|---:|---:|---:|---:|")
    for K in KS:
        for N in NS:
            L = max(N - K, 0)
            if L < 2:
                continue
            m_set, m_ord, _ = counts(K, N, 2)
            for name, W in WINDOWS:
                greedy = 2 * K * L * W
                beam = (1 + 8) * K * L * W
                for Wc in (100, 300):
                    out.append(f"| {K} | {N} | {name} | {fmt_int(greedy)} | {fmt_int(beam)} | {Wc} | "
                               f"{fmt_int(m_set * Wc)} | {fmt_int(m_ord * Wc)} | {fmt_h(gpu_hours(m_ord * Wc, 1000.0))} |")
    out.append("")

    # 表 5：抽样命中概率与初版 34,398 的重算
    out.append("## 表 5  核对用的小算术\n")
    K, N = 14, 40
    L = N - K
    A = K * L
    out.append(f"- K=14、N=40：L={L}，单 swap 动作数 K·L = {A}；每窗精确穷举 1+K+K·L = {1 + K + A}。"
               f"PROMPT 第 0 节的 378 = K(N−K+1) = {K * (N - K + 1)} = K 个删除 + K·L 个 swap。")
    ms, mo, mp = counts(K, N, 2)
    old = math.comb(14, 2) * (1 + 2 * 26 + math.comb(26, 2))
    out.append(f"- 初版的 34,398 = C(14,2)·[1 + 2·26 + C(26,2)] = {fmt_int(old)}："
               "它把“删 2 个、补 0/1/2 个、不计顺序”合在一起数，且假设槽位置换不变。")
    out.append(f"- 按第 1 节语义重算（恰好 2 次 swap，K=14，N=40）：M-set = {fmt_int(ms)}；M-ord = {fmt_int(mo)}；"
               f"M-path = {fmt_int(mp)}。")
    out.append("- 均匀无放回抽 m 个动作、命中唯一最优动作的概率 = m/A（A 为动作数）：")
    for m in (10, 36, 91, 182, 328, 364):
        out.append(f"  - A={A}，m={m}：{m / A:.3f}")
    out.append(f"  - 要达到 0.9：m ≥ {math.ceil(0.9 * A)}")
    out.append("")

    with open(os.path.join(HERE, "cost_table_output.md"), "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(out) + "\n")
    with open(os.path.join(HERE, "cost_table_output.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["table", "K", "N", "L", "r", "split", "windows", "forwards_per_window", "forwards_total",
                    "gpu_hours_at_250", "gpu_hours_at_1000", "gpu_hours_at_4000"])
        w.writerows(csv_rows)
    print("\n".join(out))


if __name__ == "__main__":
    main()
