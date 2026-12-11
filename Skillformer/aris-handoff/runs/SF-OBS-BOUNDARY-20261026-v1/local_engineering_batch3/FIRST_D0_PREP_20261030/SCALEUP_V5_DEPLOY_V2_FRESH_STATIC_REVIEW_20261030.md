# 规模化 v5 / 部署 v2 提前 fresh 复审记录（2026-10-30）

合同：`SF-OBS-BOUNDARY-20261026-v1`  
状态：`READ_ONLY_REVIEW_COMPLETE / PASS_FOR_NO_FIRST_D0_CODE_BLOCKER / PROVISIONAL / NO_EXECUTION_AUTHORIZATION`

用户决定将原定于首个父日志跑通后的复审提前。实现来源为 Claude；本轮是 fresh Codex 会话，因此相对源码作者家族是 cross-family。按 ARIS 的严格口径，当前执行者和 reviewer 都是 Codex/OpenAI，且实际 reviewer 型号只有 requested 证据，故 `review_independence=same-family`、`acceptance_status=provisional`，不得登记为 ARIS cross-family accepted。

本文件完整保存 reviewer 的最终答复；原始 trace 见 `.aris/traces/experiment-bridge/2026-10-27_run02/079-scaleup-v5-deploy-v2-fresh-codex.*`。

---

# 规模化 v5 与部署 v2 fresh 静态复审

## 1. 复审者身份与证据边界

我是本轮新启动的 Codex 复审子会话。requested 为原生 Codex reviewer；当前工具没有独立返回实际后端型号，因此不能认证某个具体型号，也不能仅据此登记为已核实的 cross-family。

本轮另派生只读子会话 `deployment_static_check`，范围为部署脚本、部署自测及直接依赖；其型号同样没有独立回执，属于 Codex 同家族辅助核对。最终判定由主 reviewer 负责。

需要披露：没有打开 071/072 复审原文，但按项目要求检索 tracker 时，工具意外返回了其中对 071/072 的历史结论摘要。因此，本轮不能声称“完全未接触旧结论”；以下发现均依据当前代码独立定位，没有采用旧结论作为证据。

## 2. 范围覆盖

以下路径均相对于 `D:\Codex\Skillformer\aris-handoff`。

| # | 指定文件 | 覆盖 |
|---|---|---|
| 1 | `tools/formal_data_store_v5.py` | 已完整阅读 |
| 2 | `tools/formal_data_boundary_v5.py` | 已完整阅读 |
| 3 | `tools/formal_data_extract_v5.py` | 已完整阅读 |
| 4 | `tools/formal_data_load_v5.py` | 已完整阅读 |
| 5 | `tools/formal_nuplan_source_v3.py` | 已完整阅读 |
| 6 | `tools/deploy_server_v2.py` | 已完整阅读 |
| 7 | `tools/test_formal_scaleup_v5.py` | 已完整阅读 |
| 8 | `tools/test_formal_data_v3.py` | 已完整阅读 |
| 9 | `tools/test_formal_data_regressions_v3.py` | 已完整阅读 |
| 10 | `tools/test_formal_nuplan_compat_v3.py` | 已完整阅读 |
| 11 | `tools/test_formal_time_grid_v3.py` | 已完整阅读 |
| 12 | `tools/test_formal_scaleup_v4.py` | 已完整阅读 |
| 13 | `tools/test_mini_compat_driver_v2.py` | 已完整阅读 |
| 14 | `runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch2/DEPLOY_v2_selftest/selftest.py` | 已完整阅读 |

额外完整阅读的直接相关测试：`test_formal_processor_v3.py`、`test_proc_io_supervisor_v3.py`、`test_proc_io_supervisor_v4.py`；另读其 synthetic v5 entry 两个入口文件，以及 v3 boundary/extract/load、time_grid、supervisor、SQL、processor 实现。

部署辅助子会话还核对了 `deploy_server_v2.py:74–78` 所列其余测试及 training/calibration/K fixtures 的导入与路径相关段落，并读取既有 `DEPLOY_v2_selftest/selftest.log`。这些部分不宣称逐行完整审查。

已读取指定合同、计划、预注册、硬上限草案；policy/tracker 按当前角色、权限和部署相关内容核对。

## 3. 唯一总判定：PASS

范围仅为：**未发现首个冻结 D0 父日志提取前必须修复的 P0/P1 代码缺陷。**

这不是执行授权，也不是四分片真实数据运行成功的证明。stat、地图复查及最终确切提取请求仍须依现有门槛完成。

## 4. 发现

**P0/P1：无。**

### P2-1：loader 不检查提取完成状态；已发布 manifest 不等于成功任务。规模化自动消费前修复

定位：

