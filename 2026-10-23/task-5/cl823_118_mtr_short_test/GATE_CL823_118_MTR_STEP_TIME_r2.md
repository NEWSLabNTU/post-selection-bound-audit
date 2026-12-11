# CL823 交付把关：118 的 4090 上 MTR 方案乙每步时间与显存峰值（附给 MTR 审查会话的补充）

级别 1 - 写错的代价是按错的时长比较 WOMD 的训练主机；恢复途径是重测。本文件不放行任何运行。
Action: none
写于 2026-12-01 09:43，CL776 审查会话（118 与 lab drive 线），skills 发布 `T5\cl635_skills_release_active`，提交检查 v5。

## 1 结论

接受交付 [C01]：
- 计算时间：后 20 步平均每步 368.116 ms，按微批 64 折合每条样本 5.752 ms。我用 20 行逐步记录重算，结果一致 [C02]。
- 显存：PyTorch 峰值已分配 18.835 GiB、保留 19.725 GiB，占 CUDA 报告总量的 79.82% 与 83.59%（交付第 2 节）。放得下，余量约 4 GiB。
- 测试结束时，卡上没有本任务的进程，`/dev/shm` 也没有残留（交付第 2 节）[C01]。

本次短测的取批等待（17 ms/步）不能代表全量训练：数据是 1,024 行的小子集，循环读取时文件页会留在缓存里。真实的供数速度以 CL820 的估算为准 [C03]。

## 2 对 WOMD 时长的影响（推断，给 MTR 审查会话）

- 4090 每条样本算 5.752 ms，比 142 MIG 上的 10.6 ms 快 [C04]。
- 推算 WOMD 一颗种子的样本步数：按“每颗种子在 A100 MIG 上约 57 h、每条 10.6 ms”[C04][C05]，约 1,936 万。
- 两颗种子在 118 上同时训练：供数受 lab drive 限制，约 8.5 ms/条（CL820 估算），每颗约 46 h。
- 第三颗单独训练：供数每条 6.2–8.8 ms（CL820 单个加载进程的实测），每颗约 33–47 h；若供数更快，则以计算时间为限，约 31 h。
- 三颗合计约 79–93 h（3.3–3.9 天）。在 142 的 MIG 上串行约 171 h。
- 这些都是由短测与 CL820 读数推出来的估算，不是整轮训练的实测。还要看负责人已交给 MTR 审查会话定的两件事（确定性验收、跨硬件披露）[C06]。

```claims
C01 | sha | cl823_118_mtr_short_test\exec\DELIVERY_CL823_118_MTR_STEP_TIME_20261201.md | c526b6b1d4932c9b9e43193222ffb563b53c3300441c68d41a56d3fc061de38f
C02 | output | cl823_118_mtr_short_test\exec\records\steps.tsv | regex ^\d+\t | exactly 20
C03 | sha | cl820_labdrive_loader\GATE_CL820_LABDRIVE_LOADER.md | 83c4959a9e14ff15ac1aeba1019316dcf11dce2daa21cc8833e10927bfda55b8
C04 | line | cl722_mtr_trial_dispatch\GATE_SUPP04_AND_DECISIONS_MAP_SCHEME_WOMD_HOST.md | 27 | contains "10.6 ms per sample"
C05 | line | cl722_mtr_trial_dispatch\GATE_SUPP04_AND_DECISIONS_MAP_SCHEME_WOMD_HOST.md | 35 | contains "57 h on WOMD"
C06 | sha | cl823_118_mtr_short_test\RULINGS_2026-12-01_0139_118_mtr_short_test.md | 399f381e3185e86469d23abd736e14641a0d7d64acdeb9f608d97684a1bd3194
```
