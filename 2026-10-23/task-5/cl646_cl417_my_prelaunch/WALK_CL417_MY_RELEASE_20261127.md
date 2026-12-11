# CL646 真实运行走查：CL417 M_Y 放行（接替 11-24 走查中与 M_Y 有关的各行）

级别 2 - 写错的代价是 M_Y 的整套看守与启动包在放行后停住或启动失败，要重新打包安装，损失以天计的卡时；恢复途径是按负责人 11-23 的规则以新身份从头再来，不涉及任何标签读取。
Action: read-only
写于 2026-11-27 10:38，审查方，skills 发布 `T5\cl635_skills_release_active`，核对纪律 v4 [C22]。收件：交付了 `originals_3030` 五份原件 [C01] 的会话。输入：现行看守程序 [C02]、最终包的启动脚本摘要表 [C03] 与 M_Y 三份启动脚本 [C04][C05][C06]、M_X 放行时的写入请求 [C07]、v3 首批读数 [C08]、取回的终态与比对原件 [C01][C09][C10]、11-24 的走查 [C11]。写入目标：本文件与它的回执。下游：M_Y 放行的决定。可能的花费：第 5 节请求一次只读预查和两份脚本的准备，不写 241、不启动任何进程。

**当前决定：M_Y 尚未放行。** 缺两样：第 5 节的只读预查结果，以及写放行行的脚本（要经我逐行审过并由负责人签字）。除此之外没有阻塞行。

## 1 已具备的条件

| 条件 | 结果 | 依据 |
|---|---|---|
| v3 成功终态 | `completed_finished`、`finished`、100 轮、末轮检查点摘要 f152b9e2… | 取回的终态原件 [C09] |
| v3 对 v2 逐轮比对 | 我在本机用同一判定器重跑取回的比对原件，输出与服务器保存的判定输出逐字节相同；E1 至 E5 通过，覆盖 1 至 100 轮，`ALL_HOLD` | [C10][C12][C13] |
| 回执链 | `after_023` 至 `after_099` 共 77 个，连续无缺（脚本核） | [C14] |
| 在跑的看守程序就是我读的这份字节 | M_X 放行请求在写入前校验了看守程序文件摘要 9b5b5a5a…、摘要表 40faf538…、进程号 3927280 与启动刻度；3029 号读数里同一进程号仍在 | [C07][C15][C02][C03] |
| v3 在自己的正式运行里记录了初始参数与首个前向 | `initial_state_recorded`（参数摘要 b8b01e0d…）与 `initial_state_first_forward` 两个事件俱在 | [C08][C16] |
| 两个正式入口相同 | 我解码了最终包三份启动脚本内嵌的 19 个文件：M_Y 正式与 M_X 正式的 `train_entry.py` 摘要相同，smoke 用的是未修订入口 | [C04][C06] |

终态原件写明 `disturbed` 为真、策略 `continue_disclose` [C17]：训练期间卡上有他人进程。逐轮比对与 v2 相同，说明数值未受影响；论文方法部分照此披露。

## 2 走查表（M_Y 真实运行的真实顺序）

| 步 | 进程与代码 | 输入 | 给下一步留下的状态 | 可能在这里失败 | 失败的代价 | 由什么演练过 |
|---|---|---|---|---|---|---|
| S1 看守程序等放行 | 在跑的看守程序主循环，轮到 my [C18]；先过门（前序 mx_r3 成功且进程退尽），再等 `release/my` | v3 终态文件；放行文件 | 无写入，状态文件记 `waiting_release` | 无 | 无 | M_X 走过同一段 [C07] |
| S2 写放行行 | 待交付的写入脚本，仿 M_X 那份 [C07] | 摘要表里三份 M_Y 脚本的摘要 | 放行文件；被接受后看守程序立刻往下走，不再有人工停点 | 内容不是预期那一行即判停 [C19]，看守程序退出 | 整包作废，重新安装看守程序 | M_X 放行实跑一次；my 的行未实写 |
| S3 等卡 | 看守程序 `wait_card` | 卡 1 空闲不少于 16384 MiB、无 MPS、卡上无本账户进程 | 无 | 他人占卡时无限等待，每 300 秒重查 | 时间 | 替身 13 案 |
| S4 起 smoke b2 | 看守程序调启动脚本，脚本先做六项检查再部署、起作业 | 目标目录不存在 [C20]、磁盘余量 [C21]、训练 H5 大小与时间、链接、列表摘要、M_Y 的冻结清单 [C23] | smoke 目录、作业与入口进程 | 任一项 STOP 即抛异常 [C24]，看守程序判停退出 | 整包作废；smoke 与正式身份都未动用 | M_X 的脚本实跑通过；M_Y 的输入目录在 241 上未实查，见第 5 节 |
| S5 轮询 | 每 30 秒数完整行；到 64 行、出现终态或超 4 小时即出循环 [C25][C26] | smoke 步日志 | 无 | 零行卡停转 b3；其余提前结束或超时判停 | b2 身份作废 | 替身记录含超时一支 [C27] |
| S6 停 smoke | `stop_smoke`：先入口后作业，各发终止信号并等至多 120 秒，不强杀 [C28]；再读峰值 | smoke 进程、作业输出 | 卡上应无本账户进程 | 有残留、无峰值或峰值超 16384 MiB 即判停 [C29] | b2 身份作废，卡上可能留进程 | 超峰值一支有替身记录 [C30]；**真实训练入口的停止未演练**，负责人 11-27 10:29 同意以 b2 本身为首次现场实例 |
| S7 起正式 M_Y | 再等卡，调正式启动脚本，120 秒后查终态，记 `launched`，写 `watch_end` 后看守程序退出 [C31] | 同 S4 的六项检查 | 正式作业独立运行，此后无看守程序 | STOP 或 120 秒内已有终态即判停 | 正式身份作废，以新身份重来 | M_X v3 实跑同一路径 |
| S8 正式作业到首批 | 与 v3 相同的正式入口 | M_Y 的配置与清单 | 初始参数记录、首个前向记录、步与暴露日志 | 记录钩子未触发则首批失败 | 同上 | v3 的正式运行实跑 [C08] |
| S9 训练至终态 | 作业自己写终态 | 无 | 100 个检查点、终态文件 | 中途失败 | 同上 | v3 实跑 |

