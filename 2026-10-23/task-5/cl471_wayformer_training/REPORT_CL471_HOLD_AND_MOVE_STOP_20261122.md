# REPORT_CL471_HOLD_AND_MOVE_STOP_20261122：CL528 拦截已生效；迁移包的演练在自检处按第 1 条停下

动笔前查钟 23:47:03（2026-11-22，UTC+08:00）。依据：

- `cl528_cl471_hold_and_move\RULING_CL471_HOLD_AND_MOVE.md`（`5404e565fcb48359a99ce8c2409f267d573add29f5c280fd09646b949659a5f8`，核对一致）
- `cl530_rule13_application\NOTE_RULE13_APPLICATION.md`（`7085ab3bfeaf5b80931a85095e733c0d12e080c6772672611c88910a9cf2f83d`，核对一致）

研究问题：Wayformer 三颗种子是 S3、S4 与架构对照的前提；拦截保证盘满时不会冻坏，迁移包决定它们最终能不能起得来。

## 结论

1. **拦住了。** 23:29:32 只发一次，`HOLD_PLACED`、远端 rc 0。23:30:02 与 23:46:50 两次只读查看，各 14 项 0 不同（`records\s11_hold_judge_1.txt`、`records\s11_hold_judge_2.txt`）。
2. **迁移包没有完成，不能按已演练审批。** 演练替身世界的自检 9 项中 1 项不符：`pgrep sees the daemon`。我保存第一次输出后停下：没有改、没有重跑、没有换方法。**原因未知。** 切换脚本也用同一条 `pgrep` 数守护，所以不能推定只是替身的问题。
3. **此后没有运行包里的任何脚本，也没有往 142 发送或写入包里的任何东西。** 守护与打包守护未动。
4. **此刻 14/20 批，`/home` 可用 0。** 拦截在，所以到齐也不会冻结；解除仍须另行裁定。

## 请裁定：查清这一项

- **决定：** 准许 (a) 把 `checks\s11_pgrep_diag_v1.py`（`4f93e3f7d9b660774156d4e83b7ee20fce925334abc8a53c91ec8639a57bf704`）经 `checks\s11_ns_run_v1.sh` 在新目录 `records\s11_pgrep_diag_1` 运行一次。它只打印版本、五种写法的 rc 与原始输出、命名空间内的进程表，不判通过。(b) 若输出证明原因只在替身：另存替身 v2、先写原因，同样 9 项只跑一次，9/9 才继续全部演练。(c) 若原因涉及包里的命令，或仍不明：停下报告。
- **理由：** 自检脚本只印了是否相等，没有印实际值（这是我写脚本的疏漏），所以从现有输出查不出原因。诊断只在本机隔离的命名空间里，碰不到 142。
- **风险与改变决定的证据：** 诊断会再建一次替身世界，并在该命名空间内结束自己的替身进程。若审查方从现有文件已能定因，就不必运行它。
- **备选：** 改到 142 上演练。不选：在跑的守护与替身同名，CL522 与 CL528 都要求替身不得按名字选到它；本机隔离更安全。

## 1 第 1 节（R1）的执行

原因先写：`checks\s11_rehearse_hold_v2.reason.txt`。v1 到 v2 的 diff 只有第 45 行一个 locale（`records\s11_rehearse_v1_v2.diff`）；运行前的 SHA 在 `records\s11_hold_before_run.sha256`。v2 只运行一次（`records\s11_hold_rehearsal_2.txt`；v1 的输出原样留在 `records\s09_hold_rehearsal_1.txt`）：

```
OK now_14 rc=0/0 word=HOLD_PLACED/HOLD_PLACED hold=new/new
OK last_safe_19 rc=0/0 word=HOLD_PLACED/HOLD_PLACED hold=new/new
OK late_20 rc=3/3 word=HOLD_REFUSED/HOLD_REFUSED hold=absent/absent
OK sums_exist rc=3/3 word=HOLD_REFUSED/HOLD_REFUSED hold=absent/absent
OK part_exists rc=3/3 word=HOLD_REFUSED/HOLD_REFUSED hold=absent/absent
OK sent_twice rc=3/3 word=HOLD_REFUSED/HOLD_REFUSED hold=old/old
OK no_markers rc=3/3 word=HOLD_REFUSED/HOLD_REFUSED hold=absent/absent
OK guard_words none
HOLD_SCRIPT_REHEARSAL cases=8 differences=0 PASS
```

发送的原样输出（`records\s11_hold_send.txt`）：

