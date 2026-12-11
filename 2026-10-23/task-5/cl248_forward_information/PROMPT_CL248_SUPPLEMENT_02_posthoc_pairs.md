# CL248 补充 02：由已存的逐窗总收益补算几组配对差（事后追加；不读 dev H5 真值）

执行方：做 CL248 的同一个 Claude Code 会话。审查方派发，2026-11-18 00:2x。主派发、规格 v1.1（c9493dc0…）与修订 01 不变；CL248 的报告与输出不改。

## 性质

这些配对差是审查方**看过 CL248 结果之后**提出的，属事后追加，不是规格 v1.1 的主量。报告里照此标明。不改任何定义，不重新调参，不重跑 CL248。

## 做什么

输入只用 CL248 真实运行留在 241 的三个文件 `cl248_fwdinfo/v2/real/out/PER_WINDOW_TOTALS_s<种子>.csv`（先核 SHA 与 `SHA256SUMS_CL248.txt` 一致，并核 `window_id` 顺序与 `dev.window_id` 一致）。列名即 CL248 所写：`baseline`、`C|F0…F3`、`CG|F0…F3`、`S|F0…F3`、`Cc|F0`、`CGc|F0`、`Sc|F0`。

对下列每一组，用 CL248 所用的同一函数 `cl244_run.paired(rep, ua, ub)`（即 `rep.mean_q(ua − ub)`）算每个系统的配对差与名义带；三系统平均照 CL248 的 `rep.average`。不新写聚合或重抽代码。

1. 额外前向相对 S0 原生模态：`CG|F3 − CG|F1`、`CG|F2 − CG|F1`、`S|F3 − S|F1`、`S|F2 − S|F1`、`C|F3 − C|F1`。
2. 相对耦合调参的 F0：`CG|F1 − CGc|F0`、`S|F1 − Sc|F0`、`S|F3 − Sc|F0`、`CG|F3 − CGc|F0`。
3. 耦合调参下的执行器与门槛：`CGc|F0 − Cc|F0`、`Sc|F0 − CGc|F0`。
4. 跨用法：`CG|F1 − S|F3`、`CG|F1 − Sc|F0`。

另报一项集中度（只用 `CG|F1 − baseline` 的逐窗差）：每个系统中，差值非零的窗口数与天数；正贡献最大的 5 个 vehicle-day 占全部正贡献的比例；去掉贡献最大的 1 天、3 天之后的三级均值（不给带）。只给这些聚合数，不列窗口或天的标识。

## 约束

- 只连 241；只在新建目录 `/home/thsxw/cl131/cl248_fwdinfo/supp02/` 下写；CPU，`nice -n 19`，线程不超过 4；开工前 `nvidia-smi`；不碰任何进程；不用 `sudo`；不使用多代理编排。
- **不构造 `H5Truth`、不调用 `check_split`、不打开 dev H5。** 构造 `Reporter` 需要经 `load_env` 打开真实标签表（与 CL248 相同的解锁文件）：这算一次查看由 dev 标签算出的量，在 `T5\cl149_seed2_usability_gate\DEV_TRUTH_ACCESS_LOG.md` 追加一条（用途"CL248 补充 02：事后配对差，只读标签表与已存的逐窗总收益"）。若不打开标签表也能得到同一个 `Reporter` 的聚合与带（给出依据），就不打开，并在报告里说明。
- 不读 confirmation、封存集或非自车目标。
- 自检：用本脚本重算 `S|F3 − S|F0` 与 `CG|F3 − CG|F0`，须与 CL248 `SUMMARY.json` 的两个主终点（点值与带）逐位一致；不一致即停，写 `REPORT_CL248_SUPP02_STOP_01.md`。

## 回报

`T5\cl248_forward_information\REPORT_CL248_SUPP02.md`：开头写明"事后追加"；一张表列出上面 13 组配对差（三系统平均与每个系统，点值与带）；集中度一节；自检结果；访问日志条目；脚本与 `SHA256SUMS_CL248_SUPP02.txt`。只给数字，不解读。回复里给出报告的完整 SHA-256。
