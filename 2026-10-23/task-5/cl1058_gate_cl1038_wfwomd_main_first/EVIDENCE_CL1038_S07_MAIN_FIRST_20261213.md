# 证据表：种子 07 主账本先行这一次运行，之后的检查要用到什么，由谁在什么时候写下

Tier 2 - 判错的代价：运行之后说不清放行文件有没有被换过、种子 07 是否与种子 06 同样地跑；恢复途径：各段可经统筹的放行件重做 [C01]。
Action: none

写于 2026-12-12 23:54，会话「科研（8）」（统筹）。“由谁写下”一栏从将要运行的程序读出 [N01]。

| 谁要用 | 证据 | 由谁写下 | 只在什么时候有 | 谁来比、何时 | 状态 |
|---|---|---|---|---|---|
| M-2：接续时放行文件还是起跑那一份 | 步骤一的 `moved_aside` 事件与步骤三的 `moved_back` 事件里的 release_sha256；种子 06 等待程序 launch 事件里的同一个值 | 步骤程序第 154、212 行 [C02][C03]；等待程序第 204 行 [C04] | 运行时写入，之后一直在 | 步骤程序自己在改名前比 [C05][C06]；我在交付里再比一次 | 运行会留下 |
| M-2：余下各段各跑一次 | 种子 06 后续链 events 里的 segment_start、segment_end | 等待程序第 212、228 行 [C07][C08] | 一直在 | 执行方的性质检查 m2，链结束后 [C09] | 运行会留下 |
| M-1：种子 07 两段先于种子 06 的零幅闸 | 各段 segment_start 的时刻 | 同上；种子 07 的在它自己两个等待程序的 events 里 | 一直在 | 我在交付里按时刻比 | 运行会留下。种子 06 的时刻只到秒 [C10]，步骤程序的到毫秒 [C11]；同一秒内的先后要看 decisions 与 events 的行序 |
| M-3：我方至多一个计算进程 | 每段运行期间每 30 秒一行的卡读数（每个计算进程、用户、显存） | 等待程序的 sampler [C12] | 只在段运行期间；之后补不了 | 我在交付里看有没有两个我方进程 | 运行会留下 |
| 别的用户占多少、段是否因此失败 | 同一份卡读数；失败段的运行台全文 | 同上；运行台由等待程序落盘 [C13] | 同上 | 我，段失败时 | 运行会留下 |
| M-6：种子 07 与种子 06 同样地跑 | 核对工具对真实清单的输出，末行 RESULT | `check_m6.py` [C14]，执行方在 PC 上 | P6 落地之后、步骤二之前 | 执行方；不是 PASS 就不发步骤二 | 发步骤二之前取得 |
| 步骤二带的是已读过的程序 | 步骤二脚本里打包的各成员摘要 | 生成工具 [C15] | 生成时 | 执行方报告各成员摘要；我对照下列四个值 [C16][C17][C18][C19] | 发步骤二之前取得 |
| 分配器设置到了等待程序 | 起跑脚本从 /proc 读回的那一行 | 起跑脚本 [C20] | 等待程序活着的时候；之后补不了 | 脚本自己比，不符就不放放行文件 | 运行时取得，写进步骤二的 console_0.txt |
| 第二段门槛怎么来的 | 交接程序的 threshold 事件（峰值、两个常数、算出的门槛、两个封存摘要） | 交接程序第 106 行 [C21] | 一直在 | 我在交付里按规则重算 | 运行会留下 |
| 速度（重算种子 08 的余量、噪声怎样分卡） | 各段 segment_end 里的 wall_seconds；各段头里的遍数与秒数 | 等待程序第 228 行 [C08]；段程序自己的头 | 一直在 | 我 | 运行会留下；段头里具体有哪些字段，我这次没有重读段程序 |
| 每个脚本起跑时卡上的情形 | 每个脚本开头的 nvidia-smi 全文与时刻 | 各步骤脚本的开头两行 [C22] | 只在那一刻 | 执行方的 SSH 记录在 PC 上 | 运行时取得 |
| CPU 预检通过 | `preflight_s07_console.txt` 里的 PREFLIGHT_PASS 与 PREFLIGHT_RC 0 | 预检脚本 [C15] | 一直在 | 步骤二起跑前自己查 [C23] | 发步骤二之前取得 |

