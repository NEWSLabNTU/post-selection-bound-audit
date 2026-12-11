# CL286 amendment 04 revision 05 回报

**桌面收尾通过 97/97；服务器计划 3 轮，完整完成 0 轮。实际启动 2 个远端尝试：1 个装配失败，1 个在 a 由操作员按缺陷规则停下。发现 2 项阻塞：Windows 深目录接续失败，以及合成 h 的接续载荷仍指向正式 DATA。候选未获通过，全部自建远端运行已停下，证据保留。**

时间：2026-11-20T17:57:00+08:00（Asia/Taipei）。本次是未冻结候选的真实 SSH 演练，不是正式预检；没有正式构建、发行或安装。生产四个 .py 与 config.json 保持输入 SHA。远端演练目录保留，没有执行目录清理。

## 1. 桌面安装器收尾

剩余测试通过 **97 / 97** 条断言：冲突 verifier 拒绝、错误钉住摘要拒绝，以及 revision03_runtime_root.py 主入口的 attach/continue 恢复。先前 251 条已完成断言和修订 02 的 4,825 条断言没有重跑。未运行其他桌面套件、构建器或核对器。

3 个指定链接案例从执行路径及构造代码移除，结果中记录未运行的原因：本机创建符号链接需要提升权限（前次 WinError 1314）。额外的未运行 release_root_link 探针也撤下；没有用 junction 替代。路径 guard 完全保留，等待审查方静态确认。

桌面剩余结果：`D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_work\revision04_fixture\remaining_results.json`，SHA-256 `bb4c1c1ec7ca4054f27f74fb42ef30682f016cfdf36a3daec631b9e815d57eff`。97 条中包括局部控制器的零打开断言；Access.acquire tripwire、外部 subprocess 回应和远端不重开的拒绝仍由桌面 fixture 提供，**仅覆盖本地控制器**。本次服务器部分不使用这些替身。

发布程序仅增加以下两条规则，移除插入块后与 `bd4cb00c68a0db11c9e1e033f17f5bd53408d5730a819ab1a0c3b6c5215b9022` 的原字节完全相等，其他行和安装 guard 未改：

**修订 05 操作员规则（本节后文的重装条件受这两条进一步限制）。**

1. 安装只做一次，在正式预检之前，且服务器上不存在本任务的远端运行。已有分离运行正在等待时，没有新派发不得重新安装；即使冻结与绑定完全相同也不例外。
2. 安装前操作员列出六个目标（amendment04、amendment04_authority、CODE_FREEZE_CL286_AMENDMENT_04.md、BINDINGS_CL286_TRUTH_v3.json、amendment04_deploy.tar、RELEASE_INPUTS.json），逐项记录存在性与属性，确认没有链接或 junction；在任务根执行 `dir /AL` 须显示没有此类项目，并保存完整列举结果。路径防护仍保留，链接案例因本机需要提升权限而不运行；不以 junction 替代测试。

程序新 SHA-256：`05d4738718707e20c6a970f765bc0d675d0bd2548565d0d9695fd2dd25b0866f`。差异文件：`D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision05_checks\RELEASE_PROCEDURE.diff`，SHA-256 `9045204c1c4f115286605398b007f41c210280f17eb5cd23ccfb8d0c112f5eaf`。

```diff
--- bd4cb00c/RELEASE_PROCEDURE_AMENDMENT_04.md
+++ revision05/RELEASE_PROCEDURE_AMENDMENT_04.md
@@ -46,6 +46,11 @@
 6. 输出是 `manifest.json`、`amendment04_deploy.tar`、`CODE_FREEZE_CL286_AMENDMENT_04.md`、`BINDINGS_CL286_TRUTH_v3.json`、`RELEASE_INPUTS.json`；执行方把全部摘要、确切命令、环境、身份及逐成员核对结果写入后续发行回报。冻结 JSON 身份块的 signed_at 必须由构建器在实际生成冻结记录时取当前带时区时间；source_approved_at 单独保留审批记录 signed_at。批准人、构建者、核对者、审批引用及四份 SHA（审批、源码快照、构建器、核对器）必须与独立钉住的审批逐项一致。核对器拒绝未来或早于源码批准的冻结时间。生产 freeze_time 与回执格式保持原样。
 
 ## 运行位置与安装
+
+**修订 05 操作员规则（本节后文的重装条件受这两条进一步限制）。**
+
+1. 安装只做一次，在正式预检之前，且服务器上不存在本任务的远端运行。已有分离运行正在等待时，没有新派发不得重新安装；即使冻结与绑定完全相同也不例外。
+2. 安装前操作员列出六个目标（amendment04、amendment04_authority、CODE_FREEZE_CL286_AMENDMENT_04.md、BINDINGS_CL286_TRUTH_v3.json、amendment04_deploy.tar、RELEASE_INPUTS.json），逐项记录存在性与属性，确认没有链接或 junction；在任务根执行 `dir /AL` 须显示没有此类项目，并保存完整列举结果。路径防护仍保留，链接案例因本机需要提升权限而不运行；不以 junction 替代测试。
 
 以下是后续获准发行后的运行合同，本次修订 03 不执行正式构建、冻结、安装或部署。
```

