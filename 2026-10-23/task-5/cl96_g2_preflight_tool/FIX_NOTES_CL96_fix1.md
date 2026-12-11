# CL v0.96 fix1 修订说明

依据：`APPROVAL_NOTE_CL_v0_96_fix1.md`（bdd6a1dc…）。被修版本保留原样：清单 89afb8bc…、stdin 3d1b81d8…、runner d549e4a9…、远端 c860e6e2…。**未批准 G2。没有连接服务器，没有登记 SSH 尝试，没有部署或调用验收。**

`TOOL_NOTES.md`、`READ_LIST_CL96.md` 与本说明冲突时，以本说明和 `READ_LIST_CL96_fix1.md` 为准。旧文件里这两句已作废：`TOOL_NOTES.md` 的「`immutable=1` 不读 `-wal`」，以及「超时时本地 ssh 被结束，远端写 stdout 失败后退出」。

## 1. 补齐计划漏项

| 项 | 实现 | 绑定来源 | 判据 |
|---|---|---|---|
| `identities.json` SHA | `bound_inputs` 段，只算字节哈希 | CL90 证据中 checker_plan 的 `identities`，runner 比对 33374d6d… | `identities_sha_equal` |
| `provenance.jsonl` 登记大小 | 来自树行，不打开文件 | CL90 证据 stat 表 7,306,464 B | `provenance_size_equals_registered` |
| manifest、cbound、A、mapping | 同上，只算字节哈希；`dataset_mapping.pkl` 不反序列化 | 候选配置 `sequence[0001]` | `batch_inputs_sha_equal` |
| ego 排除 | 同上 | 候选配置 `a_ego_exclusions` | 同上 |
| 第 0008 批验收记录 | 同上，不解析 | 路径用配置 `acceptance[0].token`；SHA 取本机绑定副本 e85e1ae1… | `existing_acceptance_record_sha_equal` |
| 第 6 批 `file_list.pkl` | `reference_read` 段，长读函数，只算字节哈希，不反序列化 | 路径、SHA 取配置 | `reference_file_list_sha_equal` |
| 第 6 批 `0.h5` | `reference_read` 段，单列读取组，不解析 | 路径、SHA 取配置 | `reference_h5_sha_equal` |
| 内存、PSI、OOM 环境 | `background_start`、`background_end` 两段，只登记 | RC L636–697、CL90 fix2 L694–715 与 L813–831 | **无判据、无阈值** |

**与附言的一处出入：** 附言要求第 6 批的历史大小和读取上限从绑定配置取，但**配置只有路径和 SHA，没有大小**。上限取自已绑定的 CL88.1 预检证据（a9b58ce6…）：587,773,202 B 和 924,179 B。runner 自动核对证据行的路径、SHA 与配置相同，且当时读取稳定、不是链接，否则拒绝生成 stdin。没有手抄数值。

第 6 批两个文件是提示「不读其他批次产物」的明确例外。通用 `guard` 仍拒绝它们，只能经 `h5_full_sha` 按绑定路径和上限打开。

背景段没有新增系统日志搜索；禁止词表新增 `journalctl`、`dmesg`。`oomctl dump` 和 `systemctl show` 进入命令白名单，范围同已审工具。

## 2. WAL

见 `WAL_LOCAL_VALIDATION_fix1.md`。工具的判定依据是读取视图和稳定性证据，不是「WAL 非空就失败」：

- 非空 `-wal` / `-journal`：读取照常，记 `unconfirmed_side_data`，总量不给，磁盘闸未知，整体 `UNKNOWN_PRESENT`，不是 STOP。
- 空或缺失：照常计入。
- 读取中变化、旁文件不可 stat：记入问题文件，没有总量。
- 配置值参与 max，但 max 需要 fresh；fresh 未知时 external 未知，不用配置值顶替。

**这是交付时要报告的未解决问题：** 按 10-30 的记录，真实 G2 很可能得不到磁盘闸通过。详见验证报告末节，需要你裁定。

## 3. SSH 超时

