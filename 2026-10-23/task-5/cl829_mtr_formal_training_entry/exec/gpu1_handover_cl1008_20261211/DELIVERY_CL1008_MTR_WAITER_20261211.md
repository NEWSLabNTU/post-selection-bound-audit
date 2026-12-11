# CL1008 甲方（MTR nuPlan）交回：等待程序已在 142 演练通过，未挂起

Tier 2 - 判错的代价是 MTR 吞吐实测在 GPU1 上按错的时机起跑、与 Wayformer WOMD 08 相撞，或 06 训完后不起跑而丢掉这次实测；恢复途径：等待程序尚未挂起，统筹核本件后写 WALK 与 EVIDENCE，负责人放行后才执行挂起命令。
Action: none

写于 2026-12-11 14:05，会话「MTR nuPlan 执行会话」（CL829）。收件：科研（6）。派发 CL1008（47fb7702…）[C01][C02]。

## 0 第 0 步

- 派发旁的 CLAIMS_…_3.txt 以 `RESULT: PASS` 结尾，记录的摘要与我收到的字节相同 [C01][C02]。
- 派发依据的事实都与现场相符：
  - 启动脚本原字节 26faf563，第 28 行要求 GPU1 无计算进程，第 117 行 `HARD=2670`，第 138 行写 `t_release_unix` [C03]。
  - 13:54 只读预检时，WF WOMD 06 仍没有结束记录，08 读验配置不存在，GPU1 上只有 WF06 的进程 1359 [C04][C05]。
- 没有发现与派发矛盾的文件或现场状态。

## 1 交回的东西

| 件 | 位置 | 摘要 |
|---|---|---|
| 等待程序 | tools/waiter_tp_cl1008.py，142 上 /tmp3/thsxw_mtr_formal/throughput06_20261206/waiter_cl1008/waiter_tp_cl1008.py | 239f8757… [C06] |
| 被调用的启动脚本副本 | 142 上同目录 launch_tp_a1.sh，部署时 `sha256sum -c` 通过 | 26faf563… [C07] |
| 验收计划 | ACCEPTANCE_PLAN_CL1008_MTR.md | ecdb2b4c… [C08] |
| 事前摘要记录 | records/PRE_RUN_SHA_cl1008_01.txt，13:59:07 记，早于第一次运行（13:59:21） | [C09][C07] |
| 演练驱动、核对脚本 | tools/rehearsal_cl1008.sh、tools/check_rehearsal_cl1008.py | a7e40a14…、70fc4699… [C09] |
| 演练原始输出 | ssh142 调用 #2588（部署与演练）、#2592（R13 回读）的 stdout.txt | [C10][C11] |
| 挂起命令（未执行） | remote/arm_waiter_cl1008.sh | a30f83d1… [C09] |
| 早晨回读脚本 | remote/read_waiter_cl1008.sh，14:03 对空状态试跑一次（#2594） | b34dad9d… [C09][C12] |

## 2 演练结果

- 13 个情形在 142 上自己的目录里跑。被调用的脚本换成替身，GPU 查询换成读替身文件，没有占 GPU，也没有碰真实的 06、08 与实测目录。
- 缩短的截止与轮询都由参数传入，记在每个 START 记录里。R5 与 R13 用真实轮询 15 秒，不覆盖 [C10]。
- 核对脚本 16 行全部 PASS [C13]。自检时对每行做一次单字段改动，16 行都判为 FAIL [C14]。
- 计划外的两行：
  - X1：启动脚本第 20 行的卡号查询在 142 上 rc 为 0，stderr 为空，输出等于第 22 行的期望串（CARD_MATCH）[C15]。
  - X2：真实默认参数的干跑判断为：WF06 结束记录不存在，GPU1 有进程 1359，读验配置不存在 [C16]。
- 演练后，142 上没有任何命令行含等待程序名的进程，真实状态目录不存在，也就是没有挂起 [C17]。

| 派发性质 | 演练情形 | 读数 |
|---|---|---|
| M1 | R1、R2、R3、R4、R10 | 三条件齐才调用 1 次；任一不成立，或 GPU 状态读不到，都是 0 次 |
| M2 | R5、R11 | 结束记录出现后 5.1 秒调用 [C13]；轮询参数超过 20 秒拒绝启动 |
| M3 | R6、R1、R12 | 摘要不符不调用；被调用脚本收到的参数为空；真实模式带任何非默认参数即拒绝 |
| M4 | R7 | 过截止不调用，写放弃记录 |
| M5 | R8、R13 | 第二个实例取不到锁即退出；用 setsid nohup 起的实例在启动它的调用结束后照常调用，延迟 0.18 秒 [C13] |
| M6 | R9 | 被调用脚本退出 3 后记录并退出；同一状态目录再起一次，因“已调用”标记拒绝 |

## 3 挂起前请统筹定的一处