## 2. 实际位置、身份及装配修正

- 本地物理任务根：`D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_work\rehearsal241_01\site\cl286_noise_controls_execution`。
- 实际控制器推导日志：`D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_work\rehearsal241_01\site\cl149_seed2_usability_gate\DEV_TRUTH_ACCESS_LOG.md`。
- 实际控制器推导 pending：`D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_work\rehearsal241_01\site\cl286_noise_controls_execution\access_log_pending\2bd2780bc0a33cf1`。
- 远端工作根：`/home/thsxw/cl131/cl286_rehearsal241_01/`。
- 远端包：`/home/thsxw/cl131/cl286_rehearsal241_01/amendment04/`。
- 当前合成 freeze 身份 SHA：`7eba1b91cfe5d5b3b75afcd3f488292f227b74323fa6029ab2c601d60c009cc7`；bindings SHA：`22833007ebfbc5ed30b6027edecc08cec63bd202bdd187879e1225c8619ba0ac`。

先独立按控制器的 parent.parent 与 normcase/resolve 表达式推导，再记录本机 resolve 的实际结果；所有本地运行日志与 pending 都在给定 rehearsal241_01/site 中，没有指向正式位置。manifest 与一个明确标注非 tar 的占位文件只用于合成候选身份，未执行 release builder/verifier，没有产生签署发行。

仅演练配置改变 launch.work、desktop.ssh（透明优先级适配器）以及最后两份修订 04 依据的路径；两份依据的内容及 SHA 不变，放在远端演练目录内。生产配置没有修改。其余科研输入路径、阈值、预算、容量线、训练规则、四份生产源码均未替换。

真实 SSH 首条服务器命令是 nvidia-smi。使用 BatchMode=yes、公钥认证、严格主机键检查；没有 sudo，没有驱动/CUDA 改动，没有输入现有终端。透明适配器直接启动原生 OpenSSH，把远端命令前加 `exec ionice -c 3 nice -n 19`，真实 stdout/stderr/退出码透传；不模拟任何 RPC、远端状态、/proc、回执或拒绝逻辑。进程的实际 nice 与 I/O class 已由服务器再次读取为 19 / idle。适配器源码及每个自建 SSH 子进程 PID 记录均保留。

装配失败及修正均单独保留：

1. 首个通过 stdin 传参数的环境检查辅助命令超时，超时的具体阻塞点未单独定位；改为携带完整压缩参数的命令后核对成功，未改生产代码。
2. 初始一次性日志缺编号，控制器在远端启动前拒绝；加合成第 0 条后重试。
3. 初版透明适配器未正确转交 stdout；远端已被真实启动，本地因收到空 RPC 响应退出。修正为并行复制两个标准流，尝试 attach 原 ID，没有重启该远端进程。
4. 首个远端尝试在 a 检查发现两份新增依据仍指向未安装的生产 amendment04_authority。按 fixture 缺陷处理，把本机核对过的两份依据复制到隔离根并重绑合成身份；原身份在本机及远端 identity_history/initial 归档后再启动基线。
5. attach 的 282 字符路径失败。尝试同一物理目录的 Windows 长路径拼写，但候选代码的 resolve 消除了前缀，未解决。这一项没有通过改源码、注册表或迁移目录来绕过，详见第 4 节。