- `SSH_TIMEOUT_S = 7200` 写入 runner，取消 `--ssh-timeout-s`。这是等待上限，不是耗时预测。
- 超时、255、没有 done 行或最后一行不是 done：保存证据，退出 1，不重试，记 `remote_completion_unknown: true`。
- 本地 ssh 退出不证明远端 Python 已退出。没有新增远端 kill、清理或重连。
- 本条不授权 SSH。

**新增读取后的说明：** 第 6 批多读 588 MB，加上 10.8 GB，都算在这 7,200 秒内。没有演练过，不预测。

## 4. sd-pam 跟随 stat 后置

`companion_first_look` 现在的顺序：

1. 读父进程 `stat`、`status`。
2. 只有同账号才读父进程的其他 items 和 cgroup。**这也修正了原版的越界：** 原版不论账号都读父进程 items。
3. 父进程同账号、exe 链接在 `USER_MANAGER_EXES` 白名单内、启动 ticks 重读一致，才对 `/proc/<ppid>/exe` 做一次跟随 stat。
4. 读不到或身份变化：不豁免。扫描结束时重读启动身份和亲子关系的检查保留。

这是点名例外。`os.stat` 全脚本只有这一处，由词表扫描保证。

## 5. 每项检查相对驱动创建控制目录的时序

驱动在 SD L1485–1487 建 `acceptance/TOKEN/run-<ns>`。**G2 的所有检查都是外部预检条件，发生在驱动启动之前；G3 重读的也是。** 下表列的是驱动自身有没有同类检查、在建目录前还是后。「驱动：无」表示这项只有外部预检，不能写成驱动已有的保护。

| G2 检查 | 驱动自身 | 相对 L1485–1487 |
|---|---|---|
| 账号、主机、时钟、boot | 无 | — |
| 配置 SHA、`load_config` | 有（L1466） | **前** |
| 代码 SHA（含 common_utils、cross_stage_ledger） | 有（L1472 → L266–275），不查 mode、不查多余文件 | **前** |
| 代码 0444、目录恰好这些名字 | 无 | — |
| 参数与 acceptance 目标一致 | 有（L1476–1479） | **前** |
| 回执 SHA | 有（L1492） | **后**：不符时已留下空 `run-<ns>/` |
| close_held 字段 | 有（L1503–1508、L1524） | **后** |
| 树与五键 | 有（L1500、L1509–1510） | **后** |
| 0.h5 完整 SHA | 自算（L1500）；与 checker_plan 比较在 EXPECT 内（CK 119） | **后** |
| 账本行 | 有（L1514–1523） | **后** |
| 进程引用 | 有（L1517、L1526–1527），不可读的放过 | **后** |
| 无驱动、无 h5-* scope | 无 | — |
| 四闸与空间 | **无**（`accept_residual` 不跑四闸） | — |
| 隔离账本读数 | **无** | — |
| 控制根存在 | 隐含（L1485 `mkdir` 失败即抛） | **建目录时** |
| acceptance 根 | `mkdir(exist_ok=True)`，不判断 | **建目录时** |
| token 目录不存在 | **无**：`mkdir(parents=True)` 对已有 token 目录不报错 | — |
| 本批 ACCEPTANCE 记录不存在 | 只在最后 `write_new`（L1596）才失败，此时验收已跑完 | **后** |
| 0008 记录 | 无：驱动不读它 | — |
| identities | 有：`corrected_target_gate.py` L35 按绑定读取，属外壳内 | **后** |
| manifest、cbound、A、mapping、ego、批 6 | 在外壳内由各工具核（ES、VF） | **后** |
| 内存、PSI、OOM | 无，只登记 | — |

## 6. 既有局限（照实保留）

- G2 只查本账号，驱动还读其他账号可读的命令行，所以 G2 无引用不保证 G3 不被拦截。
- `load_config` 未执行；候选未部署。
- 第 6 批和 `0.h5` 的真实长读没有演练。
- `(sd-pam)` 只用替身测过。
- `local_scan()` 没有实跑。
- 服务器 `-S` 下的 `sqlite3` 未实测；导入失败时外部口径未知。
- `oomctl` 在 `-S` 环境的行为只有 CL88.1 的记录（当时用 `-B -I`）；它是子进程，失败只影响背景行。
