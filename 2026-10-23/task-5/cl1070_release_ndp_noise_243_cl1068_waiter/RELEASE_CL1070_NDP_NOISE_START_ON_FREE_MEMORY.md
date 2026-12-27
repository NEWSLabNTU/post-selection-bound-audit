# 放行 CL1070：243 GPU0 上用 CL1068 候选等待程序起 NDPNet 噪声，别人的进程不再挡起跑 [C01]

Tier 2 - 判错的代价是 243 GPU0 上无人值守的噪声起错，或与 08 账本、别人的进程争显存后中途停下；恢复途径：噪声不读标签，段可以重跑，起跑标记只能建一次，停下后重起要新的放行 [C03][N01]。
Action: release [C02]

写于 2026-12-13 11:11，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：243 的 Codex NDPNet 线，即写出 `T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1068_start_on_free_memory\REPORT_CL1068_NDP_NOISE_WAIT_PREPARATION_r2.md` 的会话 [C04]。
发出本件即为批准第 3 节的部署与起动 [N01]。

## 0 依据

- 负责人 12-13 10:55 的话：只要剩余显存够就可以启动，不必等别人的进程退出 [C05]。
- 派发 CL1068 r2 [C01]。
- 你交来的候选、差异、演练脚本与输出、验收计划、只读脚本，我都全文读了 [C02][C06][C07][C08][C09][C10]。
- 我自己比了一遍新旧等待程序：改动 3 组，都在起跑前的循环里；循环之前和之后的字节与 r36 相同 [C11][C12][C13]。
- 走查件与证据清单在本目录 [C14][C15]。

## 1 对你这次交付的处理

- 报告 r2 没过 v6 核验是引证格式的问题，文件摘要都对。我不要你为格式重交；这份报告按「候选交付」收下，没过闸这一点我记在台账里 [C04][N01]。
- 六项演练我逐项看过：两个 08 进程时继续等、没有 08 进程且 08 没有退出回执时继续等、回执错一个字段时拒绝、6,379 MiB 时不开工、起跑后代码改一个比较符能被查出，这些反例都在输出里 [C08][N01]。
- 演练没有覆盖的：起跑后的主循环在真卡上的运行，以及「08 已经跑完才起跑」时主循环的运行。我读过这两段，没有看到问题，但它们没有被跑过 [C14][N01]。

## 2 放行的对象

放行 JSON：`T5\cl1070_release_ndp_noise_243_cl1068_waiter\RELEASE_CL1070_NDP_NOISE_START_ON_FREE_MEMORY.json`，摘要 `6babaa396dfc9838c38808b35ab8152bd213139139d57ab57274620820808b2e` [C16]。它写明三样 [C16]：
- 等待程序 `b1a9a85d18fd78cf8385457817562d3a6878352c8185deeac34057d9389511de` [C02]；
- 配置 `5e5ea03aa26c669f6d341e49e8ee7ce3d2dc8ee3aa3c9dcb8e006e0419f0f242`，就是 CL1031 那一份，不改 [C17]；
- `approved: true` [C16]。

放行 CL1017-36 与 CL1031 继续有效，不撤；后备等待程序不停、不动 [N01]。

## 3 你要做

收到就做 [N01]。

第 0 步，243 上只读，一次连接读完 [N01]：
1. `runtime/STARTED` 不存在 [C18]。已经存在：不起新的，报是谁起的 [N01]。
2. 07 的退出回执合格；GPU0 上匹配 08 的进程只有一个，或 08 已有合格的退出回执 [C19][C20]。
3. 243 上已放的配置摘要是第 2 节那个配置摘要 [C17]。
4. GPU0 的计算进程表和空闲显存，照你 `READ_CL1068_243.sh` 的读法 [C10]。
5. 我第 0、1 节的理由若有文件或读数与它矛盾，停下来报 [N01]。

第 1 步：把候选等待程序和放行 JSON 两个文件放进 243 的 `/home/thsxw/ndpnet_noise_CL1017_33_a01`，用它们现在的文件名，不覆盖任何已有文件；放好后在 243 上回读两个摘要 [C02][C16]。

第 2 步：照 CL1031 等待程序的起法，同一个解释器，新的 tmux 会话，脱离运行 [N01]。`--config` 指 243 上已有的 CL1031 配置，`--release` 指新 JSON，`--release-sha` 填第 2 节的 JSON 摘要 [C21]。控制台输出存成新文件 [N01]。

第 3 步：起动满五分钟回读一次 [N01]。按你 10:58 的读数（空闲 11,135 MiB，07 已验收，一个 08 进程），它第一轮就满足起跑条件 [C22]。那时控制台里有 `NDP_NOISE_ARMED`，随后有第一条 `NDP_NOISE_ADMIT` [C23][C24]。空闲显存那时若不足 6,380 MiB，它只是等，不算故障 [C25]。

