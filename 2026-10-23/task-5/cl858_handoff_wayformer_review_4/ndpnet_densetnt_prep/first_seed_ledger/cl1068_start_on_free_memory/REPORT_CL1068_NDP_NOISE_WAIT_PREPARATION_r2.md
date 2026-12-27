# CL1068 交付：243 NDPNet 噪声等待候选与只读状态

Tier 1 - 如果起跑条件搞错会误排计算；当前只交候选和替身结果，没有部署，回到原程序即可。
Action: none

本报告 r2 取代未交付的 REPORT_CL1068_NDP_NOISE_WAIT_CANDIDATE.md。首次报告格式核验拒绝记录保留：未设 Windows 的 T5_ROOT，报告文件名被识别成候选件，且数条摘要行缺引证；本版只修报告归类、引证和路径解析，不改候选、计划、观测或预期。 [N01]

1. **候选只改起跑前循环** [C03][C04][C06]。07 验收不变；每轮严格读取 08 的已有退出回执：恰好一个匹配的 08 进程允许通过，其他进程不计入身份条件；两个匹配继续等；零匹配且 08 回执合格才按 08 终态通过。08 回执存在但不合格先断言，不走起跑标记。原有共享起跑标记、后续显存/CPU/磁盘准入、08 一小时限速、段失败处理逐字节保留。配置继续用 CL1031 原件，等待上限 172800 秒 [C05][C06]。
2. **本机 CPU 替身演练通过六项** [C06][C07]。使用候选实际等待循环、原回执核验、后续实际准入谓词、调度选择器、排他标记与显存进程表解析。首路显存边界 6380 MiB：6380 允许进入，6379 不开工；没改 08 的 12.0044 动作/秒下限。替身只检查运行入口，不声称真任务实际吞吐或实际显存峰值。未重复运行与此次差异无关的旧模型/SQLite 产物生产。
3. **243 一次只读 #7261**，服务器 10:58:19，PC 11:01:39 台北，SSH 退出 0 [C08][C09][C10]：
   - GPU0 空闲 **11135 MiB**。唯一 08 账本进程 PID 1015678，12/11 20:43:08 起，5104 MiB，所有者及命令均与 08 绑定相符。另两条非我方进程：PID 1201249，12/13 09:40:46 起、6999 MiB，CarlaUE4；PID 1315097，09:41:19 起、8746 MiB，Python，具体任务未知。未读取非我方进程参数。 [C09][N01]
   - 原等待会话无活 pane，日志尾为 `handoff expired`。CL1031 后备仍在，tmux `ndp_noise_cl1031_172800`，PID 3109583，启动 12/12 20:53:02；控制台日志为空，完整命令在 SSH 输出。tmux 服务 PID 不当成活等待程序。
   - `runtime/STARTED` 不存在；07 退出 0，终态时间 06:51:54，5858 窗、3299254 动作、回读标记存在；回执的模型、种子、预测数、权重与动作表摘要都与 CL1031 绑定一致。 [C09][N01]
   - 08 未见退出，3839/5858 窗、2211967/3299254 动作。对比本会话前次 10:35:19 的 3779 窗、2190969 动作，23 分钟增加 20998，约 15.22 动作/秒；日志进度行没有逐行时戳，未取得两个相隔约一小时的实读，**不能把这个短区间当一小时保护判据**。若仅沿用短区间速度，剩余纯计算约 19.8 小时，不含验收或争用变化，不作保证。 [C09][N01]
4. **没有部署、没有启停任何进程，也没有读标签**。本次快照显存过首路门槛，不等于已经启动或可绕过新的放行 JSON。

## 第 0 步

CL1068 r2 和 CL1066 实际摘要与收到值匹配，两份相邻 CLAIMS 都以 RESULT: PASS 结尾且各自绑定当前摘要 [C01][C02]。既有原文的单进程等待、原阈值和共享标记与候选修改前的源码一致；07 成功和后备仍在由 #7261 证实，无矛盾。遥测并不证明其他用户的任务会稳定占用当前显存。

## 验收计划