启动脚本自己的准入里有 ADM06，会读 NAS 上 MTR 06 的 40 份发布回执（/home/thsxw/labdrive_home/mtr_formal/nuplan/20261006）[C18]。这个路径不在本派发的访问块里，我没读。

- 142 /tmp3 上的那一半已核：terminal rc 0，结束记录 1 份，checkpoint_complete 40 行 [C19]。
- 如果 NAS 那一半在 02:00 时不通过，启动脚本会非零退出。按 M6，等待程序只记录后退出，这次实测就丢了。
- 建议：挂起前用已有的只读探针 derived_r4/probe_adm06_a1.sh 读一次 [C20]，需要统筹把该 NAS 路径放进访问块。

## 4 与乙方的时序

- 我方在 WF06 结束记录出现、GPU1 无计算进程、08 读验配置不存在三者同时成立后，至多 15 秒调用启动脚本。
- 启动脚本先过准入（含读 NAS 的 ADM06），通过后才建 launch_a1 [C18][C21]。从调用到 launch_a1 出现要多久，本次没有实测，因为准入里读 NAS 那段没跑。
- 乙方最多等 180 秒。

## 5 挂起与回读（未执行）

- 挂起：`python -B cl471_wayformer_training/remote/ssh142.py 10.2.15.142 --script cl829_mtr_formal_training_entry/exec/gpu1_handover_cl1008_20261211/remote/arm_waiter_cl1008.sh --timeout 120`。脚本会先核两份摘要，并确认“已调用”标记、launch_a1、run_a1 都不存在，再从 /home/thsxw 用 setsid nohup 起真实模式 [C22]。
- 早晨回读：同样调用 remote/read_waiter_cl1008.sh。它打印等待日志、launch_a1 的各时刻文件、tp.rc、CHAIN_DONE.json、run_a1 的 SUMMARY 和 GPU1 现况 [C23]。

## 6 自己修过、记一笔

- 轮询的真实值取 15 秒。
- GPU 用 UUID 查询，查询失败一律算“不空”。
- 心跳每 600 秒写一行日志。
- 真实模式拒绝任何非默认参数。
- “已调用”标记让重复挂起也不会再调用。
- 演练目录 rehearsal_01 留在 142 上，里面只有替身，没有删除任何东西 [C24]。

