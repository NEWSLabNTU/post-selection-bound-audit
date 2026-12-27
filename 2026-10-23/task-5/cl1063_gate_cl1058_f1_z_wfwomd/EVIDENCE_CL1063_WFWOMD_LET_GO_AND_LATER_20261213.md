# 证据表：“失败后放开”与种子 07、08 的后续各段，之后的检查要用到什么，由谁在什么时候写下

Tier 2 - 判错的代价：运行之后说不清后续各段是从哪一份账本做的、放行文件有没有被换过；恢复途径：各段可经统筹的放行件重做 [C01]。
Action: none

写于 2026-12-13 00:55，会话「科研（8）」（统筹）。“由谁写下”一栏从将要运行的程序读出 [N01]。

| 谁要用 | 证据 | 由谁写下 | 只在什么时候有 | 谁来比、何时 | 状态 |
|---|---|---|---|---|---|
| F-1：放开发生在起跑步骤 stopped 之后 | 放开一步的 `start_step_failed` 事件（带起跑步骤的失败原因和放开程序的摘要）与 `moved_back` 事件的时刻；起跑步骤 EXIT.json 的时刻 | 放开程序 [C02]；步骤程序 [C03] | 运行时写入，之后一直在 | 我在交回里按时刻比 | 运行会留下 |
| F-1：放回的是起跑那一份 | `moved_back` 事件里的 release_sha256；种子 06 等待程序 launch 事件里的同一个值 | 步骤程序 [C03]；等待程序 [C04] | 一直在 | 步骤程序自己在改名前比 [C05]；我在交回里再比 | 运行会留下 |
| F-1：其余各段各跑一次 | 种子 06 后续链事件里的 segment_start、segment_end | 等待程序 [C06][C07] | 一直在 | 我，链结束后 | 运行会留下 |
| 放开时种子 07 的程序都不在了 | 放开一步在通过检查时不写下它看到的各程序状态 | 没有程序写 [N01] | 只在放开的那一刻 | 无 | **运行不会留下**。补法：执行方发出放开脚本的同一条命令里先打印三个目录的末条事件、EXIT 和进程是否在，由 ssh 记录留存 [N01] |
| Z-2：后续各段引用的账本就是起跑步骤封存的那一份 | 后续步骤 `threshold` 事件里的 reference、ledger、input_gates 三个封存摘要；起跑步骤 EXIT.json 的 seals；放行文件各段里的 ledger_seal_sha256 | 后续步骤 [C08]；步骤程序 [C09]；放行件工具 [C10] | 一直在 | 后续步骤自己在放之前比 [C11]；起跑脚本再用 sha256sum 比一次 [C12]；我在交回里比三处 | 运行会留下 |
| Z-1：与种子 06 的后续段相同 | 核对工具对真实清单的输出，末行 RESULT | `check_z.py` [C13]，执行方在 PC 上 | P6 落地之后、发后续步骤之前 | 执行方；不是 PASS 就不发 | 发之前取得 |
| Z-1：实际放上去的放行文件 | 后续步骤 EXIT.json 里的 release_sha256；放行文件本身留在 RELEASE 目录 | 后续步骤 [C14] | 一直在 | 我在交回里与种子 06 的放行文件逐段比（去掉种子自己的量） | 运行会留下 |
| 门槛是按规则算的 | `threshold` 事件里的峰值、上下文、余量和算出的门槛 | 后续步骤 [C08] | 一直在 | 我按同一个函数重算 | 运行会留下 |
| 跑的是已读过的程序 | 后续步骤 `armed` 事件里的程序摘要与配置摘要；`threshold` 事件里的 later_step_sha256；工具摘要在放之前比 | 步骤程序 [C15]；后续步骤 [C16][C17] | 一直在 | 我对照逐步表里的摘要 | 运行会留下 |
| Z-3：每段至多一次、我方至多一个计算进程 | 各等待程序的 segment_start、segment_end；段运行期间每 30 秒一行的卡读数（每个计算进程、用户、显存） | 等待程序 [C06][C07][C18] | 事件一直在；卡读数只在段运行期间有，之后补不了 | 我在交回里看 | 运行会留下 |
| 等另一颗种子时看到了什么 | 后续步骤每次变化的 `state` 事件：起跑步骤状态、前一条链状态、还在工作的我方程序目录名 | 步骤程序的等待函数 [C19]；后续步骤 [C20] | 一直在 | 我，出现两边同时起的疑问时 | 运行会留下 |
| 别的用户占多少、段是否因此失败 | 同一份卡读数；失败段的运行台全文 | 等待程序 [C18] | 只在段运行期间 | 我，段失败时 | 运行会留下 |

“运行不会留下”的一行不挡放行：它是放开那一刻的旁证，F-1 的判定不靠它；补法不改已读过的字节 [N01]。

正式读数要用的东西（各段封存、头、逐窗输出）由已放行的噪声程序写，种子 06 的放行件与证据表已覆盖，本表不重列 [C01]。

```claims
C01 | line | T5\cl1028_wfwomd_switch_handover_gate\RELEASE_CL1028_WFWOMD_S06_SWITCH_AND_HANDOVER_r2.md | 3 | contains "全程不读标签，每一段都能经统筹的放行件重做"
C02 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\cl1058\let_go.py | 30 | contains "self.event('start_step_failed', let_go_sha256="
C03 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\cl1038\card_step.py | 212 | contains "self.event('moved_back', release_sha256=launched)"
C04 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7g\waiter.py | 204 | contains "event('launch', release_sha256=doc['_sha256']"
C05 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\cl1038\card_step.py | 208 | contains "sha(aside.read_bytes()) == launched"
C06 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7g\waiter.py | 212 | contains "event('segment_start', n=n"
C07 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7g\waiter.py | 228 | contains "event('segment_end', n=n, segment=p['segment'], rc=rc, sealed=sealed, wall_seconds=seconds)"
C08 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\cl1058\later_step.py | 73 | contains "self.event('threshold', peak_reserved_bytes=peak"
C09 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\cl1038\card_step.py | 197 | contains "seals={f: sha((Path(f) / 'SEAL.json').read_bytes()) for f in c['sealed']}"
C10 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\cl1058\make_later_release.py | 51 | contains "ledger_seal_sha256=ledger_seal"
C11 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\cl1058\later_step.py | 63 | contains "sealed(c['ledger'], seals[c['ledger']], 'the ledger')"
C12 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\cl1058\make_later_release.py | 75 | contains "STOP ledger seal differs"
C13 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\cl1058_rehearsal\check_z.py | 80f006d59c1fe5d7a9dcd3e809129796c0affba124da1174c5788f684601b213
C14 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\cl1058\later_step.py | 83 | contains "release_sha256=S.sha("
C15 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\cl1038\card_step.py | 231 | contains "program_sha256=sha(Path(__file__).read_bytes())"
C16 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\cl1058\later_step.py | 74 | contains "later_step_sha256=S.sha(Path(__file__).read_bytes())"
C17 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\cl1058\later_step.py | 68 | contains "== c['tool_sha256']"
C18 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7g\waiter.py | 78 | contains "if stop.wait(cfg['sample_seconds']):"
C19 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\cl1038\card_step.py | 102 | contains "self.event('state', **shown)"
C20 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\cl1058\later_step.py | 59 | contains "dict(main_step=main, chain_before=chain, others_at_work=others)"
N01 | nocode | 统筹的读法与判断
```
