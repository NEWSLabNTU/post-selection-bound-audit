# 补充 04 从本次合成输出定位差异 [C7300][C7360]
Tier 1 - 只核原合成，不接研究输入 [C7300]。
Action: run
台北 2026-12-31 16:01:27，补充 04 原岗接原 241 普通口，一小时内受理一次，复用原现场解释器与同次输出，沿第七版双技能与纪律 v4 及相邻回执，原口无在途再发 [C7300][C7012][C7013][C7014][C7351][C7356]。
1. 仅从 T5 执行下文原件，首句限显卡帮助弃流，后续禁卡，严禁真实数据、业务账本、标签、预测、封存物及本机演练 [C7300][C7106][C7189][C7351]。
```powershell
python -B cl131_post_seed2_tools/phase_b/ssh_log.py 10.4.42.241 --script "D:\Codex\2026-10-23\task-5\cl_supp04_paired_futures_20261229\cpu31\REQUEST_241_31H3_COMPARE.sh" --timeout 21600
```
2. 保留 #13037 原判，只核该次合成留存的输入摘要与数组，原合成参照随请求一次交入，仅在 241 内存解压，不重新生成、不重算实验、不另存文件 [C7300][C7106][C7360][C7361][C7362][C7363]。
3. 原岗值守终收，仅回原请求的同值、差异汇总及退出状态 [C7300][C7106]。不可转逐窗逐抽明细，不能据汇总相同改判输入。异常保留原证，不重发 [C7300][C7106]。
SUPERSEDED-OK ssh_log.py 仅用原口，常量不执行 [C7300][C7189]。

```access
READ | pc | /home/thsxw/cl131/
NOWRITE | pc | /home/thsxw/cl131/  # [C7189] ssh_log.py:12,36-58 literals only [C7189][C7301]
READ | pc | /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL131_probe/
NOWRITE | pc | /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL131_probe/  # [C7189] ssh_log.py:12,36-58 literals only [C7189][C7301]
READ | 241 | /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
READ | 241 | /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python3.10
RUN | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log
NOWRITE | 241 | /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python  # account metadata only or discard [C7106][C7300]
NOWRITE | 241 | /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python3.10  # account metadata only or discard [C7106][C7300]
RUN | 241 | T5\cl_supp04_paired_futures_20261229\cpu31\REQUEST_241_31H3_COMPARE.sh
WRITE | 241 | /dev/null  # help only [C7300][C7106]
READ | 241 | /home/thsxw/supp04_31h_cpu2/cl_supp04_paired_futures_20261229/records/b3/timing.txt
NOWRITE | 241 | /home/thsxw/supp04_31h_cpu2/cl_supp04_paired_futures_20261229/records/b3/timing.txt  # synthetic result only [C7106][C7300]
READ | 241 | /home/thsxw/supp04_31h_cpu2/cl_supp04_paired_futures_20261229/records/b3/timed.npz
NOWRITE | 241 | /home/thsxw/supp04_31h_cpu2/cl_supp04_paired_futures_20261229/records/b3/timed.npz  # synthetic result only [C7106][C7300]
```

```claims
C7300 | plan | SUPP04-31H3.P1-P3
C7301 | plan | LOG.P1-local-only
C7012 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C7013 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C7014 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C7351 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_native_31h.json | a6e68c83e6060ef7cd0d421f7d66019d75fea2ff45d37e7a52119f05093364ca
C7189 | exec | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C7356 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP04_r5_PAIRED_FUTURES.md | 35c3e7eae713dbf8d2cb92f5da2d8dc1caac2ecfd4c8819458aca6e7806f5f8a
C7106 | exec | T5\cl_supp04_paired_futures_20261229\cpu31\REQUEST_241_31H3_COMPARE.sh | adf6aac351428270e370b20772a4eb2c436e11b3c76d30cd633b6371efd6a86d
C7360 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\13037_10.4.42.241\stdout.txt | b40d2964e5b65e47767550ec85c8cd66dbacb38dac2ec772e3727e46fa10badc
C7361 | sha | T5\cl_supp04_paired_futures_20261229\records\b3\timed.npz | 6eb3e9c23181feeabb323b1b83215d4cfe0d5528ef905b4efdecee3cb16c25b6
C7362 | sha | T5\cl_supp04_paired_futures_20261229\records\b3\timing.txt | ecc0527486cce5da816913ffc3c64529e18b753c273b26f285c0889bf3fab631
C7363 | sha | T5\cl_supp04_paired_futures_20261229\cpu31\REQUEST_241_31H2.sh | f9a64d393e91ed6c3d818489e491f341e0591162a53fbe76f3b29e5d7b7221bc
```