以上修正不把早先失败计为成功。所有远端源码 SHA、命令、启动 PID 与证据位置均保留。服务器实测 Python 3.10.22，numpy 2.2.6、scipy 1.15.3、h5py 3.16.0、torch 2.11.0+cu128；27 份绑定依赖摘要全部匹配。生产 truth_run_01 路径原先不存在，它是输出位置，不作为缺失数据输入处理。

## 3. 服务器各运行与真实 /proc

### 装配失败的早先尝试（不计为完成的基线）

run ID：`20261120T173319-1795167199074309000`；PID `1396357`；generation 1。实际运行约 18 秒，在 a 因缺少依据路径停止。原始 a.json SHA：`ff66d34068809c5e1e46812e406b474060da01501d19f644914b9fb430abb39f`。

| 步骤 | 状态 | 专项耗时 | 证据 SHA-256 |
|---|---|---|---|
| a | 失败 | 未产出；上述 18 秒为整次运行壁钟 | `ff66d34068809c5e1e46812e406b474060da01501d19f644914b9fb430abb39f` |
| b | 未执行：先前步骤停止 | 未产出；上述 18 秒为整次运行壁钟 | 无步骤文件 |
| c | 未执行：先前步骤停止 | 未产出；上述 18 秒为整次运行壁钟 | 无步骤文件 |
| d | 未执行：先前步骤停止 | 未产出；上述 18 秒为整次运行壁钟 | 无步骤文件 |
| e | 未执行：先前步骤停止 | 未产出；上述 18 秒为整次运行壁钟 | 无步骤文件 |
| f | 未执行：先前步骤停止 | 未产出；上述 18 秒为整次运行壁钟 | 无步骤文件 |
| g | 未执行：先前步骤停止 | 未产出；上述 18 秒为整次运行壁钟 | 无步骤文件 |
| h | 未执行：先前步骤停止 | 未产出；上述 18 秒为整次运行壁钟 | 无步骤文件 |
| i | 未执行：先前步骤停止 | 未产出；上述 18 秒为整次运行壁钟 | 无步骤文件 |
| j | 未执行：先前步骤停止 | 未产出；上述 18 秒为整次运行壁钟 | 无步骤文件 |

### 计划运行 1：修正装配后的基线

run ID：`20261120T173533-1795167333736308800`；本地控制器 PID `19988`，远端 PID/session/process group 均为 `1452416`；generation 始终为 1。
开始：`2026-11-20T17:35:36+08:00`；停止信号：`2026-11-20T17:51:10+08:00`。从进程开始到停止信号的壁钟约 **934.8 秒**；未产生 a 的专项 seconds。
运行保持在 a；发现 h 的隔离缺陷后按派发停下。先核对 UID、PID、start_ticks、boot_id、命令、owner token 和会话仅有本进程，再只向该 PID 发 SIGTERM。停止后 same_process/group_present/starter_present 均为 false。没有人为切断基线本地 SSH 来冒充运行 2。

| 步骤 | 状态 | 专项耗时 | 证据 SHA-256 |
|---|---|---|---|
| a | 执行中由操作员停止（隔离缺陷，未完成） | 未产出 | `1eaf6ee422ee240eafacea6956aafce416b37c40eb878cc6fe184ee9254c312a`（最后心跳） |
| b | 未执行 | 未产出 | 无步骤文件 |
| c | 未执行 | 未产出 | 无步骤文件 |
| d | 未执行 | 未产出 | 无步骤文件 |
| e | 未执行 | 未产出 | 无步骤文件 |
| f | 未执行 | 未产出 | 无步骤文件 |
| g | 未执行 | 未产出 | 无步骤文件 |
| h | 未执行 | 未产出 | 无步骤文件 |
| i | 未执行 | 未产出 | 无步骤文件 |
| j | 未执行 | 未产出 | 无步骤文件 |

基线控制器随后观测到远端已不在且没有完整报告，生成 CONTROLLER_STOP_REPORT.md；没有重新 launch。其 remote_final_status.json SHA：`a17192e61a417cdb344e01190fd9d32ea145b6983b7dc453c4bcf4b081ce9dac`。本地退出监测记录的 ExitCode 为 null，不把推断返回码当成实测退出码。
两次远端尝试均没有到达 i，因此 receipt 数 0、ack 数 0；不能据此宣称“每个回执恰好一次”要求已验证。

### 计划运行 2、3：未启动