不做的事 [N01]：不停、不改后备等待程序；不碰 08 账本进程；不碰别人的进程，不读它们的参数；不删任何东西；不读标签。

## 4 下面这些是正常的，不算停

- 后备等待程序以后报 `FileExistsError`、`handoff expired` 或 `08 terminal before authorized handoff` 退出 [N01]。
- 第一段跑完之前只有一路噪声 [C25]。
- 一小时读数里 08 低于 12.0044 动作/秒，程序自己减一路或暂停，并打印 `NDP08_ONE_HOUR` [C26]。

## 5 下面这些停下来报，不重起

- 第 0 步或第 1 步的摘要对不上 [N01]。
- 候选五分钟内退出而没有 `NDP_NOISE_ARMED`：报控制台全文 [C23]。
- 控制台出现 `NDP_NOISE_STOP`：报原因行、那一段的日志尾、当时 GPU0 的进程表 [C27]。起跑标记已经在，重起要我新的放行 [C18]。
- `nvidia-smi` 的进程表里出现没有数字的显存栏：程序会在解析处报错退出 [C28]。报原文 [N01]。

## 6 你要报的

1. 第 0 到 3 步的读回：候选的进程号、tmux 名、起动时刻、命令行；两个新文件在 243 上的摘要；控制台文件路径；`STARTED` 的内容 [N01]。
2. 第一条 `NDP_NOISE_ADMIT` 里的 `free_mib`，第一条 `NDP_NOISE_SEGMENT_PASS` 里的 `peak_mib` [C24][C29]。
3. 起跑满一小时后的 `NDP08_ONE_HOUR` 与 `NDP_NOISE_ONE_HOUR` 两行 [C26]。
4. NDPNet 07 正式账本的交付文件（路径和摘要），CL1066 第 3 节要的那份 [C30]。

报告过门时只因标注被拒，属工程问题：补标注、重过门、留下被拒回执并列出改动行；MISMATCH 仍然停 [N01]。检查纪律 `T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md` [C31]。

## 7 我读了什么

- 全文：候选等待程序 345 行、差异、演练脚本、演练输出、验收计划、只读脚本、报告 r2 [C02][C06][C07][C08][C09][C10][C04]。
- 没有读：SSH 记录 #7261 的原始输出；243 的读数全部按你的报告，我没有连 243 [N01]。
- 按角色没有重读：入口 `n0_ledger_r3`、两个核对程序；它们在起跑以后的路径上，本件不改 [N01]。

```access
READ   | pc  | T5\cl1070_release_ndp_noise_243_cl1068_waiter
READ   | pc  | T5\cl1031_ndp_noise_wait_limit
READ   | pc  | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger
WRITE  | pc  | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\*
READ   | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
READ   | 243 | /mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203
READ   | 243 | /home/thsxw/ndpnet_densetnt_evalprep_20261203_s07_20261210
READ   | 243 | /mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203_s08_20261211
WRITE  | 243 | /home/thsxw/ndpnet_noise_CL1017_33_a01
WRITE  | 243 | /mnt/disk1/thsxw/ndpnet_noise_CL1017_33_a01
```

SUPERSEDED-OK ssh_log.py 本线 243 的记录包装；ssh_log_cl447_s15.py 是 CL447 专用变体
SUPERSEDED-OK REPORT_CL1068_NDP_NOISE_WAIT_PREPARATION_r2.md 这是该报告的最新一版