```
HOLD_PLACED ok=14 /tmp3/thsxw_wf/repack/markers/HOLD_CL522.running

[ssh_log] #98 host=10.2.15.142 rc=0
```

发送后的判定脚本比了 14 项：请求 SHA 等于裁定里的值、远端 rc、输出的词，以及查看中的拦截文件、sums 与 `.part`、`train`、4 个 f20、唯一的 `*.running`、两个守护、状态与 0001 验收文件的 SHA、查看本身完整。没有比的：打包守护实际遇到它时的行为（只有读码与替身演练 `records\s09_hold_drill_1.txt`）。

## 2 不一致项（第一次也是唯一一次输出，`records\s11_world_smoke_1.txt`）

```
OK   one v3.1 stand-in daemon
OK   one repack stand-in daemon
OK   /home is full
OK   /tmp3 is large
OK   v3.1 sees ENOSPC as on 142
OK   state bytes as on 142
OK   user name resolves
DIFF pgrep sees the daemon
OK   task directory is read-only
WORLD_SMOKE items=9 differences=1
WORLD_DRIVER_EXIT rc=1
```

- **不一致的一项：** 在替身里 `pgrep -u thsxw -fc '[f]ormal_daemon[^ ]*[.]py'` 的输出不等于 `1`；按 `/proc` 命令行数是恰 1 个。
- **已知的对照：** 同一条命令今天在 142 上给出过 `formal_daemons_any 1`（`records\s08_look_1.txt`）。这不能替代演练。
- 这项自检只判替身本身，没有运行包里的脚本。9 项之外都没有比。运行前后脚本 SHA 未变（`records\s11_world_scripts.sha256`）。

## 3 第 2–4 节各项此刻的状态

| 要交的东西 | 状态 |
|---|---|
| v3.2、新 `make_config` 与 diff | 草稿已生成：守护改 5 行、加 1 行；`make_config` 改第 12 行（`records\s11_daemon_v3_1_v3_2.diff`、`records\s11_make_config_v1_v2.diff`） |
| 停、迁、起与三组条件 | 草稿已生成，**未演练** |
| 观察脚本 v5、监视 v2、比较脚本 v3、停训方法 v3 | 草稿已写，**未演练、未启动** |
| 遗留进程停止（R4）、解除拦截 | 草稿已写，**未演练、未发送** |
| 前提 1（没有写成定值的路径或摘要） | **未做** |
| 前提 2（训练中其他写 `/home` 的位置） | 只取了原始事实（`records\s11_fetch_142_1.txt` 开头），**未下结论** |
| 前提 3（`/tmp3` 777） | 只取了原始事实，**未交论证**；下面先报一个风险 |
| 逐步流程表、每个脚本的正反例 | **未做** |

草稿里有五处是我的选择，审包时需要裁定：

1. **顺序是迁 → 停 → 起。** 迁移失败时 v3.1 还在原状态上跑；停止脚本要求新根已核好。
2. **`/home` 已满，两份新代码只能放 `/tmp3`。** 按权限位推断，别的账号可把 `thsxw_wf` 整个改名换掉，届时守护会以我们的账号执行换进来的 `make_config_v2.py`。这超出报告里说过的"数据被挪走"。"只改路径"之内防不住。
3. 三组条件都加了"拦截文件在且 SHA 相同"。
4. 解除脚本只适用于"迁移完成"一条路；用改名，不删除。
5. 观察脚本 v5 不再因为 241 不可达而跳过 142；VPN 重连仍只由中转脚本做。

## 4 第 13 条

- 从读到它的时刻（约 23:28）起适用；按说明不回查此前的命令。
- 此后我发起的服务器读取都是按名字逐个打开：替身所需的 62 个文件（本任务目录 22 个；`cl464` 下由 `make_config.py` 绑定 SHA 的代码 40 个，`checks\s11_fetch_142_v1.sh` 内逐个列出）与若干点名路径的 `stat`。46 个有登记 SHA 的全部相同，16 个没有登记值、只记了 SHA（`records\s11_unpack_1.txt`）。没有内容检索，也没有在范围外遍历。
- 已绑定的程序按设计读取：中转脚本经 `s_receipts.sh` 读 243 上 CL447 各批的回执、并读待中转批次的数据目录；`make_config.py` 与入口对上述代码逐个算 SHA。
- 替身库里仅有的目录遍历限定在命名空间内的两个替身任务目录和该命名空间的 `/proc`。
- 本次没有用代理或工作流。用户在 23:30 之后再次许可，记在 `records\s11_orchestration_permission.txt`。

## 5 现况与意外