运行 2 的“a 至少 5 分钟后切断并 attach”和运行 3 的“h 切断、attach、合资格 continue”未执行：都依赖已失败的本地接续目录，且完整 a–j 都会进入未隔离的 h 输出路径，因而不是不受已发现缺陷影响的独立运行。没有更换 PID 或 run ID 把重算当成恢复。

| 步骤 | 运行 2 | 运行 3 | 耗时 / 证据 |
|---|---|---|---|
| a | 未启动 | 未启动 | 无；不记为通过 |
| b | 未启动 | 未启动 | 无；不记为通过 |
| c | 未启动 | 未启动 | 无；不记为通过 |
| d | 未启动 | 未启动 | 无；不记为通过 |
| e | 未启动 | 未启动 | 无；不记为通过 |
| f | 未启动 | 未启动 | 无；不记为通过 |
| g | 未启动 | 未启动 | 无；不记为通过 |
| h | 未启动 | 未启动 | 无；不记为通过 |
| i | 未启动 | 未启动 | 无；不记为通过 |
| j | 未启动 | 未启动 | 无；不记为通过 |

唯一实际发出的 attach 是修复透明适配器后对早先 run `20261120T173319-1795167199074309000` 的尝试，本地在容量探针处失败，未到达其远端 reconcile。远端该 run 已自行因依据缺失结束。没有发出 continue：未建立一个既可合法接续又满足本地路径/输出隔离条件的运行，且原代码拒绝已 failed 的终态。

共保存 **21 次**真实 /proc 快照，每次进程数 1301–1674，基本 stat/UID 不可读记录 0。实际执行原版 same_process、group_present、starter_present，没有出现权限异常或其他用户进程导致的错误结论；存活阶段为 true，结束后为 false。environ/cmdline 只按原函数的归属范围读取，不能外推为所有用户的所有 /proc 文件都可读。

| run | PID / session | start_ticks | owner token | generation |
|---|---|---|---|---|
| `20261120T173319-1795167199074309000` | `1396357` / `1396357` | `553171403` | `029ccc24fabde880bfe0a403df150d62c411887f0cd4269c2ae967bbff35dda5` | 1 |
| `20261120T173533-1795167333736308800` | `1452416` / `1452416` | `553184838` | `bef56ebcbc05f498262496119d1b6d962c0f7a513534b6fb62f6d67dd997db6a` | 1 |

所有字段来自实际 launch 与 /proc，比对原始快照见索引；未用假 /proc。

所有 16 次存活基线采样均为 nice 19 / idle；16 次 GPU compute PID 采样未见两个演练 PID。没有进入 h 或产生角色子进程，没有申请 GPU、选择或抢占 CL308 的卡，也没有改任何其他用户进程或 nvidia-cuda-mps-server。CL308 的具体 PID 未由命令行可靠识别，不据此宣称空闲 GPU 归属；本次无需执行 GPU 步骤。 最后存活采样 rchar=24181863123 字节、read_bytes=20217921536 字节；它们是进程 I/O 计数，不是已通过的数据校验条数。

与桌面结果的区别：桌面 97 条覆盖剩余安装行为和本地恢复，外部响应是替身；服务器实际执行了已核对候选、真实 SSH、真实分离进程和 /proc。装配错误、真实耗时、当前 Windows 深目录的接续失败及实际远端结果不能从桌面通过推导出来；服务器各项只按上面的原始证据判定。

## 4. 生产候选与环境边界中的实际缺陷

