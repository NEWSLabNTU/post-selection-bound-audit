# REPORT_CL471_HOME_RULING_20261122：CL522 的交付。`/home` 已写满；第 3 节按第 3 项停下；请先裁定暂不冻结

动笔前查钟 23:18:39（2026-11-22，UTC+08:00）。依据 `cl522_cl471_home_alarm\RULING_CL471_HOME_ALARM.md`（`f8e668c00f004e5325f49eaa46256b17c9d651a69fa564737b3bd4e4f71b0b71`，核对一致）。

研究问题：Wayformer 三颗种子是 S3、S4 与架构对照的前提；冻结那一刻写不进，就一颗也起不来，或者带着坏掉的冻结文件锁住。

## 结论

1. **`/home` 在 23:06:18 与 23:09:20 之间写满，23:18:38 仍为 0。** 守护 23:11:39 起存状态失败（`ENOSPC`），旧状态文件原样（`d1e5a613…`），0001 验收文件原样。未冻结、未开训。**此刻 14/20 批。**
2. **C 已做完并在真实事件上生效：** 五例演练通过，22:47:59 启动；23:16:26 因 `loop_error,home_zero` 叫醒本会话，23:16:40 重新挂上。
3. **第 3 节第 3 项触发，已停下：** 验收文件、冻结清单、根记录这三处的路径进入 `binding_config_sha256`；另三处进入冻结记录、申请或配置的 SHA。**v3.2 与停、迁、起三个脚本都没有写，所以没有它们的路径与 SHA。**
4. **第 4 节：有不停守护、也不停中转的办法：** 在 `/tmp3` 建一个 `*.running` 普通文件。机制在本机替身上演练 6 例通过。**候选脚本自己的演练是 7/8、判 FAIL**（检查项本身出错），已按第 1 条停下，没有在 142 上运行。
5. **不能等 19/20 再拦。** 我上一份报告称它是"冻结前最后一次处理的机会"，这句是错的（第 4.3 节）。
6. **请用户转告在写的人：不要把构建挪到 `/tmp3`。** 我上一份报告建议"挪出 `/home`"时没有排除它，而训练产物、检查点和计划中的新状态都在那里。

## 请裁定（按紧急程度）

### R1 先拦住冻结

- **决定：** 准许两步：(a) 另存演练脚本 v2，只改第 8 项的检查方式（locale 改为 `C.UTF-8`），先写明原因，同样比较这 8 项，两次输出都留；(b) 若 8/8，把 `remote\hold_sums_v1.sh`（`b0814a5c4e226b5f5a1fb39d8e7152be1fb4610c6d6b26908426f13df6b3322d`）经 `ssh142.py` 只发一次。解除另行裁定。
- **理由：** 盘已为 0，此时冻结会先截断 0001 验收文件再锁住，恢复要另行授权。按抽样推断，第 20 批最早 01:10 打包完（`records\s09_figures_1.txt`；只是推断，不是保证）。
- **风险与改变决定的证据：** 忘记解除则永远不冻结；解除前必须核 20 批各一次、打包守护在跑。它占一个打包名额（未设 `MAXJ`，默认 6）。若 142 上已有 sums 或 `.ok` 已达 20，脚本拒绝，改为报告。
- **备选：** 本机中转暂不送第 20 批。不选：见第 4.2 节。我 22:54 在聊天里推荐过它，以本报告为准。

### R2 哪些路径可以改

- **决定：** 准许在冻结之前把第 2 节表中全部位置整体改到一个新的 `/tmp3` 根，并明确接受三类改变：`binding_config_sha256`、冻结记录、申请与配置的 SHA。入口、检查脚本、`make_frozen.py` 一个字节不改。
- **理由：** 现在没有任何正式冻结、配置、谱系或检查点，所以没有既有摘要会作废（`records\s09_facts_142_2.txt`）。只搬不进摘要的四处（状态、前提输出、冻结记录、配置文件）解决不了问题：约 146 MB 的冻结文件仍写 `/home`。
- **与裁定原文的冲突：** 第 3 节第 2 项要求"不改配置内容"，而这几处的路径本身就是配置字段。两者不能同时满足，须审查方明示。
- **风险与改变决定的证据：** `/tmp3` 为 777 且无 sticky 位，任何账号按权限位都能把 `thsxw_wf` 改名（推断）；改后状态、报警、数据、产物同盘；仍要从 `/home` 读代码与环境；低于 150 GB 下限时入口会停。若审查方要求摘要与原计划相同，则不能搬。
- **备选：** 用目录软链保持路径字符串。不选：须在已满的 `/home` 上把现有目录改名并建链，未演练，且文件软链对状态无效（`os.replace` 会替换链接）。