读峰值用的是作业输出里本进程自己的显存读数（我读了内嵌的作业脚本），不是整张卡的占用，所以他人占卡不会让 S6 误判超峰值。

## 3 等待与共享资源

- 无上限的等待有两处：S1 等放行、S3 与 S7 等卡。都在动用任何身份之前。
- 有上限的等待：启动脚本调用 1800 秒；smoke 4 小时；停止各 120 秒。
- 共享资源：卡 1（他人进程，3029 号读数时卡上空闲 26921 MiB）；`/home/thsxw` 磁盘（启动脚本要求可用量减 4 GiB 后不低于 150 GB）。磁盘是放行前必须看的一项：v2 与 v3 各 100 个检查点都在这块盘上，余量我不知道。

## 4 放行后适用的操作规则（负责人已同意的两条，加一条）

1. smoke 判停后不自动重试，执行会话先报告。
2. 残留进程经负责人同意后才清理。
3. 放行行写入后到 `arm_launched` 之间，执行会话每次读数都报告看守程序阶段；`watch_end` 不等于 M_Y 训完，训完以作业终态文件为准。

## 5 请执行会话做的事（负责人同意后）

A. 一次只读预查，用启动脚本自己的六项条件去看 M_Y 的三份脚本现在能否通过，外加下列事实：
   - 三个目标目录（`my_r3/code`、`my_r3/runtime`，以及 b2、b3 的 smoke 目录）现在都不存在；
   - `/home/thsxw` 的可用字节数；
   - `my_r3/inputs/frozen/frozen_h_manifest.jsonl` 的摘要；
   - 看守程序状态文件里 my 的阶段与 `release_expected`，以及 `release/my` 现在不存在；
   - v3 的三份初始记录文件（参数文件、位置记录、首个前向记录）仍在，给出各自摘要；
   - 卡 1 当前空闲量与他人进程数。
B. 准备（不运行）写 M_Y 放行行的脚本，以 M_X 那份 [C07] 为底做最小改动：放行行由服务器上的摘要表生成，不手抄；写入前的断言换成 M_Y 的前置状态。交付脚本、它与 [C07] 的逐行差异、摘要。
C. 明确写一句：到目前为止没有对 v2 或 v3 做过任何 dev 打分或读取任何受保护的标签；若做过，停下报告。

不要做的事：不写 `release/my`，不动看守程序，不删文件。预查若有任一项不过，停下报告，不自行修复输入。

