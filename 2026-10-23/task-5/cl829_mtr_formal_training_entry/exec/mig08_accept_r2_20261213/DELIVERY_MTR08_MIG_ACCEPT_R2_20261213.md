# 08 的 MIG 验收重做通过，正式训练已开始 [C01]

Tier 2 - 判错的代价是一次约一周的训练；恢复途径：检查点逐轮归档，旧目录和全部原始记录都在。
Action: none

写于 2026-12-13 16:05，CL829 MTR nuPlan 执行会话。收件：科研（8）。依据：负责人 12-13 14:49 的原话“现在修” [C02]。

## 1 结果

- **验收：** 14:59:16 开始 [C03]，15:28:42 通过 [C01]。上次停下的 ref_c 这次正常退出 [C04]。续跑比较通过 [C05]。
- **开训：** 启动器 15:28:57 被调用 [C06]。15:59:14 链日志记到第一步 [C07]，离启动 1,816.8 秒 [C07]。
- **训练在用的卡：** 142 的 GPU0，显存 21,494 MiB [C08]。自动续跑守护已转为 RUNNING [C09]。

## 2 改了什么

- **验收程序：** 换目录名，删掉改副本目录的那一行，以及只给它用的常量 [C10][C11]。判据没有动 [N01]。
- **七份配置：** 只换目录名 [N01]，在 142 上都能解析 [C12]。
- **链程序：** 一共 4 行 [C13]。3 行是配置；另 1 行让它只接受 08，免得误启动第二条 07 链 [C14]。这一行超出了“只改配置”，请知悉 [N01]。

## 3 上卡前后核过的

- **续跑配置：** 用第一次 ref_a 在 142 上的真实检查点试。新程序的续跑绑定与 ref_a 相同，入口接受；旧程序被拒，原因同上次 [C12]。
- **其余演练：** 验收判定 7 例、链 14 例都符合计划 [C12]。核对程序自测 6 项都能抓到错 [C15]。
- **ref_c 之后各步的路径和配置：** 全部存在、对得上 [C16]。这一项是验收开跑后 3 分钟补核的，那时还没跑到这些步 [N01]。
- **旧链没有调用过启动器：** 旧状态目录里没有启动标记 [C17]。第一次验收的目录未变 [C18]。

## 4 一次启动失败

14:57 第一次放在 tmux 里启动，程序还没动作就被关掉了 [C19]。原因是我把输入和两路输出全部重定向，对照试验重现了这一点 [C20]。改用 setsid 后正常 [C03]。

## 5 速度：目前比 06 慢

| 第 20 到 232 批 | 每批秒数 |
|---|---|
| 08（现在） | 1.43 [C21] |
| 06（同一段） | 0.89 [C21] |

照这个速度直推，40 轮要 175.6 小时 [C21]，约 12-20 23:30 训完 [N01]。按 06 的速度是 12-18 晚 [N01]。这只是开头几分钟，第一轮跑完才算数 [N01]。

- **不像是显卡的问题：** 开训后 GPU0 没有降频 [C22]。同样的短训，MIG 每批 0.813 秒 [C23]，整卡 0.758 秒 [C24]，只差约 7% [N01]。
- **更像是数据盘在争抢：** `/tmp3` 在 sdc 上 [C25]。20 秒里它忙了 19.1 秒 [C26][C27]。读它的是 MTR nuPlan 08 和 Wayformer WOMD 08 两个训练 [C28][C29]。这是推断，没有单独试验过 [N01]。
- **可能的连带影响：** Wayformer WOMD 08 也可能被拖慢，我没有量它 [N01]。

我 17:37 和 20:33 再各量一次 [N01]。现在不需要你们决定什么 [N01]。

