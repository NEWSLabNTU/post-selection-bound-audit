# EXPERIMENT_TRACKER

合同：SF-OBS-BOUNDARY-20261026-v1。更新时间：2026-10-26。

状态含义：`DOCUMENTED` 仅文档已完成；`NOT_STARTED` 尚未实施；`PRECONDITION_BLOCKED` 前提缺失；`RUNNING` 有真实任务；`FAILED` 有真实失败；`VERIFIED` 产物通过检查。claim verdict 另列，不能用正结果替代完成条件。

| 项目 | 依赖 | 状态 | 现有证据 / 下一项 |
|---|---|---|---|
| 合同转换 | 原 ResearchStudio 提案 | DOCUMENTED | core 冻结；数值参数待测试前登记 |
| ARIS 静态审计 | 固定提交 | DOCUMENTED | 原始上游 F01/F02 与其余风险保留在审计报告 |
| ARIS queue 项目本地加固 | 用户允许安装并开始下一步 | VERIFIED | F01/F02 本地修复；22 项聚焦测试、49 项相关回归及 selftest02 通过；生产仍关闭 |
| 本地工程只读盘点 | 用户提供路径 | DOCUMENTED | 内层工程、dirty 状态、数据和权重已识别 |
| mini 初始运行检查 | 用户补充本机 pilot 授权 | VERIFIED | 32 条记录、17 个父日志、冻结 VAE 推理/latent 梯度检查通过；非 S1–S9 结果 |
| ARIS 安装后 mini 预检 | queue 自检通过 | VERIFIED | 同一固定前 32 条，8.27 秒；`confirmation_eligible=false`，未增加正式证据 |
| P0 本机证据冻结 | 用户继续授权 P0 | VERIFIED | 2089 项 source snapshot、19 项资产、环境、历史接触和预算账本通过检查 |
| P0 实验室入口与登记数据边界 | 本机冻结、用户提供服务器事实 | VERIFIED_WITH_LIMITS | SSH 入口、1×RTX 5090、6,887 DB/710 recording allowlist 与 split 登记哈希/路径/大小通过核验；无显式写或解压命令，偶发文件系统效应未测量 |
| P0 候选角色容量提案 | 数据边界、历史排除交叉 | DOCUMENTED | 推荐 train-side 356 recording/94 vehicle-day，V0 候选 133/36；只是提案，未冻结角色 |
| P0 schema-only DB 预检 | 候选路径、登记哈希、跨项目门禁 | VERIFIED_WITH_LIMITS | 用户明确批准后只执行一次，4.4 秒、退出码 0；12 个普通表，registration/role 校验通过。DB inode/size/mtime/ctime 未变、无 sidecar；DB atime 因 relatime 更新一次，CSV atime 未变；后续服务器动作重新上锁 |
| P0 来源/环境/预算 | 本机及登记子集冻结、四角色/资产/预算核验 | PRECONDITION_BLOCKED | 100 条全角色排除和 17 条额外 B 排除均位于 train pool；四角色、旧资产 provenance、正式预算仍缺失；GPU 探测时忙 |
| S1 四角色与记录 | P0 | NOT_STARTED | 全角色候选上限 610、未观察 B 上限 593；尚无冻结的 D0/V0/A/B 清单 |
| S2 观测/嵌套 cell | S1 | NOT_STARTED | 拟模块未找到 |
| S3 a/b/s/u | S2、合格 codec | NOT_STARTED | 无新动作产物 |
| S4 p/v/native solver | S2、合格 codec | NOT_STARTED | 无数值收敛或吞吐结果 |
| S6 q×head 训练 | S2、预算、D0/V0 | NOT_STARTED | 旧 checkpoint 不能充当该对照结果 |
| G1 B 开启前冻结 | S1–S4、S6 选择、统计方案 | NOT_STARTED | preregistration 尚有 null |
| S5 B cell 评分 | G1 | NOT_STARTED | 没有本线 B 评分 |
| S7 native 配对投影 | G1、S4、S6 | NOT_STARTED | 没有本线配对结果 |
| S8 统计汇总 | S5、S7、S6 | NOT_STARTED | 无主结果 |
| S9 C1/C2 判定 | S8 | NOT_STARTED | 两主张目前均未经检验 |

生产 job 表在 P0 后按实际网格展开，每行至少含：run_id、protocol_version、q、head、seed、codec_id、trial、依赖、数据清单、有效配置、命令、环境、资源上限、起止时间、退出码、产物、完整性检查、失败原因。不得填入虚构 job、耗时或结果。

实际 smoke run：`run_20261026_smoke01`，退出码 0，9.02 秒，见 `../pilot/run_20261026_smoke01/report.json` 与 exposure_ledger.json。它未训练 native head，未构造六动作/四角色、未运行 S4 多起点投影，也未验证三种观测擦除；因此这些条目保持 NOT_STARTED。

ARIS queue 工程自检：`run_20261026_queue_selftest01` 因 WSL `/run/screen` 权限失败且安全退出；修复为私有 socket 后，`run_20261026_queue_selftest02` 命令/validator 均退出 0、状态 completed、无残留进程。安装后 mini 预检 `run_20261026_aris_preflight01` 对同一固定前 32 条再次通过，8.27 秒；该重复预检不把这些数据恢复成未观察数据，也不改变任何 S1–S9 状态。详见 `../audit/ARIS_QUEUE_HARDENING_20261026.md`。

P0 本机冻结见 `../runs/SF-OBS-BOUNDARY-20261026-v1/preflight/`：HEAD 与实际 dirty 内容分别绑定，mini 文件名身份仅标为未验证候选；历史 100 父日志禁用于全部四角色，pilot 17 父日志禁作未观察 B，已反序列化 cache 整体不得包装成未观察 B。P0 overall 保持 PRECONDITION_BLOCKED，原因见 `P0_GAP_REPORT.md`。

实验室只读核验同见该 `preflight/`：既有提取集与登记 allowlist 精确一致，confirmation/sealed20 零交叉；100+17 个已知历史暴露都落在原 train pool，不能直接沿用该 pool 开跑。RTX 5090 探测时被其它进程占用，且正式预算未登记。ARIS 下一动作锁定为本地候选容量与四角色分配提案，不允许新增解压、服务器写入、部署或 GPU 作业。

用户再次明确跨项目零干扰：任何服务器 DB/schema 打开、cache-capable nuPlan/map 初始化、环境安装、数据复制/移动/解压、部署、后台进程、重 I/O 或 GPU 作业都必须事前单独说明并取得同意，不能先斩后奏。当前仅允许本地审查与规划。

fresh same-family reviewer 对远端探针给出 `NO-GO for reuse / GO-WITH-NITS for local-only planning`。六份已执行源码已按字节与 SHA256 归档到 `../audit/executed-probes/20261026/`，原工具入口立即失败；未来替代探针必须另写、限界、复审并事前获批。

替代的 `lab_schema_only_probe_v2.py` 在 11 项本地测试和 fresh same-family provisional `GO-WITH-NITS` 后，由用户明确批准执行一次。结果为 12 个普通表、schema hash `592a7ce21897a837d3c3b70bd61e37c4c80278f260a1c3ccd53d30d1c3613832`，精确成员属于 `development_v2_full` 且不属于 confirmation/sealed20。立即复查确认 DB inode/size/mtime/ctime 不变、CSV atime 不变、无 journal/WAL/SHM；DB atime 在 `relatime` 下更新一次，page-cache 接触无事前基线不能精确归因。没有执行 cache drop，以免反向干扰另一主线。后续服务器动作重新需要单独批准，本线回到本地实现。