```claims
C01 | sha | T5\cl645_cl417_mx_v3_terminal\originals_3030\SHA256_MANIFEST.json | 9b57e42d2d293c2ec4b833cdc86014a73b723e3fcfb21ee1a4e4ce29a69f1a02
C02 | sha | T5\cl613_cl417_cl612_gate\codex_repair_20261124\watch_241_v5r3.py | 9b5b5a5a4c3751f9eefc0d03d6dfea362080398f7418a249c090bc683064c3e5
C03 | sha | T5\cl613_cl417_cl612_gate\codex_repair_20261124\package_final\SCRIPT_SHA256.json | 40faf538eae0d588a9cf0d0cdb32253ee1dc2ef72258a7f566d8e801e598de3c
C04 | sha | T5\cl613_cl417_cl612_gate\codex_repair_20261124\package_final\scripts\00000000_04_00.0\cl417-my-smokeb2-s20261007-v3\start_241.sh | c07287dd57cc7952c50716740756b99166fca4629402ad5f2b411b7a93cfa8cd
C05 | sha | T5\cl613_cl417_cl612_gate\codex_repair_20261124\package_final\scripts\00000000_04_00.0\cl417-my-smokeb3-s20261007-v3\start_241.sh | 69ad253ba634db15e9ce7004e9dac25c18fd12ccc9fce48fcadcd0ed880a18f1
C06 | sha | T5\cl613_cl417_cl612_gate\codex_repair_20261124\package_final\scripts\00000000_04_00.0\cl417-my-s20261007-v3\start_241.sh | 630a7c316aae025928dcc55212fe55ff54b7a229a90a2f1033d9eddb3104ff9f
C07 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\2929_10.4.42.241\request.txt | 0180634b04536310036a6564d478d13b95488585ef97fcf7f4980b597794b522
C08 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\2937_10.4.42.241\stdout.txt | 54d4887ddb04669faf7f633afb58bd2ecb40f09776a44ed2283fe2cd290a9aca
C09 | sha | T5\cl645_cl417_mx_v3_terminal\originals_3030\terminal.json | 93ff114e4ec731db44c1f4c8ae07762eb1945202e931aa1c222d23096f85ffd0
C10 | sha | T5\cl645_cl417_mx_v3_terminal\originals_3030\stdout.txt | a3fcc5472ff81848a5ce2646d0b9180eb563f7357b69912c0055fb2f09a98ded
C11 | sha | T5\cl613_cl417_cl612_gate\WALK_CL417_v3_MY_20261124.md | 411471eaf101cc5f474808bb532034a4d4cb59decdddc6859fd0617c7a017ae3
C12 | sha | T5\cl645_cl417_mx_v3_terminal\originals_3030\judge_stdout.txt | 13ca7678a3fcff8e5e0081cbd8a63aa711a6fef35fcf32ae7c82889ba723c6cc
C13 | output | T5\cl645_cl417_mx_v3_terminal\originals_3030\judge_stdout.txt | regex ^JUDGE ALL_HOLD | exactly 1
C14 | sha | T5\cl645_cl417_mx_v3_terminal\originals_3030\records_names.json | c34544737b83ac7e3a5723b040122dd622391f1795a1363d01f4206c32e5c615
C15 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\2929_10.4.42.241\request.txt | 23 | contains "9b5b5a5a4c3751f9eefc0d03d6dfea362080398f7418a249c090bc683064c3e5"
C16 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\2937_10.4.42.241\stdout.txt | 2 | contains "initial_state_first_forward"
C17 | output | T5\cl645_cl417_mx_v3_terminal\originals_3030\terminal.json | regex "disturbed": true | exactly 1
C18 | line | T5\cl613_cl417_cl612_gate\codex_repair_20261124\watch_241_v5r3.py | 493 | contains "if gate(arm) is None or not wait_release(arm):"
C19 | line | T5\cl613_cl417_cl612_gate\codex_repair_20261124\watch_241_v5r3.py | 350 | contains "content is not the expected line"
C20 | line | T5\cl613_cl417_cl612_gate\codex_repair_20261124\package_final\scripts\00000000_04_00.0\cl417-my-smokeb2-s20261007-v3\start_241.sh | 16 | contains "STOP: target directory already exists"
C21 | line | T5\cl613_cl417_cl612_gate\codex_repair_20261124\package_final\scripts\00000000_04_00.0\cl417-my-smokeb2-s20261007-v3\start_241.sh | 29 | contains "STOP: space"
C22 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C23 | line | T5\cl613_cl417_cl612_gate\codex_repair_20261124\package_final\scripts\00000000_04_00.0\cl417-my-smokeb2-s20261007-v3\start_241.sh | 131 | contains "STOP: arm manifest differs"
C24 | line | T5\cl613_cl417_cl612_gate\codex_repair_20261124\watch_241_v5r3.py | 419 | contains "smoke start script stopped"
C25 | line | T5\cl613_cl417_cl612_gate\codex_repair_20261124\watch_241_v5r3.py | 50 | contains "SMOKE_STEPS, SMOKE_TIMEOUT_S = 64, 4 * 3600"
C26 | line | T5\cl613_cl417_cl612_gate\codex_repair_20261124\watch_241_v5r3.py | 426 | contains "if rows >= SMOKE_STEPS or term or time.time() - t0 > SMOKE_TIMEOUT_S:"
C27 | sha | T5\cl613_cl417_cl612_gate\codex_repair_20261124\final_timeout.txt | 1030510ee8c487d259c683915406c92f67d660a18c1c803f04440a73da9ad308
C28 | line | T5\cl613_cl417_cl612_gate\codex_repair_20261124\watch_241_v5r3.py | 281 | contains "signal.pidfd_send_signal(fd, signal.SIGTERM)"
C29 | line | T5\cl613_cl417_cl612_gate\codex_repair_20261124\watch_241_v5r3.py | 434 | contains "if not clean or peak is None or peak > MIN_FREE:"
C30 | sha | T5\cl613_cl417_cl612_gate\codex_repair_20261124\final_peak.txt | cdba702a74632717ccd2c55c46b90020bd0cb634f52deee5a23ca2fe151d58de
C31 | line | T5\cl613_cl417_cl612_gate\codex_repair_20261124\watch_241_v5r3.py | 502 | contains "log(event='watch_end'"
```