- `formal_data_extract_v5.py:170`：依次发布 targets、inputs manifest。
- `formal_data_extract_v5.py:183`：之后才检查授权并提交 summary。
- `formal_data_load_v5.py:49`：loader 认证 manifest 后返回，没有检查 summary 或成功回执。

触发机制：两个 manifest 已发布后，最后授权检查或 summary 写入失败，进程失败但 manifest 保留。若随后另行生成绑定这些 manifest 的加载授权，loader 仍会接受；因此不能用“loader 能读”代替任务完成验收。

首个 D0：失败末段可能产生上述残留，但 `HARD_LIMIT_PLAN_V4_DRAFT.md:80` 已要求 leader exit 0、完整监督回执及 summary/manifests。按该门槛执行不会误验收，故不是本次 P1。

测试缺口：`test_formal_scaleup_v5.py:294` 只模拟 manifest 发布前的父日志失败；`:491` 检查正常成功的 summary。没有覆盖“manifest 已发布、summary 失败”后的加载拒绝。

最小修复方向：后续自动消费必须复用现有完成验收条件，拒绝没有成功验收的目录；不需要新增哈希协议。

### P2-2：部署自测吞掉失败退出码，并删除完整诊断记录。下次使用该自测前修复

定位：`DEPLOY_v2_selftest/selftest.py:78`、`:81–98`。

触发机制：生产部署测试失败时，`deploy_server_v2.py:157` 拒绝，main 返回 2；自测只打印该 code/error，继续执行没有断言的边界检查，最后删除临时记录目录并正常返回。因此 **selftest exit 0 不证明部署及测试通过**。

首个 D0：不会直接触发；它不在提取运行链中，生产部署入口自身也没有吞掉失败。此发现不证明历史部署失败。

测试缺口：自测本身没有故障注入来验证非零退出传播，边界检查也只打印布尔值。应断言期望结果、传播失败，并保留失败记录。

**P3：无。**

## 5. 调用链、部署闭包与测试缺口

首个 D0 的静态链闭合：

- v5 boundary 复用 v3 的精确请求授权、冻结角色、完整分片数量及工具 SHA 门禁；B、清单外和角色不符先于 source 拒绝。
- source 合并同父日志分片，按 timestamp 排序；重复 timestamp 的 token/pose 冲突会拒绝。记录身份使用 parent＋anchor，与登记的去重规则一致。
- nearest_grid_v3 使用最近 lidar 帧、平局取较早；历史/未来以选中 anchor lidar 为基准，并在数值读取前调用统一时间检查。
- A 不构造 `NuPlanTargets`，不会采样或读取 future targets；input loader 不打开 target 路径。
- 子进程失败或超时不会返回成功；数组写入后重读校验，manifest 原子改名，summary 最后写入。完成验收仍须遵守 P2-1 所述外层条件。
- loader 核对角色、冻结控制、代码、精确 manifest/数组 SHA、记录 ID、形状、mask 和目标时间有效性。

部署闭包未发现缺失：当前 bundle 包含 v5 的全部 `CODE_FILES`、v3 source/processor/time/SQL 及捕获的 helper 源码。生产命令使用部署环境的明确 Python 路径、清理环境及 CUDA 屏蔽；生产测试要求退出 0、132 项、独立 `OK` 行和无 skips。代码文件保持原始字节，checksum 清单按 LF 写入并单独绑定 SHA。

尚有这些测试证据缺口，不能当作已验证：

- v5 fixture 是每父日志一个 DB；首个真实 D0 是四分片。尚无四分片跨边界窗口、重复 timestamp 合并及冲突拒绝的一体测试。
- v5 D0 往返测试替换了 processor、地图与 targets。native 兼容测试分别检查真实查询、processor helper 和 targets，但没有把这些完整组合接入 v5 提取→加载。
- 完整包装链仍在 `synthetic_formal_extract_v5_entry_v1.py:47` 替换 `_parent_worker`，证明的是入口、spawn、门禁和存储链。
- K/训练部分存在源码字符串断言；不能据此认定后续规模化执行已验证。
- 地图 ID 关联代码按同一 lane 对象绑定后排序，未发现现有规则冲突；真实地图适配仍须通过已规定的地图复查。

## 6. 首个 D0 前必须完成的最小动作

**必须修复的代码：无。**

必须落实已有启动条件：取得当次 stat 的 S/M，完成地图复查；生成绑定当前工具/控制 SHA、固定四分片、唯一目录和硬上限的确切请求并获批。验收必须同时检查 exit 0、监督器完整回执、summary、两个 manifest 及产物一致性；失败目录不得进入后续加载授权。

## 7. 只读声明

本轮及部署辅助子会话未改代码、未创建文件、未运行被审代码或测试、未连接服务器、未读真实数据或 mini、未使用 GPU、未安装软件，也未修改任何执行开关。

