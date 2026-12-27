# 补充 CL1017-35：MTR WOMD 的 0.1 m 噪声改用登记算法，07 重算；N2 0.01 m 排在曲线之前；133 放不下的段改由 139 跑 [C01]

Tier 2 - 判错的代价是用不合登记算法的噪声进了读真值前的核对 T，要么核对过不了、要么数据作废重算；或者服务器上自动排着的队列跑错东西。恢复途径：噪声段不读标签，可以重算 [N01]。
Action: run [C14]

写于 2026-12-12 16:09，会话「科研（7）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：交付 `T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\SUPP28_CURVES_RECORD_20261212.md` 的「MTR WOMD（241）」会话（CL829 执行）[C01]。

## 0 现在就做

**在 133、139 两台的 0.1 m 噪声队列里都放上 `HOLD_NEW_SEGMENTS`** [C17]，直到第 1 条的登记算法版本就绪并演练通过。这样 08 的证书一结束，06 就不会照现有算法起跑 [N01]。正在跑的 08 证书段不动 [N01]。

## 1 0.1 m 的位移算法：改用登记算法

统筹逐条核过：
- 登记补充 01 第 3 条：源坐标先转 float64，加上 float64 位移，再转回原 dtype，不先把位移舍入到 float32 [C02]。
- 12-09 的入口先把位移转成 float32 再加 [C03]。
- 读真值前的核对 T 要求输入与登记算术逐位相同 [C06]。
- 别的线没有这个问题：NDPNet/DenseTNT 的入口 [C04] 和 MTR nuPlan 复用的 CL286 冻结函数 [C05] 都是 float64 相加。只有这一个入口不合登记 [N01]。

**裁定：**
1. 06、08 的 0.1 m（N1、N1b，以及 N2 的 0.1 m）改用登记算法再起跑 [N01]。
2. 07 的 0.1 m 全部用登记算法重算。每颗每台的工时，你估计 139 约 2.64 h、133 约 2.55 h [C10][C11]。
3. 07 已经算好的 float32 版本不删：改名挪进作废目录，在索引里标明"被登记算法版本取代"，NAS 上的副本照旧保留 [N01]。
4. **构造输入的代码用曲线程序里那一段登记算法** [C14]，不要再另写一份 [N01]。

**不选另一条路的理由：** 写更正、承认现有算法，等于让一条冻结的核对（T）放宽。补算每台只要约 2.6 小时，离 12/29 还远，划得来 [N01]。

**起跑前要过的核对：**
- 照登记的 T：全部抽取，加上全部 N2 动作；0.1 m 与 0.01 m 两个幅度都要；送进模型的输入与另写的登记算术逐位相同 [C06]。
- T 不用前向。你可以选两种做法之一：先在 CPU 上全量核完；或者在生产里，每一批在前向之前就地核对。哪种都行，但要覆盖全部，不能抽样 [N01]。
- 零幅 32 窗核对照旧 [N01]。

## 2 N2 的 0.01 m：要排，排在曲线之前

- 它是登记项目，还是重测读法的前提：三颗都要 R(0.01 m) ≥ R(0.1 m) [C08]。
- 搜索读法只用 0.1 m [C07]；更大幅度的曲线没有论文句门槛 [C09]。负责人 12-11 19:27 的原则是先主线、后辅助 [C15]。
- 用登记算法，每颗每台约 0.9 小时，这是你的外推 [C12][C13]。

## 3 每台的顺序（08 证书段结束后）

1. 06 的 0.1 m；
2. 08 的 0.1 m；
3. 07 的 0.1 m 重算；
4. N2 的 0.01 m，三颗，先 07、再 06、再 08；
5. 三条曲线，照补充 28 的次序。

前四项都排完，才开始第 5 项。133 上 DenseTNT 优先、`HOLD` 文件、空间门槛，这三条规则都照旧 [N01]。

## 4 133 的硬盘：不删，放不下的段改由 139 跑

- 服务器上的删除，要负责人亲笔写明主机和路径 [C16]。这次没有这样的话，所以不删任何文件 [N01]。
- 133 放不下的段，交给 139 跑：
  - 先按第 3 节算 133 的空间：07 重算再多要约 67.6 GB，这是你的估计 [C11]；
  - 放不下的段（主要是 06、08 那半边的曲线）在 139 的 `/mnt/wd` 上跑，那块盘 16:00 时还剩 2,422,039,805,952 字节 [C18]。