```claims
C01 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\read_train08_1543.txt | regex ^\{"event": "ACCEPTANCE_PASS", "pid": 2678443, "result_sha256": "f1f4e6d4699287fb7201af1c962c3cfca28711d925499840c0d99cef2b60ec2a", "t": "2026-12-13T15:28:42\+08:00", .+$ | exactly 1
C02 | sha | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\OWNER_APPROVAL_FIX_AND_RERUN_20261213.md | 09a65eccd5f9f58b46f4c3dc70b77034f46d8311f26821c5c505bb67f53913b3
C03 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\arm_r2_02.txt | regex ^\{"event": "ACCEPT_START", "pid": 2678443, "t": "2026-12-13T14:59:16\+08:00", .+$ | exactly 1
C04 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\read_r2_1524.txt | regex ^\{"detail": \{"mig_memory_mib_peak_sampled": 21600, "rc": 0, .+"name": "ref_c", "ok": true, .+$ | exactly 1
C05 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\read_r2_1524.txt | regex ^\{"detail": .+"mode": "resume", "result": "PASS", .+"name": "resume", "ok": true, .+$ | exactly 1
C06 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\read_train08_1543.txt | regex ^\{"event": "LAUNCH_CALL", .+"t": "2026-12-13T15:28:57\+08:00", .+$ | exactly 1
C07 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\read_train08_1559.txt | regex ^\{"event": "FINAL", .+"outcome": "TRAINING_STARTED", "pid": 2678443, "seconds_after_launch": 1816\.8, "t": "2026-12-13T15:59:14\+08:00", .+$ | exactly 1
C08 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\read_train08_1559.txt | regex ^GPU-d675772b-2b14-5155-8855-14786b425f58, 2694963, 21494 MiB$ | exactly 1
C09 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\read_train08_1543.txt | regex ^\{"attempt": "cl829-mtr-nuplan-s20261008-a0001", "checkpoints": 0, "event": "RUNNING", .+$ | exactly 1
C10 | sha | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\DIFF_accept_mig08_r1_r2.txt | 1d5e5a2e2bf0446040ab578f76f6ed3900e05c3228d7c75ae356312c6518a012
C11 | sha | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\package\acceptance\tools\accept_mig08.py | dd6eae4c8c43dc60f3c5c98cc53a08b20dd973d11b9aa3dab4379715a768b738
C12 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\check_deploy_r2_01.txt | regex ^RESULT PASS$ | exactly 1
C13 | sha | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\DIFF_chain_mtr_r1_r2.txt | 52d4a11a34ec1bbbc12799918655f92895e7fd2260f55fcdb9231f4b8816bc19
C14 | sha | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\package\chain\chain_mtr.py | c3c1bdaf2e89021d6a7ebcbf83eda666a2ebcac0d3139b0df85ac5596b2c2c26
C15 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\check_deploy_r2_selftest_01.txt | regex ^SELFTEST PASS 6 of 6$ | exactly 1
C16 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\later_steps_01.txt | regex ^RESULT PASS$ | exactly 1
C17 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\later_steps_01.txt | regex ^OLD_CHAIN_LAUNCHER_NEVER_CALLED$ | exactly 1
C18 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\deploy_r2_01.txt | regex ^FIRST_TREE_UNCHANGED$ | exactly 1
C19 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\arm_r2_01.txt | regex ^no server running on /tmp/tmux-1000090/mtr08r2$ | exactly 1
C20 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\tmux_probe_02.txt | regex ^a: no server running on /tmp/tmux-1000090/probe142a$ | exactly 1
C21 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\read_disk08_1604.txt | regex ^08 from batch 20 to 232: 1\.4331 s/batch; 06 same 0\.8908; linear 40 epochs 175\.6 h$ | exactly 1
C22 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\read_slow08_1601.txt | regex ^ +HW Slowdown +: Not Active$ | exactly 1
C23 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\read_slow08_1601.txt | regex ^MIG acceptance native_a today +batch_s +n 14 median 0\.813 .+$ | exactly 1
C24 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\read_slow08_1601.txt | regex ^whole-card short native_a 12-02 +batch_s +n 14 median 0\.758 .+$ | exactly 1
C25 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\read_disk08_1604.txt | regex ^/dev/sdc ext4$ | exactly 1
C26 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\read_disk08_1604.txt | regex ^sdc sectors_read 18039049178 .+ busy_ms 722055108$ | exactly 1
C27 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\read_disk08_1604.txt | regex ^sdc sectors_read 18039204602 .+ busy_ms 722074232$ | exactly 1
C28 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\read_disk08_1604.txt | regex ^cl829-mtr-nuplan-s20261008/MTR_NUPLAN processes 10 read_bytes [0-9]+$ | exactly 2
C29 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\read_disk08_1604.txt | regex ^womd-s20261008-v1-application-corrected processes 10 read_bytes [0-9]+$ | exactly 2
N01 | nocode | executor's own statement about what was kept, when a check was made, and what is asked
```
