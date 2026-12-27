# WALK CL1015：Wayformer nuPlan 31 槽第一轮，转换阶段在定稿字节上的实跑走查（r2）[C01][C02]

Tier 2 - 判错的代价是转换已打开一颗或几颗开发打分后失败或留不下首次打开时刻，那几颗要另批访问、换新根 a02 重做；恢复途径：按访问草稿逐颗结账，不自动重跑 [C03]。
Action: none
写于 2026-12-11 16:58，会话「科研（7）」，技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。

**替代关系：** 本件取代原 WALK 的转换部分，即 W0 到 W6 [C04]。拟合部分（W7 到 W14 与 R）不在本件范围，拟合放行时另写 [N01]。

**结论：放行转换。** 打开之前的各步都有演练，或有花费前的拒绝；打开之后只有一行未在真实规模下演练，即 V5 的内存。我把它改成了执行方的第 1 步前提，见 V5 行 [N01]。

**范围。** 我读过的定稿字节：包装 [C05]、入口 [C02]、打分读取 [C06]、转换包装脚本 [C07]，以及正式配置 [C08]。运行清单共 47 行 [C09]，这四个文件的摘要都在清单里 [N01]。

## 走查表

| 步 | 输入 | 留给下一步 | 可能失败 | 代价 | 演练覆盖 |
|---|---|---|---|---|---|
| V0 部署：运行包解到输出根之外的新目录；配置、授权、访问快照复制到 241 并核摘要 | 运行包、配置 [C08]、授权 [C10]、快照 [C11] | 241 上四份字节 | 摘要不符 | 花费前 | 执行方步骤，摘要逐个核 [N01] |
| V1 包装主进程：核清单 47 项；核配置、授权 stage=convert、快照摘要；正式分支只认 GPU1 配置与 a01 根 [C12][C13]；加锁 [C14]，新建运行目录 [C15]，脱离会话起 worker [C16] | 同上 | 运行目录、JOB.json、PID.json | 任一核验不符 | 花费前 | 核验已演练；正式分支在建输出前拒绝的两种调用已演练 [C17]；脱离起 worker 未演练，发生在打开任何东西之前 [N01] |
| V2 worker：再核清单；读快照字节，复制进运行目录并核两边摘要 [C18]；起子进程时清空可见 GPU [C19] | 快照 | ACCESS_LOG_SNAPSHOT.bin、stdout.ts.log | 摘要不符 | 花费前 | 与演练同一函数 [N01] |
| V3 入口：再核授权与快照 [C20]；核六个绑定输入；31 槽计数等于配置的期望值 [C21] | 特征、折、缓存、matched、统计 | 无 | 不符 | 花费前 | 演练里对真实特征只读计数为 1,000/655/636/624 [C22] |
| V4 三条预留按字节段核完 [C23]，三颗账本与回执元数据核完，然后才建输出根 [C24] | 快照、账本、RECEIPT | 输出根 a01 | 预留或回执不符；根已存在 | 花费前，根不建 | 预留错一字节就拒绝，已演练 [N01] |
| V5 逐颗打开打分：打开 WINDOWS.jsonl 后打印首次打开标记 [C25]，随后整文件读入内存 [C26]；投影、写片 | 该颗打分目录 | projection、slice | 摘要、支持、不可评分窗；内存 | 该颗已花费，按草稿单独结账 [C03] | 结构在 20 窗合成件上走过；真实规模的内存峰值未测。**执行方第 1 步前提**：只用 stat 读三颗 ACTIONS.jsonl 与 WINDOWS.jsonl 的大小，不打开文件；最大一颗两文件之和乘 12 超过当时的 MemAvailable 就停 [N01] |
| V6 三片组装、写转换回执 [C27] | 三片 | labels/、CONVERSION_RECEIPT.json | 片校验 | 三颗都已花费，重做须新根 | 合成件 [N01] |
| V7 worker 写退出记录：起止时刻、返回码、首条报错 [C28] | — | EXIT.json | — | — | 已演练；首条报错只记 Traceback 标头，原因看 stdout.ts.log [N01] |

## 共享资源

- **GPU：** 转换不用 GPU。V2 清空了可见 GPU，241 GPU1 上 MTR WOMD 08 的训练不受影响 [C19]。
- **主机内存：** 241 上 AutoBot 多对象的开发运行可能同时在跑（第 84 条已预留，台账 15:13 有记），所以 V5 的前提按开跑那一刻的读数判断 [N01]。
- **系数 12 的来历（我的取值，属工程门槛）：** Python 把整份 JSON 行读成对象，常见占用是原文件的数倍；投影另要数组，取 12 留余量。超了不算科学失败，执行方停下报告即可 [N01]。
- **磁盘：** 241 /home 在 16:07 的可用字节为 1,943,110,352,896 [C29]。