| 项 | 读数 | 来源 |
|---|---|---|
| 守护、打包守护 | 1176095、978136 | `records\s11_hold_look_2.txt`，23:46:50 |
| `/home`、`/tmp3` 可用 | 0、3,964 GB | 同上 |
| 转到、打包完 | 14、14 | 同上 |
| 观察脚本、盲区监视 | 在跑（11576、36276） | `records\s11_local_processes_3.txt` |
| 中转循环 | **推断**在跑（日志 9.8 分钟前写过，每轮间隔 10 分钟），进程未能指认 | 同上 |

- 23:41–23:42 三次写替身脚本被中断。随后按路径核过都不存在；读了第 13 条说明并把遍历范围收窄之后新建。
- 为演练启动了本机原本停着的 WSL Ubuntu-22.04；没有装任何东西。
- 发送前与裁定值的比对是发送命令内的 shell 判断；写进本报告的依据是事后脚本的判定（第 1 节）。

## 6 破坏性命令扫描（第 12 条）

范围：23:18:26–23:47:03，主会话与全部代理记录共 18 份（`records\s11_scan_all.txt` 与各 `.detail.tsv`）。主会话 65 次调用、63 处命中：

- **删除、移动、停进程、改已交付文件：0。**
- 文件工具写入 32 次：3 次被中断、没有落盘；1 个会话记忆；其余 28 个是新文件（含上次交付的报告与其核对脚本，均在那次 SHA 清单之前）。重定向 31 处，都带 noclobber。
- 扫描看不到脚本内部：拦截脚本在 142 新建了那一个文件；替身在隔离命名空间里建挂载、写文件、结束自己的替身进程；守护与各监视按设计写自己的文件。
- 上次清单重算未变（`records\s11_delivered_unchanged.txt`）。扫描之后只新增本报告、核对脚本、SHA 清单，并追加会话记忆。

## 7 草稿与候选的 SHA（未批、未演练，均未在 142 上运行）

| 路径 | SHA-256 |
|---|---|
| `checks\s11_pgrep_diag_v1.py` | `4f93e3f7d9b660774156d4e83b7ee20fce925334abc8a53c91ec8639a57bf704` |
| `remote\formal_daemon_v3_2.py` | `07ed3b73cab807b3278c335d6d7e6cc467b44ac19bd271086a19b91dd1dd1053` |
| `remote\make_config_v2.py` | `94cedeed9367797690e9d2229a6557b01ef206c84c6d36580781066b73ed977c` |
| `remote\migrate_v3_2.sh` | `ff45e7450d48e2337000a74d00cc54dc996e049cfe94426e357e71cf85ff674e` |
| `remote\stop_v3_1.sh` | `87e9789bfe300ccd643f4d15e6614ffecd6a6ceca39a7bca4f7fe8acf5b9cd92` |
| `remote\start_v3_2.sh` | `19b0d9dfe7f765fd0609c7dfb73c0865bf9c56744482eac9b338a12b79452c7e` |
| `remote\switch_check_v3_2.sh` | `296402394b774fda68fffc4db2594047c0d42667cd0cc06f86fd15fc6e424aad` |
| `remote\release_hold_v1.sh` | `07fe4bdc588f278f6b109a0b2c4dbaef832cb731598b36a40adc7c2775e13cda` |
| `remote\stop_pilot2_monitor_v1.sh` | `08af34339b4ec618df8d741483e9c25dd30c874c00d612d6eca9f516efdefb7f` |
| `checks\s11_acceptance_compare_142_v3.sh` | `0d4fc75f3181014624c073cdaf599b3e1bfc9ab59c7a0a83c7880b4f1c603422` |
| `remote\watch_v5.py` | `b578a8ba63cd6521aa52c62978bd4ee8a857b3ed4f81791f69b9f80ca69e9dcb` |
| `remote\watch_probe_v5.py` | `cf7323a2d794f4d4aa81aa7010845dcd35ddea2693bc88f92015e19360bc88ef` |
| `checks\s11_watch_alarm_v2.py` | `9061c4c6f3c113343c9cc26ababee204dfe649385a4fc749c8513aa0efc13336` |
| `checks\s11_local_processes_v2.py` | `0a72236daf62054a6cee6f31d03c26c7727ae361b646dab3f4adbdebc099d5da` |
| `STOP_TRAINING_METHOD_v3.md` | `b11ee55b8534b3032c3676ba98108213b57e9e2f00e923688ed9e324ab0f9ec3` |

交付后停下，只维持已获批的观察、监视与中转。