- 133 的空间门槛照旧：放不下就停下来等，不能写满 [N01]。
- 如果负责人之后写明主机和路径、批准删除，你再把段移回 133 跑 [N01]。

## 5 你要交的

1. `HOLD` 文件已放好的读回，两台都要 [N01]。
2. 登记算法版本的程序：路径和 SHA，与现有 0.1 m 程序的 diff；T 的结果；零幅核对结果 [N01]。
3. 按第 3、4 节重排的两台时间表，含外推的每段时长、空间账，以及 139 预计跑完的时刻 [N01]。
4. 以上就绪后，移除 `HOLD`，让队列照新顺序接着跑。这一步不用再等我放行 [N01]。若 T 或零幅核对有任何一项不过，就停下来报告 [N01]。

SUPERSEDED-OK ssh_log.py 本线服务器的记录包装；ssh_log_cl447_s15.py 是 CL447 专用变体

```access
READ   | pc  | T5\cl829_mtr_formal_training_entry\exec
WRITE  | pc  | T5\cl829_mtr_formal_training_entry\exec\*
READ   | pc  | T5\cl1020_mtr_resume_release
READ   | pc  | T5\cl1017_ndp08_243_and_118_reuse
READ   | pc  | T5\cl275_noise_controls_v0_2
READ   | pc  | T5\cl428_womd_addendum04_freeze
WRITE  | 133 | /var/tmp/thsxw_mtr_womd*
WRITE  | 133 | /home/thsxw/labdrive_home/mtr_formal/womd_241_20261205
WRITE  | 139 | /mnt/wd/thsxw
WRITE  | 139 | /var/tmp/thsxw_mtr_womd08_139_20261212
```

```claims
C01 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\SUPP28_CURVES_RECORD_20261212.md | 40a928f7a9d202c70047873d07b4e950be939f94969059ce08495111ca00e4d4
C02 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md | 32 | contains "不先把位移舍入到 float32"
C03 | line | T5\cl829_mtr_formal_training_entry\exec\label_free_throughput_20261206\womd\gpu0_a0016_20261209\womd_throughput_gpu0.py | 315 | contains ".astype(np.float32)"
C04 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\n0_ledger_r3.py | 19 | contains "Arithmetic: source value to float64, add the float64 displacement"
C05 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_noise_20261212\pkg\cl286_forward.py | 99 | contains ".astype(np.float64) + dx).astype(x.dtype)"
C06 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md | 16 | contains "等于按第 3 项的算术独立算出的值，逐位相同"
C07 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 240 | contains "只用 δ = 0.1 m"
C08 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 280 | contains "R(0.01 m) ≥ R(0.1 m)"
C09 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 254 | contains "均无论文句门槛"
C10 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\CURVE_TABLE_01.txt | 5 | contains "0.1 m per seed 2.64 h"
C11 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\CURVE_TABLE_01.txt | 10 | contains "0.1 m per seed 2.55 h 67.6 GB"
C12 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\CURVE_PROJECTION_01.txt | 5 | contains "N2 0.01 m per seed h 0.91"
C13 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\CURVE_PROJECTION_01.txt | 10 | contains "N2 0.01 m per seed h 0.88"
C14 | exec | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\curves_s28\noise_curve.py | 589912ffd0216ca53ad926561bc203d58fe7ab3080653ba1b52d9663b5257d18
C15 | ruling | T5\cl1017_ndp08_243_and_118_reuse\USER_INSTRUCTION_20261211_1927_NOISE_PRIORITY.md | 5 | contains "先把论文主线，结论主句给做好，再补充辅助实验"
C16 | sha | T5\cl1017_ndp08_243_and_118_reuse\SUPPLEMENT_CL1017_25_SERVER_DELETE_RULE.md | 9998a9f460b47f5cfc41ca4eb952062c3d807a6a52b35948ca4b326e9ab3b731
C17 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\tools\noise_driver_r5.sh | 32 | contains "HOLD_NEW_SEGMENTS"
C18 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ssh139_48_curves_start.txt | 14 | contains "2422039805952 /mnt/wd"
N01 | nocode | coordinator's rulings, order and instructions
```