### R3 盲区监视的缺口

- **决定：** 现脚本继续用、不改；把四个缺口并入 v5：只采样日志最后一行；观察轮次停更时不报；重新挂上时只看最新一轮；拦截文件与打包守护不在监视内。
- **理由：** C 批准的是这四种情况，五例与一次真实事件都对。
- **风险与改变决定的证据：** 短于约 4 分钟的 `loop error` 会漏掉（读码与现有相位的推断）。我原先写的"最多晚一轮"不成立。若再漏一次，请先派发 v5。
- **备选：** 现在改脚本。不选：超出批准的范围。

### R4 我留下的进程

- **决定：** 准许用一个先审 SHA 的脚本新建 `/tmp3/thsxw_wf/pilot2/stop_mon_dual`，让它按原设计退出，不发信号。
- **理由：** CL465 的 `run_dual.sh`（pid 2562641、2562650）因 `wait` 写错，11-21 17:59 起一直在跑监视循环。两次试跑 18:02 都已 rc 0 结束；它不占卡，只每 30 秒往 `/tmp3` 追加负载日志（`records\s09_leftover_142_1.txt`）。**我当时没有发现，此前报告也没有列出。**
- **风险与改变决定的证据：** 脚本随后会 touch 自己的停止文件并追加一行日志。若 pid 或脚本 SHA 已变，不执行。
- **备选：** 留着。不选：是我们自己的无用进程。

## 1 C：演练与启动

预期先写在 `checks\s09_log_alarm_cases_v1.json`，SHA 在运行前存入 `records\s09_alarm_scripts.sha256`。`records\s09_alarm_drill_1.txt`：

```
BASE 2026-11-22T22:46:12+08:00 [launch] first1000=0 alerts=0 daemon=1 ok=14 sums=no home_avail=16023760896 tmp3_avail=3964263800832 last=2026-11-22T22:41:38+0800 conditions A(lzf sums)=False B(gate1)=True | lines home=82000000000 tmp3=716849018880 acked=,home,
OK   loop_error armed_first=True rc=10/10 events=['loop_error']/['loop_error']
OK   home_zero armed_first=True rc=10/10 events=['home_zero']/['home_zero']
OK   recovered_at_the_line armed_first=True rc=10/10 events=['recovered']/['recovered']
OK   ok19_while_low armed_first=True rc=10/10 events=['ok19_while_low']/['ok19_while_low']
OK   none_of_the_four armed_first=True rc=0/0 events=[]/[]
DRILL cases=5 differences=0 PASS
```

- 范围：每例比退出码、事件集合、pid 文件、是否先挂上再追加。未演练：跳轮、停更、重新挂上。
- D 尚未触发；`recovered` 叫醒时按裁定改回不带确认的 `launch`。

## 2 第 3 节第 2、3 项：`/home` 的写与读

由 `checks\s09_home_sites_v1.py` 生成（`records\s09_home_sites_1.txt`）：核了 54 处 `文件:行号`，11 个写入点与真实代码替身运行所记录的 11 个相同。

| `/home/thsxw/wf_train/` 下的位置 | 写 | 读 | 改路径会改变哪些摘要 |
|---|---|---|---|
| `daemon_state.json`（先写 `.part`） | D:68,70 | D:63；LOOK:25；FS:11 | 无 |
| `frozen/`（建目录） | MF:26 | — | （随下面各文件） |
| `frozen/acceptance_<批>.json`（20 个；0001 是覆盖） | MF:43 | MF:46；CK:183,186；ES:112；CMP:14；LOOK:17；FS:12 | 根记录、冻结记录、配置、**binding_config_sha256** |
| `frozen/frozen_h_manifest_f20.jsonl`（约 146 MB） | MF:50 | MF:58；MC:94；CK:112,204；TE:579,581 | 冻结记录、配置、**binding_config_sha256** |
| `frozen/frozen_roots_f20.json` | MF:53 | MF:58；MC:95；CK:117；TE:587,589 | 冻结记录、配置、**binding_config_sha256** |
| `frozen/train_roots_f20.json` | MF:56 | D:121；MC:91；CK:116 | 冻结记录 |
| `frozen/FREEZE_RECORD_f20.json` | D:123 | D:125；CK:101,103；CMP:12 | 无 |
| `configs/application_<run>.json` | D:146 | MC:106；D:172；CK:283；LE:237 | 配置 |
| `configs/<run>.json` | MC:110 | MC:112；D:171；CK:258；EL:110；TE:962；R06:135 | 无 |
| `logs/<run>.preconditions.txt` | D:183 | — | 无 |
| `control/<run>.stop_request.json`（守护只取名，由人写） | — | D:132；CK:245,303；ST:58,66 | 申请、配置 |