本机指定深目录下的接续失败发生在未改的 `cl286_controller.py:533,539` 和 `cl286_preflight.py:44,47`：controller_sessions 再加一次时间戳后，capacity 的 write_probe 路径长度为 **282**，原生 Python 3.9.13 抛 FileNotFoundError；对应目录已由候选创建。本机 `LongPathsEnabled=0`。给启动路径加 `\\?\` 后，现有 Path.resolve 又还原成普通路径，不能修复后续 I/O。该结果限定在本机和派发指定深目录，不声称所有部署位置均失败。

证据：`D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision05_checks\WINDOWS_ATTACH_PATH_LIMIT.json`，SHA-256 `35c826f2052e84737fdc69c6deef5c78999c40f65c004c67b767ab3f54b7ad67`；原始 stderr 在索引中。attach 已实际失败；continue 共享同一接续目录与容量检查，尚未实测，不能记为通过。计划的 a/h 切断后接续依赖此路径，不能把再次启动重算当成接续。

最小后续建议：另经审查后，为本地证据文件 I/O 增加 Windows 长路径处理，同时保持规范日志身份和 pending 键的算法；或者由新派发明确授权更短的一次性根。**本次未实施这些变更**，也没有改 Windows 注册表。

第二项是**合成 h 的接续载荷没有隔离**，证据是未改源码和实际配置的确定路径映射，未执行一次外部写入来重现：cl286_preflight.py:517 只设置 roles.output_data；:596 调用 run_role；cl286_truth.py:679 的 finally 仍调用 persist_role_result；:88–97 固定选择 cfg.paths.data。实际目标为 `/home/thsxw/cl131/cl286_noise_controls_data/continuation/<token>/<role>.result.json`，在 `/home/thsxw/cl131/cl286_rehearsal241_01/` 之外，即使 result=None 也会写入。a 的真实读取与元数据证据已保留；发现后在进入 h 前核验归属并停止。

最小后续建议：为 synthetic role persistence 显式传入并校验当前隔离 preflight attempt 下的载荷根，实际生产运行继续使用原 DATA 默认值，预测输入路径保持只读；另补真实服务器的输出范围检查。未实施。97 条桌面补测没有运行远端 h，不能覆盖这个落点。详见 `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision05_checks\OBSERVED_ISOLATION_DEFECT.json`。

## 5. 正式日志、pending 与 truth sentinel

正式日志只计算 SHA，没有读取供内容分析、修改或追加。

| 检查 | 开始 | 结束 | 结论 |
|---|---|---|---|
| 正式日志 SHA-256 | `f9d58ca5f0eae82cfa54e1af724bd5f1405a99e9d1f8954c50973dad096cc4c3` | `f9d58ca5f0eae82cfa54e1af724bd5f1405a99e9d1f8954c50973dad096cc4c3` | 相同 |
| 真实 access_log_pending | 存在且为空 | 存在且为空 | 通过 |
| truth sentinel | 仅真实预检的 sentinel 计数 | 装配失败尝试：0；被 SIGTERM 停止的基线：无最终计数 | 完整实测未建立 |

两个尝试均停留在 a，服务器最终检查确认 h_attempts 不存在、role actual marker 为 0、receipt/ack 均为 0。根据已执行路径，未进入真实 H5 打开或合成角色；本机辅助命令对 H5 仅查询存在性，未打开内容。首个失败尝试 PREFLIGHT.json 的 truth_sentinel_calls=0；基线被停止后没有最终 PREFLIGHT.json，不能伪造它的 sentinel=0 计数。正式日志不变和 pending 为空均有前后实测。服务器共保留 53 个文件的摘要库存，没有删除。未使用 skill、子代理或多代理。

## 6. 未建立的结论

没有 a–j 完整通过的服务器基线；没有按要求在 a≥5分钟或 h 切断后完成 attach；没有合资格 continue 的实际成功记录；没有到达 i 的回执及应答恰好一次覆盖；没有 h 的耗时/内存/输出量或基线最终 sentinel 计数。长路径错误和隔离缺陷均未修复。两项都会影响后续计划运行，不以重新启动、改生产代码、修改系统策略或改写终态继续。最终证据收集器曾在本地校验阶段漏导入 hashlib，已修正并对已保存的远端结果完成校验，没有重跑预检。

## 7. 前后摘要与证据索引

| 输入 | 开始 SHA-256 | 结束 SHA-256 |
|---|---|---|
| `cl286_noise_controls_execution/RELEASE_PROCEDURE_AMENDMENT_04.md` | `bd4cb00c68a0db11c9e1e033f17f5bd53408d5730a819ab1a0c3b6c5215b9022` | `05d4738718707e20c6a970f765bc0d675d0bd2548565d0d9695fd2dd25b0866f` |
| `cl286_noise_controls_execution/amendment04/cl286_controller.py` | `bc8f67c7b35e9692c31fa5559857e3792af1698d6aa4173f587f7ba6b1af6e1c` | `bc8f67c7b35e9692c31fa5559857e3792af1698d6aa4173f587f7ba6b1af6e1c` |
| `cl286_noise_controls_execution/amendment04/cl286_truth.py` | `a79f3f532ee6fcb08b034c9e26b3927fae98560cea3e1d212eb7955d8f8d9b7b` | `a79f3f532ee6fcb08b034c9e26b3927fae98560cea3e1d212eb7955d8f8d9b7b` |
| `cl286_noise_controls_execution/amendment04/cl286_preflight.py` | `52aad52afdcba5593a687225244bb51580f812218c91083e27ed38ea7375ecae` | `52aad52afdcba5593a687225244bb51580f812218c91083e27ed38ea7375ecae` |
| `cl286_noise_controls_execution/amendment04/cl286_runtime.py` | `d1d5b71e9aebbbfdc7ca96468037a4a8d146549be2f681ddcf298e05c8d2396f` | `d1d5b71e9aebbbfdc7ca96468037a4a8d146549be2f681ddcf298e05c8d2396f` |
| `cl286_noise_controls_execution/amendment04/config.json` | `09ad3222f6368b73b1a391fbfbdb3ebfa2aca7752719d6adc2522d26448f5f03` | `09ad3222f6368b73b1a391fbfbdb3ebfa2aca7752719d6adc2522d26448f5f03` |
| `cl412_gate_heldout_v0_7_cl286_revision03/CONFIRMATION_CL286_AMENDMENT_04_REVISION_03.md` | `bd253e82febce8141b5c11f2958d892df3a55c1698a7759bd3d8bea4f23e6eca` | `bd253e82febce8141b5c11f2958d892df3a55c1698a7759bd3d8bea4f23e6eca` |

| 证据文件 | SHA-256 |
|---|---|
| `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision05_checks\INPUT_HASHES_BEFORE.json` | `2505aadd93fd2ab762244b4606be35d34ba7e4b04260e882eb637389bb4424d9` |
| `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision05_checks\INPUT_HASHES_AFTER.json` | `9c18b368ec94bbb8deb653f838e655b3f1221e37afbdb9e35672bc3314855990` |
| `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision05_checks\FORMAL_LOG_BEFORE.json` | `f1c38092e082966913b7950d1c018b010bc38cef340fefccd0eca240964504d4` |
| `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision05_checks\FORMAL_LOG_AFTER.json` | `f1c38092e082966913b7950d1c018b010bc38cef340fefccd0eca240964504d4` |
| `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision05_checks\REAL_PENDING_AFTER.json` | `14a262f1d617df2a3fe3497d9f6cffee89a4a222b7656ef20f030e48380a0a41` |
| `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision05_checks\ADDED_OPERATOR_RULES.md` | `8b8eec3e1857bb7aa9fb6b668b4283093014c5f298e4627d71b6edf66a48ff6a` |
| `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision05_checks\RELEASE_PROCEDURE.diff` | `9045204c1c4f115286605398b007f41c210280f17eb5cd23ccfb8d0c112f5eaf` |
| `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision05_checks\REVISION04_INSTALL.diff` | `9d401a99d3e059996a58bfc0f230f42acf937002f918eec48ed6edec47d36cfd` |
| `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision05_checks\241_nvidia_smi_first.json` | `dfb201b603cca92954f469fb6184d559339b9fed8045b2301aa596dd67bf5769` |
| `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision05_checks\241_nvidia_smi_first.stdout.txt` | `e8dcaa22bdf913499bc8bd22bb3584a3c456ec92328be16ad2bd2c3454c497f0` |
| `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision05_checks\241_environment.stdout.json` | `fcbc31c4f926733f9bce833d043ec7d703d19c9664a19b058975923ce43bfcca` |
| `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision05_checks\REHEARSAL_IDENTITY.json` | `f84e2759949d86b7b9e3a17d93624a30581ab3efbc169219e51bba0753ca3ec0` |
| `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision05_checks\FIXTURE_LOG_REPAIR.json` | `aebdd0845781ebb06ed2be73e53b437685d4e9e849b6e6db9c01fe1cb1af82b5` |
| `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision05_checks\FIXTURE_REPAIRS.json` | `d73e4be93bf66072587058ca8b39d5e67047f3012b0056f6863bde3870d745a4` |
| `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision05_checks\PrioritySsh.cs` | `50c6790a0a212ee3d2e02f804341220c00fefbcb6084ae3506a222ad4e40280d` |
| `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision05_checks\OBSERVED_LOCAL_DEFECT.json` | `01e03e500c141d6fb2a091fd802bba4a789efe94e41450039b1100bce9794ed6` |
| `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision05_checks\WINDOWS_ATTACH_PATH_LIMIT.json` | `35c826f2052e84737fdc69c6deef5c78999c40f65c004c67b767ab3f54b7ad67` |
| `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision05_checks\WINDOWS_LONG_PATH_POLICY.json` | `fe4fc5bcabc3b0b903bf4383f3c3e20a31cd66863602d7943f3715766ce47dad` |
| `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision05_checks\OBSERVED_ISOLATION_DEFECT.json` | `854fc6d2981b16c6e06217448293f1047a7380de5b82fb1858913ccbe70e7bd8` |
| `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision05_checks\STOP_OWN_RUN_COMMAND.json` | `b7bea6bace557e24378ffee6ad2aa22c2f6babb80f87a47bdcfd187443255189` |
| `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision05_checks\STOP_OWN_RUN_RESULT.json` | `da87862e2f042bfd86cb668fc27d69ff1ec9863db0702b0087b2e03560abf73e` |
| `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision05_checks\FINAL_REMOTE_CHECKS.json` | `5fa2f58687ebe6287b97fa19f56d1fae07ee0707b27bb2758f0296b2d48412f1` |
| `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision05_checks\FINAL_SUMMARY.json` | `de8bfb028a7e943379a5d82b837479bb83a239f49e7892f5145222d69348fb7c` |
| `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_work\revision04_fixture\remaining_results.json` | `bb4c1c1ec7ca4054f27f74fb42ef30682f016cfdf36a3daec631b9e815d57eff` |
| `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04\tests\revision04_install.py` | `9aa5c9957209a68e6198941b496cfdc91575dd8fad2ba7b9253a8b345f7d127f` |
| `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04\tests\revision03_runtime_root.py` | `53de021ff0deb7970fe5a23669c77c74d18f2b8bb70932fd41e0acb7eb154c7f` |
| `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision05_checks\controller_jobs\baseline_attach_fixture_repair\stderr.txt` | `17d7da0d19abfb5427b024f4056fd85d36055a8935b1cfd8c453b50dc80d226c` |
| `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision05_checks\controller_jobs\baseline_ready\process.json` | `9b93fc9abdc6be09af1237272d8bc94c8808156cad88e1342e6d131aa1542d36` |
| `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision05_checks\controller_jobs\baseline_ready\exit.json` | `a4d709e2c53c976b34435c778b10707d2626f3c1c072258504d854c1793e6cac` |
| `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_work\rehearsal241_01\site\cl286_noise_controls_execution\preflight_runs\20261120T173533-1795167333736308800\CONTROLLER_STOP_REPORT.md` | `9c7b43a9b4d37b9570101ab8d79c0ae96e3a4f985eeb3bca6d55fea20794c732` |
| `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_work\rehearsal241_01\site\cl286_noise_controls_execution\preflight_runs\20261120T173533-1795167333736308800\remote_final_status.json` | `a17192e61a417cdb344e01190fd9d32ea145b6983b7dc453c4bcf4b081ce9dac` |
| `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_work\rehearsal241_01\site\cl286_noise_controls_execution\preflight_runs\20261120T173533-1795167333736308800\access_start.json` | `cd17810f821173bc07434c987e17ec39cfbda9195af54339ee108d328e7ae48d` |
| `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_work\rehearsal241_01\site\cl286_noise_controls_execution\preflight_runs\20261120T173533-1795167333736308800\access_end.json` | `2050fa10e2a753cdb0ed0fef2206cce5df16236401dc3a68e83c905268b60abd` |
| `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision05_checks\remote_evidence\20261120T173319-1795167199074309000\PREFLIGHT.json` | `448a14460fc1885afdd32bcbcea5e288508e734c731d9f26a1ff4370923f4ed7` |
| `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision05_checks\remote_evidence\20261120T173319-1795167199074309000\a.json` | `ff66d34068809c5e1e46812e406b474060da01501d19f644914b9fb430abb39f` |
| `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision05_checks\remote_evidence\20261120T173533-1795167333736308800\launch.json` | `2b0f05e7d170779cfa64dd21b2919c183d728de60bda8cc7292be4f4027be84d` |
| `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision05_checks\remote_evidence\20261120T173533-1795167333736308800\heartbeat.json` | `1eaf6ee422ee240eafacea6956aafce416b37c40eb878cc6fe184ee9254c312a` |
| `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision05_checks\remote_observations\20261120T093300_850976Z.json` | `5caf969d62834fd4ddd67490cfe6ad4ef8d2e14d79ad81217011168b80e7a9d8` |
| `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision05_checks\remote_observations\20261120T093325_340913Z.json` | `b7937b531990a37a1fc2d9dfeff9fe8a9f3c11ec94b395df95dbedc696e4c168` |
| `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision05_checks\remote_observations\20261120T093419_156851Z.json` | `6a23fd351160d5d21106f18f8a60404a5e499b7397a18ec7bd75c6e2abb1093b` |
| `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision05_checks\remote_observations\20261120T093549_143920Z.json` | `373c759a6682d2149a7375801ce019649b561ca1f9ccc48f2c8f59f00b9b1ced` |
| `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision05_checks\remote_observations\20261120T093627_663464Z.json` | `cfc3dc673e90cd1ad975cdee2ac66ed53ad3f80d7f8861fa13d427f09974af40` |
| `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision05_checks\remote_observations\20261120T093736_280901Z.json` | `f531fc950673af93c057818e103fb5b6e360ae97db9c3152b58a646859ded21f` |
| `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision05_checks\remote_observations\20261120T093929_046416Z.json` | `09f59ffb84724537bb130562292f63d7bc1351736550ca7cc8cd965714c47a2f` |
| `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision05_checks\remote_observations\20261120T094124_182405Z.json` | `ed3762b3d8ea20da8bfa6224628c5e056b1b493b3ec69485d1d28d0d79a0e11a` |
| `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision05_checks\remote_observations\20261120T094147_628952Z.json` | `696897ef85c980da13b14132a5d42ed5f4b0cdc964c117e00886e20947c9b8c9` |
| `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision05_checks\remote_observations\20261120T094234_753046Z.json` | `5e5de5788244e2f9449860a4e9bef6de3a4d9e55232cc5efa77fa991e635d4d5` |
| `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision05_checks\remote_observations\20261120T094321_490852Z.json` | `87966a98a0e4b107b69f77273d0aed45dc2de340d99cf3d4acc8fc6f088dd6af` |
| `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision05_checks\remote_observations\20261120T094413_206517Z.json` | `6903a3a7ff45b01905cb9708d5921c3d3613d7ca89f518b2e8de53f83851b3c1` |
| `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision05_checks\remote_observations\20261120T094459_824613Z.json` | `b19b26e15bcd6d66ea370e74053a75fb85d0427a7a0aaa7ca796e3648831bc3b` |
| `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision05_checks\remote_observations\20261120T094549_948349Z.json` | `54ef37fb21421079d1b9722caf95562e5d8e7c1cf45a3b8c7ce86f937cf21b01` |
| `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision05_checks\remote_observations\20261120T094637_106369Z.json` | `fee0d232bece37deab286bd4379ccba642898e64076d9bcb4a2c9aa7c887167d` |
| `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision05_checks\remote_observations\20261120T094724_007711Z.json` | `151c776e559c48efe16a3c285e5e301834ac60b8966765632c124cacbd25283a` |
| `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision05_checks\remote_observations\20261120T094810_677753Z.json` | `c943ad75ef82f45ce5341bb4c7e5d93da9d820f86e308297c336a3d42a92563b` |
| `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision05_checks\remote_observations\20261120T094914_799113Z.json` | `837d1be469e5751dbecb410fe3d64a98e7b2dc3ef17e2fb08e94a98508660297` |
| `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision05_checks\remote_observations\20261120T095019_783163Z.json` | `49e45410e63076fc3896f2e9b95fc0eb50778e511b3ee69eb616c1185401d512` |
| `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision05_checks\remote_observations\20261120T095126_709921Z.json` | `3187fd3ae6e992914c91736978b20748a38133803e1eaf9d03abca6813fef17d` |
| `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision05_checks\remote_observations\20261120T095135_625419Z.json` | `f3aa2ca8e30b2ab298428398b36f5f3b14e36af10d645e1c93f1f25e6e92fcaf` |