## 运行之后拿不到的

- 段运行期间的卡读数只有 30 秒一行。两行之间别的用户涨了又落，看不到 [C12]。段若因显存不够失败，运行台里的报错是另一份证据 [N01]。
- 步骤一改名那一刻等待程序正在做什么，没有记录；只能从 decisions 的最后一行和 events 的行序推断 [N01]。

这两条都不是任何登记条款要的量，不挡放行 [N01]。

```claims
C01 | line | T5\cl1028_wfwomd_switch_handover_gate\RELEASE_CL1028_WFWOMD_S06_SWITCH_AND_HANDOVER_r2.md | 3 | contains "全程不读标签，每一段都能经统筹的放行件重做"
C02 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\cl1038\card_step.py | 154 | contains "self.event('moved_aside', release_sha256=launched"
C03 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\cl1038\card_step.py | 212 | contains "self.event('moved_back', release_sha256=launched)"
C04 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7g\waiter.py | 204 | contains "event('launch', release_sha256=doc['_sha256']"
C05 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\cl1038\card_step.py | 135 | contains "sha(release.read_bytes()) == launched"
C06 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\cl1038\card_step.py | 208 | contains "sha(aside.read_bytes()) == launched"
C07 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7g\waiter.py | 212 | contains "event('segment_start', n=n"
C08 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7g\waiter.py | 228 | contains "event('segment_end', n=n, segment=p['segment'], rc=rc, sealed=sealed, wall_seconds=seconds)"
C09 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\cl1038_rehearsal\check_props.py | afe0c26716893a166a67023f6f767fcd7c98258d07c9588f8e4b2c4b2fd78d1f
C10 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7g\waiter.py | 38 | contains "isoformat(timespec='seconds')"
C11 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\cl1038\card_step.py | 29 | contains "isoformat(timespec='milliseconds')"
C12 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7g\waiter.py | 78 | contains "if stop.wait(cfg['sample_seconds']):"
C13 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7g\waiter.py | 221 | contains "console_%02d_%s.txt"
C14 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\cl1038_rehearsal\check_m6.py | 6e7309533371494322c2eece032ee8061cf2ff4c8b2222a501c7a4d26f4eea34
C15 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\cl1038\make_main_first.py | 28a45f7d587cf9869cf67c78ce7b9b78f0d2281ab0eaa08812ee18a503fc7c26
C16 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\cl1038\card_step.py | 2540f4d74d983fa5cf6c8fb2d8b8ea5d24f701c72ff6c3b51b0635a435179095
C17 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\handover\handover.py | 3431505206ec72a0a2a28b94f8cc382b61aa485b3333e8d0223158ef59766ba2
C18 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\cl1038\make_main_release.py | 3d76d496af28dc76c54338d9e4e97d196029b9c88b2692c0a2584e62ad44170f
C19 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7g\waiter.py | 62bdb63a13bf573dbb77aed633a79ac496a4d9a007f25f692406ee4da1c9d06c
C20 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_cl1038\s07_EXAMPLE\arm_segment_1_241.sh | 10 | contains "STOP the allocator setting did not reach the waiter; no release is placed"
C21 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\handover\handover.py | 106 | contains "event('threshold', peak_reserved_bytes=peak"
C22 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\cl1038\make_main_first.py | 56 | contains "nvidia-smi"
C23 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\cl1038\card_step.py | 179 | contains "'PREFLIGHT_PASS' in text and 'PREFLIGHT_RC 0' in text"
N01 | nocode | 统筹的读法与判断
```
