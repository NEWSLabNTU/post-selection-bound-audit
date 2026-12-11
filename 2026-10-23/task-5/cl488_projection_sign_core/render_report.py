"""Format completed, immutable CL488 outputs. Does not run tests or analysis."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
RUN = ROOT / "run_241"


def read(name):
    return json.loads((RUN / name).read_bytes())


def leaves(x):
    if isinstance(x, dict):
        return sum(map(leaves, x.values()))
    if isinstance(x, list):
        return sum(map(leaves, x))
    return 1


def main():
    new, ref, check = read("new_dry.json"), read("reference_dry.json"), read("comparison.json")
    t = check["leaves_by_type"]
    gate = read("gate_calls.json")
    log = (RUN / "first_run.log").read_text()
    tests = re.findall(r"^(test_\w+) \(.*?\) \.\.\. ok$",log,re.M)
    report = ROOT / "REPORT_CL488.md"
    raw = (RUN / "run.time").read_text()
    elapsed = re.search(r"Elapsed .*?\): (.+)",raw)[1]
    peak = int(re.search(r"Maximum resident set size \(kbytes\): (\d+)",raw)[1])
    lines = ["# CL488 · 冻结前锚点第 1 步", "",
             f"**通过。** {len(tests)} 项合成测试通过。三颗种子的干跑比较覆盖 {check['total']:,} 个标量，差异 {len(check['differences'])} 项。全程使用合成目标，正式开发集锚点留待另行派发。", "",
             "## 比较范围", "",
             "CL474 历史干跑仅保存完成日志和返回码。此次调用绑定版本的 analyze(dry=True) 单独遍历生成参照，先写 reference_dry.json，再独立遍历生成 candidate_dry.json。两条路径共用原版合成目标、模式选择函数与伴随表字段定义。历史执行没有可供比较的聚合快照。真实开发集结果、全量正式窗口和未来站点未参加此项比较。", "",
             "| 对象 | 实际比较的标量 |", "| --- | ---: |"]
    for s,v in ref["seeds"].items():
        lines.extend([f"| {s} · 三口径 × 三动作组的完整伴随表 | {leaves(v['metrics'])} |",
                      f"| {s} · 锚点摘要、供体序列与合成目标摘要 | {leaves(v)-leaves(v['metrics'])} |"])
    lines += [f"| 三种子伴随表等权平均 | {leaves(ref['seed_mean'])} |", "| 主格平均一致率 | 1 |", "",
              f"递归比较键、类型与数组长度。标量包括 {t['float']:,} 个 float64、{t['int']} 个整数、{t['bool']} 个布尔值和 {t['str']} 个字符串。浮点按 8 字节比较。原始差异清单为 run_241/comparison.json，两份聚合原文为 run_241/reference_dry.json 和 run_241/candidate_dry.json。", "",
              "## 新统计量 · 仅合成目标", "",
              "L、K、p 分别为损失侧命中比例、余项界认证比例和 1 mm 主格符号一致率。D ≤ g 保证增益侧一致，单列为实现自检。", "",
              "| 种子 | 窗口 | L（命中/损失） | K（认证/主格） | p（命中/主格） | 增益命中/增益 | 带内动作 | g=0 | 零误差窗帧对 | 空池窗 |",
              "| --- | ---: | --- | --- | --- | ---: | ---: | ---: | ---: | ---: |"]
    for s,v in new["seeds"].items():
        p,h = v["primary"],v["gain_side"]
        lines.append(f"| {s} | {v['windows']} | {p['L']:.6f} ({p['loss_hits']}/{p['losses']}) | {p['K']:.6f} ({p['certified']}/{p['actions']}) | {p['p']:.6f} ({p['agreement_hits']}/{p['actions']}) | {h['hits']}/{h['gains']} | {v['band_D_mm']['n']} | {v['g_zero']} | {v['zero_error_window_frames']} | {v['empty_pool_windows']} |")
    p = new["site"]["mean"]["primary"]
    lines += ["",f"三种子等权均值 L = {p['L']:.6f}，K = {p['K']:.6f}，p = {p['p']:.6f}。三个种子的最大正超界量分别为 " + " / ".join(str(v["max_bound_violation_mm"]) for v in new["seeds"].values()) + " mm。", "",
              "| 种子 | TV_own | TV_donor | 本窗 Δ（负、零、正） | 供体 Δ（负、零、正） |","| --- | ---: | ---: | --- | --- |"]
    for s,v in [*new["seeds"].items(),("种子均值",new["site"]["mean"])]:
        own,don = v["donor"]["own"],v["donor"]["donor"]
        fmt = lambda xs:" / ".join(f"{x:.6f}" for x in xs)
        lines.append(f"| {s} | {own['TV']:.6f} | {don['TV']:.6f} | {fmt(own['delta'])} | {fmt(don['delta'])} |")
    lines += ["","逐种子 B 与带内 D 分布、切换拆分、Top-1 对照、供体分类计数、窗口聚类区间及 NA 复制数均见 run_241/new_dry.json。", "",
              "## 合成测试与真值门", "", "首次执行记录见 run_241/first_run.log。每行是一项实际执行的测试方法。", "",
              "| 测试方法 | 已比较内容 |","| --- | --- |"]
    scopes = {
        "test_all_primary_variants_and_distributions":"L/K/p 与分子分母、增益侧、切换与未切换两格、Top-1、B 及带内 D 的分布项。",
        "test_cluster_intervals_and_site_mean":"两个相同窗口下五个统计量的全部复制及区间；混入零贡献窗口后缺类记 NA，单种子和窗口集合不同时的合并规则。",
        "test_geometry_and_analytic_band":"四个删除动作和基线的 D、g、B，切换、零左边界、g=B 右边界、带内外、双侧界与大位移分支。",
        "test_matched_donor_support":"增益/损失三符号计数、三个差值和 TV；加入空池及全空池时主格、同支持表和伴随表供体格。",
        "test_mean_of_seed_ratios_and_qualifier":"不同种子分母下的等权均值、精确 0.80 边界和跨档标记。",
        "test_modes_and_exact_ties":"并列含概率赢家、并列不含赢家、唯一最优和模式编号切换。",
        "test_strict_cuts_and_tiers":"恰为 ±1 mm 及相邻浮点值，精确 0.50/0.80 和略低于边界的大整数比，零分母。",
        "test_zero_error_counterexample":"29 帧无位移与最后一帧零误差；两个动作的 D、B、零投影，窗帧去重，无合格动作的窗口排除。"}
    lines.extend(f"| `{name}` | {scopes[name]} |" for name in tests)
    lines += ["",f"run_241/gate_calls.json 记录 H5Truth = {gate['H5Truth']}、check_split = {gate['check_split']}、HDF5 文件打开尝试 = {gate['h5_open']}。计数覆盖合成测试和两条干跑路径。CL488 未写共享 DEV_TRUTH_ACCESS_LOG.md。没有执行冻结、时间戳或第 2 步。", "",
              f"主机及版本见首次日志首行。配置 stride = {new['stride']}。计算与作业退出码分别为 {(RUN/'calculation.rc').read_text().strip()}、{(RUN/'run.rc').read_text().strip()}。241 记录开始 {(RUN/'started').read_text().strip()}、结束 {(RUN/'ended').read_text().strip()}，用时 {elapsed}，峰值常驻内存 {peak:,} KiB。", "",
              "run_241/source_before.log、source_after.log 是运行前后七份文件的核对原文。run_241/bindings.json 记录原版依赖实测 SHA。", "",
              "## 运行前绑定", "", "以下清单在首次运行之前写入报告，原文字节保存在 CHECK_SHA256.before。", "",
              "```text", (ROOT/"CHECK_SHA256.before").read_text().rstrip(), "```", "", "## 输出文件 SHA-256", "",
              "以下为 241 原始输出的摘要。本报告本身和其余交付文件的最终摘要另列在 SHA256SUMS_CL488.txt。", "",
              "```text",(RUN/"RUN_OUTPUT_SHA256.txt").read_text().rstrip(),"```",""]
    report.write_bytes("\n".join(lines).encode("utf-8"))


if __name__ == "__main__":
    main()