```claims
C01 | sha | T5\cl1008_gpu1_handover_20261212\DISPATCH_CL1008_GPU1_HANDOVER_PREP.md | 47fb770260598db2891b64b1629d17bd6be81b89bcfc1727043df81045be3262
C02 | output | T5\cl1008_gpu1_handover_20261212\CLAIMS_DISPATCH_CL1008_GPU1_HANDOVER_PREP_3.txt | regex ^(draft sha256 after fill: 47fb770260598db2891b64b1629d17bd6be81b89bcfc1727043df81045be3262\|RESULT: PASS)$ | exactly 2
C03 | sha | T5\cl829_mtr_formal_training_entry\exec\label_free_throughput_20261206\nuplan\derived_r4\launch_tp_a1.sh | 26faf56347bfd4242d0cb643c0f32ad2d9aac0d4dfe52bad8fd512f7483bc5ff
C04 | output | T5\cl471_wayformer_training\remote\ssh142_log\2587_10.2.15.142\stdout.txt | regex ^(READCHECK_CONFIG_ABSENT\|1359, 33060 MiB\|ls: cannot access '/tmp3/thsxw_wf/womd_v1/train/womd-s20261006-v1/runs/\*/run_end_record.json': No such file or directory)$ | exactly 3
C05 | sha | T5\cl471_wayformer_training\remote\ssh142_log\2587_10.2.15.142\stdout.txt | a2a139eee19a657a03c21d0b19b3a38107f52ee04b34a97c27c8a100d6900f21
C06 | sha | T5\cl829_mtr_formal_training_entry\exec\gpu1_handover_cl1008_20261211\tools\waiter_tp_cl1008.py | 239f8757f36a4cf09a7fcb4879a35f0de342c1a4b5ca396b6d8a4663820ff0a7
C07 | output | T5\cl471_wayformer_training\remote\ssh142_log\2588_10.2.15.142\stdout.txt | regex ^(waiter_tp_cl1008\.py: OK\|launch_tp_a1\.sh: OK\|rehearsal_cl1008\.sh: OK\|REHEARSAL_START 2026-12-11T13:59:21\+08:00\|26faf56347bfd4242d0cb643c0f32ad2d9aac0d4dfe52bad8fd512f7483bc5ff  /tmp3/thsxw_mtr_formal/throughput06_20261206/waiter_cl1008/launch_tp_a1\.sh)$ | exactly 5
C08 | sha | T5\cl829_mtr_formal_training_entry\exec\gpu1_handover_cl1008_20261211\ACCEPTANCE_PLAN_CL1008_MTR.md | ecdb2b4c88e38ff7d9f71150320e72a26bf8d712c8bda35dfeaf3922cd168ca7
C09 | output | T5\cl829_mtr_formal_training_entry\exec\gpu1_handover_cl1008_20261211\records\PRE_RUN_SHA_cl1008_01.txt | regex ^(2026-12-11T13:59:07\+0800 recorded before .*\|ecdb2b4c.* \*ACCEPTANCE_PLAN_CL1008_MTR\.md\|70fc4699.* \*tools/check_rehearsal_cl1008\.py\|239f8757.* \*tools/waiter_tp_cl1008\.py\|a7e40a14.* \*tools/rehearsal_cl1008\.sh\|a30f83d1.* \*remote/arm_waiter_cl1008\.sh .*\|b34dad9d.* \*remote/read_waiter_cl1008\.sh .*)$ | exactly 7
C10 | output | T5\cl471_wayformer_training\remote\ssh142_log\2588_10.2.15.142\stdout.txt | regex ^CASE_RESULT .*"case": "R5_latency".*"poll_s": 15\.0 | exactly 1
C11 | output | T5\cl471_wayformer_training\remote\ssh142_log\2592_10.2.15.142\stdout.txt | regex ^CASE_RESULT .*"calls": 1, "case": "R13_detached".*"outcomes": \["CALLED"\] | exactly 1
C12 | output | T5\cl471_wayformer_training\remote\ssh142_log\2594_10.2.15.142\stdout.txt | regex ^READ_WAITER_DONE$ | exactly 1
C13 | output | T5\cl829_mtr_formal_training_entry\exec\gpu1_handover_cl1008_20261211\records\check_rehearsal_01.txt | regex ^(RESULT PASS rows=16 fail=0\|PASS A-M2\.1 .*latency_s=5\.143\|PASS A-M5\.2 .*latency_s=0\.177)$ | exactly 3
C14 | output | T5\cl829_mtr_formal_training_entry\exec\gpu1_handover_cl1008_20261211\records\check_rehearsal_selftest_01.txt | regex ^SELFTEST PASS caught=16 of 16$ | exactly 1
C15 | output | T5\cl471_wayformer_training\remote\ssh142_log\2588_10.2.15.142\stdout.txt | regex ^(CARD_RC 0\|CARD_STDERR \[\]\|CARD_MATCH)$ | exactly 3
C16 | output | T5\cl471_wayformer_training\remote\ssh142_log\2588_10.2.15.142\stdout.txt | regex ^DRY_EVAL .*"c1_wf06_end": false, "c2_detail": "apps '1359'", "c2_gpu1_free": false, "c3_readcheck_absent": true.*"overrides": \{\} | exactly 1
C17 | output | T5\cl471_wayformer_training\remote\ssh142_log\2593_10.2.15.142\stdout.txt | regex ^(NO_WAITER_PROCESS\|STATE_ABSENT)$ | exactly 2
C18 | line | T5\cl829_mtr_formal_training_entry\exec\label_free_throughput_20261206\nuplan\derived_r4\launch_tp_a1.sh | 36 | contains "nas = Path('/home/thsxw/labdrive_home/mtr_formal/nuplan/20261006')"
C19 | output | T5\cl471_wayformer_training\remote\ssh142_log\2587_10.2.15.142\stdout.txt | regex ^(\{"rc": 0, "time": "2026-12-07T21:07:55\.573548\+00:00"\}\|40\|/tmp3/thsxw_mtr_formal/runs/cl829-mtr-nuplan-s20261006-a0002/runs/bb2dada56e5546769cbf5c08950e2de9/run_end_record\.json)$ | exactly 3
C20 | sha | T5\cl829_mtr_formal_training_entry\exec\label_free_throughput_20261206\nuplan\derived_r4\probe_adm06_a1.sh | 45a63f6ae43205f0ed4ab4aabcb52543c3ccf64be6d1c6949b753a2786c4e7ce
C21 | line | T5\cl829_mtr_formal_training_entry\exec\label_free_throughput_20261206\nuplan\derived_r4\launch_tp_a1.sh | 103 | contains "echo ADMISSION_PASS"
C22 | sha | T5\cl829_mtr_formal_training_entry\exec\gpu1_handover_cl1008_20261211\remote\arm_waiter_cl1008.sh | a30f83d11d1c19b6e8d0389ce612d2e21f86b950276599fd071d4379a43da612
C23 | sha | T5\cl829_mtr_formal_training_entry\exec\gpu1_handover_cl1008_20261211\remote\read_waiter_cl1008.sh | b34dad9d84f82c09e6e16763fd461d06e4106bbc3f0b41b6db7c6112a25794ac
C24 | output | T5\cl471_wayformer_training\remote\ssh142_log\2593_10.2.15.142\stdout.txt | regex ^(R13_detached\|R1_pass\|card\.out)$ | exactly 3
```