运行前定稿见同目录 ACCEPTANCE_PLAN_CL1068.md，演练逐项预期与观测在 records/CPU_REHEARSAL_01.txt [C06][C07]。六项测试、正反例、作用边界均在该文件。 [C11]

## 前提文件与读取范围

- 前提（1–2）：CL1068 r2、CL1066 及相邻 CLAIMS；CL1031 放行全文及绑定配置字段，r36 调度器全文，旧 34 R2 演练脚本全文，旧 34 交付演练段，纪律 v4。此次候选、差异、计划、CPU 脚本与原输出逐件绑定。
- 前提（3）：READ_CL1068_243.sh，SSH #7261 的请求、stdout、空 stderr、meta；本会话前次 10:35:19 读数仅供粗估。未取得一小时边界读回。应有而未见：STARTED、08 退出回执（查询原文可核）。 [C08][C09][C10][N01]
- 工具：原 CL131 SSH 记录器和本机 Python；使用记录器在本机写回显，远端脚本只有只读命令。未打开模型权重、预测内容、生产标签或其他用户程式参数；未重开旧 N0 证据。
- 本轮指令检查（Codex 当前工具记录，人工逐项）：本机只在任务新子目录和包装器日志路径新写；CPU 演练在临时替身目录产生/清理假回执；远端读脚本只查询 GPU、进程/会话、精确日志和回执字段，不含起停、发信号、删除或服务器写入。尝试 `commit_gate.py --help` 只读失败：此脚本把首参当草稿路径；正式按登记用法执行，不更改任何检查项。 [C08][N01]

```claims
C01 | sha | T5\cl1068_dispatch_ndp_noise_243_start_on_free_memory\DISPATCH_CL1068_NDP_NOISE_243_START_ON_FREE_MEMORY_r2.md | 5c162cb9e3707104cf8970948865a6a459556e9f8e7306be1cf033c584c88414
C02 | sha | T5\cl1066_ndp_noise_243_not_started_reading\GATE_CL1066_NDP_NOISE_243_NOT_STARTED.md | eeb68306e965e77f5ead2c945943e89d52a1a5c30808cdffc3f58ef1797a248c
C03 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1068_start_on_free_memory\WAIT_NDP_NOISE_CL1068_CANDIDATE.py | b1a9a85d18fd78cf8385457817562d3a6878352c8185deeac34057d9389511de
C04 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1068_start_on_free_memory\DIFF_CL1017_36_TO_CL1068.patch | f201614ae382582c02c6480e2b80dd5d3d56b7a5d5a0182f12632f93d975daf5
C05 | sha | T5\cl1031_ndp_noise_wait_limit\CONFIG_NDP_NOISE_CL1031_WAIT172800.json | 5e5ea03aa26c669f6d341e49e8ee7ce3d2dc8ee3aa3c9dcb8e006e0419f0f242
C06 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1068_start_on_free_memory\REHEARSAL_CL1068_CPU.py | 0140b0ce48170d3d47ab0e502c21e865bda193ede7922aedad6c2dbb3e07fd73
C07 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1068_start_on_free_memory\records\CPU_REHEARSAL_01.txt | 6c84904e2384f5fd7c25b3cacd775fa1109e1062daba64d78bdb36ff8fc02a59
C08 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1068_start_on_free_memory\READ_CL1068_243.sh | d3956853eeae7806062116e2b7239221234988bacf464295c5e2a0b07d3ad189
C09 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\7261_10.4.42.243\stdout.txt | 01d35ccb76e08b5eb9e766d21a9c6357578170424ccf1f15c02fb076e76cf000
C10 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\7261_10.4.42.243\meta.json | bdc66a5ace5e2ef7e6aac540963a7cf978cccac236c2cb9ad515040342fcc999
C11 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1068_start_on_free_memory\ACCEPTANCE_PLAN_CL1068.md | 3ce29586b9e8db547188772d43d70babb67a6aca121fa75390cb7e78f3de0722
N01 | nocode | 报告流转、前次本会话读数的短区间算术及未验证时段说明；不新增判据。
```