简写：D=`remote\formal_daemon_v3_1.py`；MF=`remote\make_frozen.py`；MC=`remote\make_config.py`；CK=`remote\launch_preconditions_v1.py`；EL=`entry\entry_launcher.py`；TE=`entry\train_entry.py`；ES=`entry\entry_samples.py`；LE=`entry\entry_ledger.py`；ST=`entry\entry_stop.py`；CMP=`checks\s06_acceptance_compare_142_v2.sh`；LOOK=`checks\s07_after_start_142_v1.sh`；FS=`checks\s06_final_state_142_v1.sh`；R06=`REPORT_CL471_SUPPLEMENT_06.md`

"进入运行身份摘要"的依据：`entry\entry_checkpoint.py:34-38, 336-343`（只排除所列字段）；它写进谱系与检查点（`entry\train_entry.py:828`，`entry\entry_checkpoint.py:72`）。在替身上一次只改一条路径（`records\s09_path_trace_1.txt`）：

```
VARIANT state                  moved_path_used=True changed=none
VARIANT precondition_output    moved_path_used=True changed=none
VARIANT freeze_record          moved_path_used=True changed=none
VARIANT acceptance_files       moved_path_used=True changed=roots_record,freeze_record,config_file,binding_config_sha256
VARIANT frozen_manifest        moved_path_used=True changed=freeze_record,config_file,binding_config_sha256
VARIANT frozen_roots_record    moved_path_used=True changed=freeze_record,config_file,binding_config_sha256
VARIANT train_roots_file       moved_path_used=True changed=freeze_record
VARIANT application_file       moved_path_used=True changed=config_file
VARIANT config_file            moved_path_used=True changed=none
VARIANT control_path           moved_path_used=False changed=application,config_file
VARIANT exceptions_file_read   moved_path_used=True changed=none
```

- 比了 9 项。11 个变体里，清单内容、验收文件内容与运行身份字符串都未变。`config_file` 的路径不进摘要，但会作为 argv 进运行记录。
- **这不证明能这样搬：** 替身没有运行前提脚本，它会拒绝其中四个单独改动（`remote\launch_preconditions_v1.py:104-114, 245`）。替身里的摘要值也不能当 142 上的预期值。
- 静态扫描（`records\s09_static_inventory_1.txt`）比了 17 个文件与 142 在线版本的 SHA，0 不同。第三方库的缓存写入、`/tmp`（在根分区）不在表内；此前门控运行后没有看到 `/home` 缓存变化，这不是证明。

**R2 获批后的最小改动（读码，未运行）：**

- 守护 v3.2 改 5 行、加 1 行：`:24` 根指向新目录，加一行代码目录常量，`:115, 149, 175, 211` 的工具与入口仍取原处。`make_config` 新版只改 `:12`。
- 5 个只读输入按 SHA 复制到新根（状态、`GATES_PASSED.json`、门控配置、AutoBot 参照、环境例外表）；预建 `configs`、`logs`、`control`、`frozen`。
- **`/home` 已满，两份新代码也只能放 `/tmp3`**，须在起动脚本里逐个核 SHA。
- 观察脚本、盲区监视、比较脚本、停训方法都认旧路径或旧文件名，须一并出新版。
- 替身演练不能按进程名在 142 上选进程，否则会选中在跑的 v3.1。

## 3 第 3 节第 5 项：报告 06 第 7 节第 9 行

原文：

> | 9 | 冻结在写 f20 之前中断，随后重启守护 | 再次重写验收文件，超出 8.2 的授权 | 读码 | 是 |

**只要 v3.1 可能已经进入冻结，它就适用。以下都成立时，对这一次切换不适用**（充分条件；读码）：

1. 发 TERM 之前：守护恰 1 个且身份核对；在睡眠中、无子进程；sums 与 `.part` 都不存在。守护对 TERM 既不忽略也不捕获，会立即终止（`records\s09_full_disk_1.txt` 的信号位）。
2. 确认退出之后：守护、`make_frozen`、`make_config`、前提脚本、入口的进程都为 0；`/tmp3/thsxw_wf/train` 不存在（`:104` 先于 `make_frozen` 建它）；4 个 f20 文件与正式配置都不存在；状态仍是 `d1e5a613…`；日志里没有 `A(lzf sums)=True`。
3. 起 v3.2 之前：再核进程与 `train`；新根只有已核 SHA 的副本，不含 0001 验收文件。