```claims
C01 | sha | T5\cl1015_cl1012r2_gate_and_139_plan\GATE_CL1015_CL1012_R2_CPU_REHEARSAL.md | 9e2764633e01fa160008e47de38e0d02333cea55f25daa245596db522bdad494
C02 | sha | T5\wayformer_posttraining_ports\policy31\cl1012_r1\bound_launch_r4.py | d2798784bc6d3e3ea8eab9e85f2c305824b1ab10ce35df042877b195f780cf66
C03 | sha | T5\wayformer_posttraining_ports\policy31\cl1012_r1\DEV_ACCESS_ENTRIES_POLICY31_DRAFT_CL1012_r2.md | 5b96470fb17339ffffaf9553b9e82516199d298447c8b706a0215bc7e35a8cb4
C04 | sha | T5\cl1012_wf31_round1_prelaunch\WALK_CL1012_WF31_ROUND1_20261211.md | 2c7019d20435e5e8eedfb43fa47c09291a6ede70db8bd7157e06903609aaf51f
C05 | sha | T5\wayformer_posttraining_ports\policy31\cl1012_r1\stage_wrapper_r2.py | 0fcf0067102e911b9d6f97ed9413cf2106ac9ccb87198616f459345d4af7f020
C06 | sha | T5\wayformer_posttraining_ports\policy31\cl1012_r1\score_store_r4.py | b9abfa665e7d39a7fa382e19e0b282649d277546b6305242048d23e6938bf6fd
C07 | sha | T5\wayformer_posttraining_ports\policy31\cl1012_r1\wrap_convert_241_r2.sh | cdfc2013ceed5eb3828603926de3958cd6b13aa0c0a24c2af9964cbac8ba2d60
C08 | sha | T5\wayformer_posttraining_ports\policy31\bindings_20261211\FORMAL_PROFILE_CANDIDATE.json | d576452a7cad5de61ebfc5860a0052b1716a1d1ff23ca68f2887d0f72aba1cd0
C09 | sha | T5\wayformer_posttraining_ports\policy31\cl1012_r1\CL1012_RUNTIME_SHA256.txt | cc34e4ca16b3ea9b755c0e984a3ebef39e549cbb876c2f433d938adf18ebef49
C10 | sha | T5\cl1015_cl1012r2_gate_and_139_plan\AUTHORITY_CL1015_WF31_CONVERT.json | cff8604498bb01559b51e817b2278914335e5b619a12c2674a655e51582ca208
C11 | sha | T5\cl1015_cl1012r2_gate_and_139_plan\ACCESS_SNAPSHOT_CL1015_CONVERT.bin | 88fb7a407bebcd7309fea975af03fb2a579032a8417bf617296f5c695a5fa964
C12 | line | T5\wayformer_posttraining_ports\policy31\cl1012_r1\stage_wrapper_r2.py | 139 | contains "formal profile output outside the bound Wayformer roots"
C13 | line | T5\wayformer_posttraining_ports\policy31\cl1012_r1\stage_wrapper_r2.py | 136 | contains "formal profile must bind fixed 241 GPU1"
C14 | line | T5\wayformer_posttraining_ports\policy31\cl1012_r1\stage_wrapper_r2.py | 168 | contains "LOCK_NB"
C15 | line | T5\wayformer_posttraining_ports\policy31\cl1012_r1\stage_wrapper_r2.py | 169 | contains "d.mkdir(exist_ok=False)"
C16 | line | T5\wayformer_posttraining_ports\policy31\cl1012_r1\stage_wrapper_r2.py | 176 | contains "start_new_session=True"
C17 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6806_10.4.42.241\stdout.txt | 72 | contains "formal profile must bind fixed 241 GPU1"
C18 | line | T5\wayformer_posttraining_ports\policy31\cl1012_r1\stage_wrapper_r2.py | 82 | contains "if copied!=observed:"
C19 | line | T5\wayformer_posttraining_ports\policy31\cl1012_r1\stage_wrapper_r2.py | 88 | contains "env['CUDA_VISIBLE_DEVICES']=''"
C20 | line | T5\wayformer_posttraining_ports\policy31\cl1012_r1\bound_launch_r4.py | 276 | contains "u.get('access_snapshot_sha256')!=job['log_sha256']"
C21 | line | T5\wayformer_posttraining_ports\policy31\cl1012_r1\bound_launch_r4.py | 281 | contains "if counts!=p['expected_counts']:"
C22 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6806_10.4.42.241\stdout.txt | 53 | contains "WF31_F2_COUNTS (1000, 655, 636, 624)"
C23 | line | T5\wayformer_posttraining_ports\policy31\cl1012_r1\bound_launch_r4.py | 127 | contains "require_reservation(u, str(seed))"
C24 | line | T5\wayformer_posttraining_ports\policy31\cl1012_r1\bound_launch_r4.py | 142 | contains "root.mkdir(exist_ok=False)"
C25 | line | T5\wayformer_posttraining_ports\policy31\cl1012_r1\score_store_r4.py | 37 | contains "WF31_ACTUAL_SCORE_OPEN"
C26 | line | T5\wayformer_posttraining_ports\policy31\cl1012_r1\score_store_r4.py | 38 | contains "payload=f.read()"
C27 | line | T5\wayformer_posttraining_ports\policy31\cl1012_r1\bound_launch_r4.py | 164 | contains "CONVERSION_RECEIPT.json"
C28 | line | T5\wayformer_posttraining_ports\policy31\cl1012_r1\stage_wrapper_r2.py | 100 | contains "json_write(jobdir/'EXIT.json'"
C29 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6801_10.4.42.241\stdout.txt | 5 | contains "1943110352896"
N01 | nocode | coordinator's walk of the convert stage on the final bytes; my own reading and judgement
```
