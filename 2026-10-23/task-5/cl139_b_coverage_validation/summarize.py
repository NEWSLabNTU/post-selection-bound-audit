#!/usr/bin/env python3
"""CL139: build SUMMARY.md from results/cell_XX.json (numbers generated, not hand-copied)."""
from __future__ import annotations

import json
from pathlib import Path

import cl139_common as C

RES = C.OUT_DIR / "results"


def f(x, nd=4):
    return "—" if x is None else f"{x:.{nd}f}"


def main() -> None:
    cells = {}
    for i in range(1, 21):
        p = RES / f"cell_{i:02d}.json"
        if not p.exists():
            raise SystemExit(f"missing {p}")
        cells[i] = json.loads(p.read_text(encoding="utf-8"))
        assert cells[i]["outer"] == C.OUTER and cells[i]["replicates"] == C.REPLICATES
        assert cells[i]["bundle_sha256"].startswith(C.BUNDLE_PREFIX)
    thr = C.THRESHOLD
    pre = json.loads((RES / "preflight.json").read_text(encoding="utf-8"))
    L = []
    L.append("# CL139 SUMMARY（由 `summarize.py` 从 `results/cell_XX.json` 生成）\n")
    L.append(f"- 外层每格 {C.OUTER} 次，内层 {C.REPLICATES} 次；bundle SHA-256 `{cells[1]['bundle_sha256']}`。")
    L.append(f"- 复核线 = 0.05 + 3·sqrt(0.05·0.95/2000) = {thr:.10f}。")
    L.append(f"- 对照方法的 t 临界值：scipy.stats.t.ppf(0.99375, 26) = {pre['t_26_0.99375']:.10f}。")
    L.append("- “超线”= 登记方法家族未覆盖率 > 复核线。\n")

    L.append("## 表 1　登记方法（城市分层 vehicle-day 学生化自助，四参数各 98.75%）\n")
    L.append("| 格 | e | ρ_date | ρ_veh | h | 目标 μ̄ | 家族未覆盖率 | MCSE | 超线 | 参数未覆盖率 k=1/2/3/4 | 平均宽度 | se均值/sd(θ̂) k=1/2/3/4 | usable=假 次数（参数/家族） |")
    L.append("|---:|---|---:|---:|---:|---:|---:|---:|:-:|---|---:|---|---:|")
    for i, c in cells.items():
        r = c["registered"]
        L.append(
            f"| {i} | {c['e_dist']} | {c['rho_date']:.2f} | {c['rho_veh']:.2f} | {c['h']:g} | {c['target_mu_bar']:.4f} | "
            f"{r['family_noncoverage']:.4f} | {r['family_noncoverage_mcse']:.4f} | "
            f"{'是' if r['family_noncoverage'] > thr else '否'} | "
            f"{' / '.join(f'{x:.4f}' for x in r['param_noncoverage'])} | {f(r['mean_width'])} | "
            f"{' / '.join(f'{x:.3f}' for x in r['se_mean_over_sd_theta'])} | "
            f"{r['unusable_count_param']} / {r['unusable_count_family']} |")
    L.append("")
    L.append("## 表 2　对照方法（两向聚类稳健方差 V = V_veh + V_date − V_day，t₂₆ 临界值；只作对照）\n")
    L.append("| 格 | e | ρ_date | ρ_veh | h | 家族未覆盖率 | MCSE | 参数未覆盖率 k=1/2/3/4 | 平均宽度 | 宽度比（对照/登记） | V≤0 回退次数 |")
    L.append("|---:|---|---:|---:|---:|---:|---:|---|---:|---:|---:|")
    for i, c in cells.items():
        r = c["control"]
        L.append(
            f"| {i} | {c['e_dist']} | {c['rho_date']:.2f} | {c['rho_veh']:.2f} | {c['h']:g} | "
            f"{r['family_noncoverage']:.4f} | {r['family_noncoverage_mcse']:.4f} | "
            f"{' / '.join(f'{x:.4f}' for x in r['param_noncoverage'])} | {f(r['mean_width'])} | "
            f"{f(r['width_ratio_to_registered'], 3)} | {r['v_nonpositive_fallback_count']} |")
    L.append("")

    # Section 6 judgment (rules fixed before run)
    fam = {i: c["registered"]["family_noncoverage"] for i, c in cells.items()}
    over = {i: fam[i] > thr for i in fam}
    L.append("## 判读（按 PROMPT 第 6 节，运行前写定）\n")
    step1_fail = [i for i in range(1, 7) if over[i]]
    L.append("**第一步（第 1–6 格，残差独立）**：" + "，".join(f"第 {i} 格 {fam[i]:.4f}" for i in range(1, 7)) + "。")
    verdict = {"step1_failed_cells": step1_fail}
    if step1_fail:
        L.append(f"\n第 {', '.join(map(str, step1_fail))} 格超线 → 结论：**未通过**：登记区间在对象 B 自己的假设下就守不住。"
                 "正式推断保持关闭。其余各格已照常跑完并报告，不作容忍度判读。")
        verdict["step1"] = "未通过"
    else:
        L.append("\n第 1–6 格均不超线 → 第一步通过。")
        verdict["step1"] = "通过"

        def rho_star(ids, key, below):
            best = None
            for i in ids:
                if over[i]:
                    break
                best = cells[i][key]
            return f"< {below}" if best is None else f"{best:.2f}"

        rd = rho_star([7, 8, 9, 10], "rho_date", "0.05")
        rv = rho_star([12, 13, 14, 15], "rho_veh", "0.02")
        verdict.update({"rho_star_date": rd, "rho_star_veh": rv})
        L.append("\n**第二步（容忍度）**：")
        L.append("- 第 7–10 格：" + "，".join(f"ρ_date={cells[i]['rho_date']:.2f} → {fam[i]:.4f}{'（超线）' if over[i] else ''}"
                                         for i in (7, 8, 9, 10)) + f"；**ρ*_date = {rd}**。")
        L.append("- 第 12–15 格：" + "，".join(f"ρ_veh={cells[i]['rho_veh']:.2f} → {fam[i]:.4f}{'（超线）' if over[i] else ''}"
                                          for i in (12, 13, 14, 15)) + f"；**ρ*_veh = {rv}**。")
        L.append("- 只报告、不进入 ρ* 定义的格：" + "，".join(
            f"第 {i} 格 {fam[i]:.4f}{'（超线）' if over[i] else ''}" for i in (11, 16, 17, 18, 19, 20)) + "。")
    (C.OUT_DIR / "SUMMARY.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    (RES / "verdict.json").write_text(json.dumps(verdict, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("\n".join(L))


if __name__ == "__main__":
    main()
