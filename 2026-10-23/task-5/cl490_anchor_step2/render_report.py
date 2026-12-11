"""Render the completed original outputs without evaluating a scientific reading."""
import json
from pathlib import Path
import re

ROOT=Path(__file__).resolve().parent
REAL=ROOT/"real"
DRY=ROOT/"dry"


def read(path):
    return json.loads(path.read_bytes())


def main():
    results=read(REAL/"RESULTS_CL490.json")
    meta=read(ROOT/"freeze_check.json")
    new=results["v010"]
    seeds=new["seeds"]
    combined=new["site"]["mean"]
    compared=read(REAL/"A_full.json")
    flags=read(DRY/"pretest_A.json")
    btests=read(DRY/"pretest_B.json")
    elapsed=re.search(r"Elapsed .*?\): (.+)",(REAL/"run.time").read_text())[1]
    peak=int(re.search(r"Maximum resident set size \(kbytes\): (\d+)",(REAL/"run.time").read_text())[1])
    lines=["# CL490 · 开发集锚点第 2 步","",
           f"正式运行退出码为 {(REAL/'run.rc').read_text().strip()}。依次完成三颗种子的开发集读取，逐种子比较 A 与核对 B 均通过。最终 A 比较 {compared['total']:,} 个标量，差异 {len(compared['differences'])} 项。","",
           "## v0.10 统计量","","损失侧 L 的分母为 D < −1 mm 的全部删除动作。K 与 p 共用绝对增益 > 1 mm 的分母。均值为三颗种子等权平均。","",
           "| 种子 | L | K | p | K 分子 / 主格分母 | 窄带动作 | g=0 | 零误差窗帧对 | 空池窗 |",
           "| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |"]
    for seed,v in seeds.items():
        p=v["primary"]
        lines.append(f"| {seed} | {p['L']:.9f} | {p['K']:.9f} | {p['p']:.9f} | {p['certified']:,} / {p['actions']:,} | {v['band_D_mm']['n']:,} | {v['g_zero']} | {v['zero_error_window_frames']} | {v['empty_pool_windows']} |")
    p=combined["primary"]
    lines.extend([f"| 三种子均值 | {p['L']:.9f} | {p['K']:.9f} | {p['p']:.9f} | | | | | |", "",
                  "| 种子 | 切换 L / K | 未切换 L / K | Top-1 L / K | 界最大正超差（mm） | 增益命中 / 增益 |",
                  "| --- | --- | --- | --- | ---: | ---: |"])
    for s,v in seeds.items():
        cells=[f"{v['variants'][k]['L']:.6f} / {v['variants'][k]['K']:.6f}" for k in ("switch","stay","top1")]
        lines.append("| "+" | ".join([s,*cells,f"{v['max_bound_violation_mm']:.12g}",f"{v['gain_side']['hits']:,} / {v['gain_side']['gains']:,}"])+" |")
    lines.extend(["","| 种子 | 同支持 TV_own | 同支持 TV_donor | 本窗 Δ（负、零、正） | 供体 Δ（负、零、正） |",
                  "| --- | ---: | ---: | --- | --- |"])
    for seed,v in [*seeds.items(),("三种子均值",combined)]:
        own,don=v["donor"]["own"],v["donor"]["donor"]
        fmt=lambda xs:" / ".join(f"{x:.6f}" for x in xs)
        lines.append(f"| {seed} | {own['TV']:.6f} | {don['TV']:.6f} | {fmt(own['delta'])} | {fmt(don['delta'])} |")
    lines.extend(["","| 三种子均值的描述性 95% 窗口聚类区间 | 下限 | 上限 | 有效复制 / NA |","| --- | ---: | ---: | ---: |"])
    for name,v in new["site"]["intervals"].items():
        bounds=v["interval"] or (None,None)
        lines.append(f"| {name} | {bounds[0]} | {bounds[1]} | {v['valid']} / {v['na']} |")
    lines.extend(["","逐种子区间、B 分布、带内 D 分布和其余聚合均保存在 RESULTS_CL490.json。","",
                  "## 核对 B · 整数与精确分数","","| 种子 | N | H | B₀ | 两个候选 P → L | 实测 P | 亏损命中 / 亏损 | 实测 L（约分） |",
                  "| --- | ---: | ---: | ---: | --- | ---: | ---: | --- |"])
    for s in seeds:
        b=read(REAL/f"B_{s}.json")
        choices="；".join(f"{c['P']} → {c['L']}" for c in b["candidates"])
        lines.append(f"| {s} | {b['N']} | {b['H']} | {b['B0']} | {choices} | {b['observed_P']} | {b['observed_loss_hits']} / {b['observed_losses']} | {b['observed_L_fraction']} |")
    lines.extend(["","每颗种子的七项布尔核对、原始 h、M 与整数均在 real/B_种子.json。精确 L 用实测整数分子和分母构造分数，与 (H−P)/(N−P) 比较；另核对输出浮点 L。","",
                  "## 冻结与比较范围","",f"第 59 次推送提交为 `{meta['commit']}`。git cat-file 取出的冻结记录与派发指定文件逐字节相同，SHA-256 为 `{meta['freeze_record_sha256']}`。冻结表七项和 12:31 批准文件的脚本核验结果见 freeze_check.json。",
                  f"正式参照为已有 RESULTS_CL474.json，实测 SHA-256 为 `{meta['reference_sha256']}`。预跑 A 的同文件比较为 {flags['equal']['total']} 个标量、零差异，单叶变更反例唯一差异路径为 `{flags['one_changed']['differences'][0][0]}`。B 在 {len(btests['fixtures'])} 份已知样例及相应反例上逐一取得预期结果。原始输出见 dry/pretest_A.json、dry/pretest_B.json、dry/reference_candidates.json。",
                  "","| 正式 A | 比较范围 | 标量数 | 差异数 |","| --- | --- | ---: | ---: |"])
    for s in seeds:
        a=read(REAL/f"A_{s}.json")
        lines.append(f"| {s} | 完整 metrics、供体摘要、真值摘要 | {a['total']} | {len(a['differences'])} |")
    lines.append(f"| 全局 | 上述三组、完整 seed_mean 与 primary | {compared['total']} | {len(compared['differences'])} |")
    lines.extend(["", "全局数包含逐种子数。比较键、类型、列表长度和标量值；float64 按八字节比较。选定子树以外的 CL474 元数据、资源用量及旧访问记录不在 A 的相等判定中。各文件含类型计数和完整差异列表，见 real/A_种子.json 与 real/A_full.json。","",
                  "## 读取与运行记录","", "每次打开前，本地控制程序将记录持久写入共享日志及任务摘录并回读，随后向同一次非交互 SSH 进程发送登记回执。上一颗种子的 A、B 都通过后才可登记下一颗。各回执含已登记行的 SHA-256。","",
                  "| 种子 | 前置登记时刻（UTC+08:00） | H5Truth | check_split | CL474 锚点窗口 |","| --- | --- | ---: | ---: | ---: |"])
    for s in seeds:
        time=read(REAL/f"preregister_{s}.json")["entry"].split()[1].strip("，").split("，")[0]
        g=read(REAL/f"gate_{s}.json")["calls"]
        lines.append(f"| {s} | {time} | {g['H5Truth']} | {g['check_split']} | {results['seeds'][s]['anchor']['eligible']} |")
    lines.extend(["","访问原文见 DEV_TRUTH_ACCESS_CL490.md。real/access_种子.json 是复用的 CL474 读取函数自动产生的底层记录；本次任务身份与目的见 CL490 前置回执及共享日志。聚合结果之外未保存真值坐标。",
                  f"241 正式运行开始于 {(REAL/'started').read_text().strip()}，结束于 {(REAL/'ended').read_text().strip()}。用时 {elapsed}，峰值常驻内存 {peak:,} KiB。完整运行输出及进程返回码在 real/run.log、real/calculation.rc、real/run.rc。",
                  "",(ROOT/"BEFORE_REAL.md").read_text(encoding="utf-8").strip(),"",
                  "运行前后均按 source.sha256 核对，原始输出见 source_before_dry.log、source_after_dry.log、source_before_real.log、source_after_real.log。最终交付文件摘要见 SHA256SUMS_CL490.txt。",""])
    (ROOT/"REPORT_CL490.md").write_bytes("\n".join(lines).encode())
    (ROOT/"RESULTS_CL490.json").write_bytes((REAL/"RESULTS_CL490.json").read_bytes())


if __name__=="__main__":
    main()