有一项不成立就不切换。切换之后，这一行对 v3.2 在新目录里仍然成立。先做 R1 时，第 1 步不再与数据到齐赛跑。

停止脚本另有两点：`ssh142.py:10` 拒绝含 `kill` 的脚本，只有 `--allow-term-own` 放行一种写法，须点名批准；该封装对 `rm` 的限制只是前缀匹配，可被 `..` 穿过（`:11-12, 37-39`），不能当作防删保证。

## 4 第 4 节的回答

### 4.1 链条

`.verified` 才会打包（`remote\repack_daemon.sh:19`）→ `.ok` ≥20、sums 不存在、**且没有任何 `*.running`** 才写 sums（`:27-29`）→ 守护看到 sums 才冻结（`remote\formal_daemon_v3_1.py:318-323`）。冻结在查卡之前（`:326-330`），盘满也不推迟它。

### 4.2 办法

| 办法 | 判断 |
|---|---|
| **建一个非批次名的 `*.running` 普通文件** | **可行，推荐。** 与批次顺序、重复尝试、本机、VPN 无关。空目录不起作用 |
| 中转暂不送第 20 批 | 较差：`pipeline_local.sh` 没有开关，须停掉并换新脚本（它管着 VPN 重连）；触发只数个数，同批第二次尝试也会凑成 20（`s_receipts.sh:7,14`；是否会发生未核） |
| 在本机记录里补行；造 `.FAILED`；改门控文件 | 不用：伪造记录、会让打包守护退出，或改已交付内容 |
| 占住卡；改状态文件 | 无效：查卡在冻结之后；状态只在启动时读（`:313, 382`） |
| 预建 f20 或 sums | 有害：锁死或立即触发冻结 |
| sums 已出现之后 | 没有干净的办法 |

机制演练用打包守护原文的副本，只替换根路径与睡眠（`records\s09_hold_drill_1.txt`）：

```
repack_daemon b8ed3159e9a48b4e55ac453aaa002d677361b5803ed015592287dfb157f6fb2a
OK no_hold rc=0/0 sums_lines=40/40 part=no
OK hold_file rc=124/124 sums_lines=0/0 part=no
OK hold_empty_dir_is_no_hold rc=0/0 sums_lines=40/40 part=no
OK hold_then_release rc=0/0 sums_lines=40/40 part=no
OK duplicate_attempt_without_0020 rc=0/0 sums_lines=40/40 part=no
OK duplicate_attempt_with_hold rc=124/124 sums_lines=0/0 part=no
HOLD_DRILL cases=6 differences=0 PASS
```

候选脚本的演练，第一次也是唯一一次输出（`records\s09_hold_rehearsal_1.txt`）：

```
OK now_14 rc=0/0 word=HOLD_PLACED/HOLD_PLACED hold=new/new
OK last_safe_19 rc=0/0 word=HOLD_PLACED/HOLD_PLACED hold=new/new
OK late_20 rc=3/3 word=HOLD_REFUSED/HOLD_REFUSED hold=absent/absent
OK sums_exist rc=3/3 word=HOLD_REFUSED/HOLD_REFUSED hold=absent/absent
OK part_exists rc=3/3 word=HOLD_REFUSED/HOLD_REFUSED hold=absent/absent
OK sent_twice rc=3/3 word=HOLD_REFUSED/HOLD_REFUSED hold=old/old
OK no_markers rc=3/3 word=HOLD_REFUSED/HOLD_REFUSED hold=absent/absent
grep: -P supports only unibyte and UTF-8 locales
DIFF guard_words grep_rc=2
HOLD_SCRIPT_REHEARSAL cases=8 differences=1 FAIL
```

不一致项只有第 8 项：本机 `grep -P` 拒绝了我设的 `LC_ALL=C`，所以"脚本里有没有会被发送封装拒绝的词"**没有核成**。没有改、没有重跑、没有换方法。

### 4.3 为什么不能等 19/20

`ok` 数的是打包完成，比转到晚 30–44 分钟，而转一批只要 14–28 分钟（`records\s09_timing_1.txt`）。若第 20 批紧跟着排队，报警出现时它多半已经转到；两次 `.ok` 的间隔可低到 1 分钟，短于观察的一轮（`records\s09_figures_1.txt`）。这是用不同批次的时长组合出来的推断，没有观察过排队的实例。

