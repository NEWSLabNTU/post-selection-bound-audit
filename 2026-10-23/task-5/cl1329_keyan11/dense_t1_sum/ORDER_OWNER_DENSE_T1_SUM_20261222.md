# 负责人批示原文：DenseTNT-CL1330-T1-a01 只读汇总导出

收到方式：负责人在科研（11）会话里直接发来，台北 2026-12-22 约 18:50 收到；本文件由科研（11）在 18:57 照录，未改字。

---

批准对 DenseTNT-CL1330-T1-a01 做一次只读汇总导出。只取已经写好的汇总，不新增真值读取、前向、重抽、重拟合或调参。沿用 12 月 22 日四组导出跑通的那支程序和收件办法，改字段名单，本机用合成数据走通一次实际调用链后执行，不另设审批。

只读 restricted_summary.json、joint.json、三份 seed.json。不打开 actions.jsonl、components.npz、私表、标签。

只取：
1. restricted_summary.json：gates 三颗的点值、上下端和是否过门；per_seed 与 views 下 F0-36-weight6 的全部行，含点值、95% 带、未定义次数和判级；delta_mm。
2. 三份 seed.json 的 summary：E、H、Hdel、Hdelall、Hcomb、H_nat、model_minus_CV 的窗数、均值、95% 带、中位数和四分位数；top_5pct_H_share。
3. 三份 seed.json 的 controls：first 下 R_swap、H_cv_zero、H_cv、G_direct、G_direct_forced、P_del、G_rank 的窗数、均值、出手数、出手率和出手窗均值；K2；K7。
4. joint.json 的 extension.projection.site：状态、L 与 K 的点值和带、支持数、原登记句子。状态不完整就只报状态。

核对：F0-29 的 C_eval、N6、S、W1、W2、W4 与已收主表全精度相等；两份先验的 C_eval 彼此全精度相等。不符即停，只报字段名。小格抑制照原样保留，缺项留空。

结果只在原受限账户内交给主线总表，不外发。不占 MTR 与 NDPNet 正在用的卡和进程名额。NDPNet 的 T1 首读用同一份清单，与主表一次交回。