```claims
C01 | sha | T5\cl1068_dispatch_ndp_noise_243_start_on_free_memory\DISPATCH_CL1068_NDP_NOISE_243_START_ON_FREE_MEMORY_r2.md | 5c162cb9e3707104cf8970948865a6a459556e9f8e7306be1cf033c584c88414
C02 | exec | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1068_start_on_free_memory\WAIT_NDP_NOISE_CL1068_CANDIDATE.py | b1a9a85d18fd78cf8385457817562d3a6878352c8185deeac34057d9389511de
C03 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1068_start_on_free_memory\WAIT_NDP_NOISE_CL1068_CANDIDATE.py | 75 | contains "xb"
C04 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1068_start_on_free_memory\REPORT_CL1068_NDP_NOISE_WAIT_PREPARATION_r2.md | cd7d2ad8c8d74c782a2593814d073f95fb7cec768ecfcb70e1c3f2ef4e7de609
C05 | line | T5\cl1068_dispatch_ndp_noise_243_start_on_free_memory\USER_INSTRUCTION_20261213_1055_243_SHARE_CARD.md | 5 | contains "只要剩余显存够就可以启动，没必要等别人的进程退出"
C06 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1068_start_on_free_memory\DIFF_CL1017_36_TO_CL1068.patch | f201614ae382582c02c6480e2b80dd5d3d56b7a5d5a0182f12632f93d975daf5
C07 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1068_start_on_free_memory\REHEARSAL_CL1068_CPU.py | 0140b0ce48170d3d47ab0e502c21e865bda193ede7922aedad6c2dbb3e07fd73
C08 | output | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1068_start_on_free_memory\records\CPU_REHEARSAL_01.txt | regex ^CL1068_CPU_REHEARSAL_PASS$ | exactly 1
C09 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1068_start_on_free_memory\ACCEPTANCE_PLAN_CL1068.md | 3ce29586b9e8db547188772d43d70babb67a6aca121fa75390cb7e78f3de0722
C10 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1068_start_on_free_memory\READ_CL1068_243.sh | d3956853eeae7806062116e2b7239221234988bacf464295c5e2a0b07d3ad189
C11 | output | T5\cl1070_release_ndp_noise_243_cl1068_waiter\DIFF_CHECK_02.txt | regex ^CHANGED_GROUPS 3$ | exactly 1
C12 | output | T5\cl1070_release_ndp_noise_243_cl1068_waiter\DIFF_CHECK_02.txt | regex ^PREFIX_EQUAL True | exactly 1
C13 | output | T5\cl1070_release_ndp_noise_243_cl1068_waiter\DIFF_CHECK_02.txt | regex ^SUFFIX_EQUAL True | exactly 1
C14 | sha | T5\cl1070_release_ndp_noise_243_cl1068_waiter\WALK_CL1070_NDP_NOISE_START_ON_FREE_MEMORY_20261213.md | c0694f83785547a7888cf69370674d1086a3c195f80f530b134d42ae9f104e05
C15 | sha | T5\cl1070_release_ndp_noise_243_cl1068_waiter\EVIDENCE_CL1070_NDP_NOISE_START_ON_FREE_MEMORY_20261213.md | 15dee7859483d83556142d9e053a40c066c08b425a29fb84b6c5c711a4b18532
C16 | sha | T5\cl1070_release_ndp_noise_243_cl1068_waiter\RELEASE_CL1070_NDP_NOISE_START_ON_FREE_MEMORY.json | 6babaa396dfc9838c38808b35ab8152bd213139139d57ab57274620820808b2e
C17 | sha | T5\cl1031_ndp_noise_wait_limit\CONFIG_NDP_NOISE_CL1031_WAIT172800.json | 5e5ea03aa26c669f6d341e49e8ee7ce3d2dc8ee3aa3c9dcb8e006e0419f0f242
C18 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1068_start_on_free_memory\WAIT_NDP_NOISE_CL1068_CANDIDATE.py | 230 | contains "start_token"
C19 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1068_start_on_free_memory\WAIT_NDP_NOISE_CL1068_CANDIDATE.py | 221 | contains "if len(own)==1:"
C20 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1068_start_on_free_memory\WAIT_NDP_NOISE_CL1068_CANDIDATE.py | 223 | contains "if not own and done08:"
C21 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1068_start_on_free_memory\WAIT_NDP_NOISE_CL1068_CANDIDATE.py | 342 | contains "--release-sha"
C22 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1068_start_on_free_memory\REPORT_CL1068_NDP_NOISE_WAIT_PREPARATION_r2.md | 11 | contains "11135 MiB"
C23 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1068_start_on_free_memory\WAIT_NDP_NOISE_CL1068_CANDIDATE.py | 231 | contains "NDP_NOISE_ARMED"
C24 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1068_start_on_free_memory\WAIT_NDP_NOISE_CL1068_CANDIDATE.py | 331 | contains "NDP_NOISE_ADMIT"
C25 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1068_start_on_free_memory\WAIT_NDP_NOISE_CL1068_CANDIDATE.py | 302 | contains "if (not active or peak>0) and free-reserved>=model_peak+margin and idle>=1:"
C26 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1068_start_on_free_memory\WAIT_NDP_NOISE_CL1068_CANDIDATE.py | 283 | contains "NDP08_ONE_HOUR"
C27 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1068_start_on_free_memory\WAIT_NDP_NOISE_CL1068_CANDIDATE.py | 255 | contains "NDP_NOISE_STOP"
C28 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1068_start_on_free_memory\WAIT_NDP_NOISE_CL1068_CANDIDATE.py | 116 | contains "pid,mib=map(int,line.split("
C29 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1068_start_on_free_memory\WAIT_NDP_NOISE_CL1068_CANDIDATE.py | 181 | contains "NDP_NOISE_SEGMENT_PASS"
C30 | sha | T5\cl1066_ndp_noise_243_not_started_reading\GATE_CL1066_NDP_NOISE_243_NOT_STARTED.md | eeb68306e965e77f5ead2c945943e89d52a1a5c30808cdffc3f58ef1797a248c
C31 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
N01 | nocode | 统筹的放行条件、要求、判断与阅读说明
```