## 5 现况与本机进程

| 项 | 读数 | 来源 |
|---|---|---|
| 守护 / 训练 / 卡上计算进程 | 1 / 0 / 0 | `records\s09_look_4.txt`，23:18:38 |
| `/home`、`/tmp3` 可用 | 0、3,964 GB | 同上 |
| `/home` inode 余量 | 2.2 亿，不是 inode 用尽 | `records\s09_full_disk_1.txt` |
| 状态 `.part` | 0 字节，守护每次失败时按设计重写 | `records\s09_full_disk_3.txt` |
| 观察脚本、盲区监视 | 在跑（pid 11576、36276） | `records\s09_local_processes_5.txt` |
| 中转循环 | **推断**在跑（日志 2.3 分钟前刚写），进程未能指认 | 同上 |

桌面通知都返回手机未送达。

## 6 我的错误与更正（不改原文件）

- `REPORT_CL471_HOME_ALARM_20261122.md` 第 5 节 C 的两句作废："第四种是冻结前最后一次处理的机会"与"最多晚一轮"。同报告 A 项补上"不要挪到 `/tmp3`"。
- 22:54 聊天里：推荐本机中转暂不送（被 R1 取代）；把组合推断说成"100 of 100"的把握；"21–56 GB/h"下限向内取整，应为 20–56。
- 22:39 与 22:45 两次本机进程核对只打印、没有存进 `records\`，违反裁定"输出写进 records"。此后各次都已存。
- 遗留进程，见 R4。

## 7 多代理

裁定写的是不做多代理编排。用户随后在本会话明确许可（`records\s09_orchestration_permission.txt`），据此用了一个工作流：6 个只读代理（3 个审读、3 个逐条反驳），453 次工具调用都是读、搜索与返回结果，没有远端命令，约 164 万 token。原文 `records\s09_review.txt`。本报告只采用了我按原文件复核过的条目。

## 8 破坏性命令扫描（第 12 条）

范围：22:37:37–23:18:26，主会话与全部代理记录共 18 份（`records\s09_scan2_all.txt` 及各 `.detail.tsv`）。主会话 82 次调用、72 处命中：

- **删除、移动、停进程、改已交付文件：0。**
- 文件工具写入 21 次：新脚本与记录、上一份报告的创建，以及 1 次对 `checks\s09_rehearse_hold_v1.sh` 的编辑（在它第一次运行和记 SHA 之前）。重定向 51 处，都带 noclobber。
- 扫描看不到脚本内部：替身目录里有 1 次 `mv -n` 与若干改名，`timeout` 结束了 2 个替身进程；守护按设计重写自己的 `.part`；观察与监视脚本追加自己的日志。
- 此前两份 SHA 清单重算未变。扫描之后只新增本报告、核对脚本、记录、SHA 清单，并追加会话记忆。

## 9 主要脚本

| 路径 | SHA-256 |
|---|---|
| `checks\s09_log_alarm_v1.py`（在跑） | `c60b75f8cb7735bbfc30c6c751c58687fd2ad4fddfe719073489c20b3bccd9a0` |
| `checks\s09_drill_log_alarm_v1.py` | `8af8701921bdeab846d59bd0ee7696e17e79aa23f99716eab9d00d631c972521` |
| `checks\s09_static_inventory_v1.py` | `357e83df506de042dc99665e4ee4b05810eadc67f06b29c4b88b8e9da1fc3559` |
| `checks\s09_path_trace_v1.py` | `dcecd81136227d998c01bcab8320aaf13c54e846698aa0abbfc380c24cb0db4c` |
| `checks\s09_home_sites_v1.py` | `96b89226c6a529bb2f12f38ee410bb7d1270e635089c7a95de2e406fc6c5655b` |
| `checks\s09_hold_drill_v1.sh` | `0aafd615f9cf94221e20b60a97e8107ee7d6871f328317f8c7ad53a8f0bd1ecc` |
| `checks\s09_rehearse_hold_v1.sh`（FAIL 7/8） | `ed167d0ea4482423b7e80302ea39b2486e80d6bcdca0ce477fdc2ff4d0c6f6e1` |
| `remote\hold_sums_v1.sh`（候选，未批、未运行） | `b0814a5c4e226b5f5a1fb39d8e7152be1fb4610c6d6b26908426f13df6b3322d` |

交付后停下，只维持已获批的观察、监视与中转。
