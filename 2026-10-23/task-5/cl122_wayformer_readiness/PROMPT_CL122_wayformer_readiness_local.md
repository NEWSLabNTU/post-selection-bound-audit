# CL122：Wayformer 准备度盘点与最快路径（本地只读分析）

## 目的
Wayformer 是已登记的第二个预测模型（重复验证）。AutoBot 正在推进多服务器训练（CL117 移植进行中），Wayformer 却还没有训练 H5、入口也只支持 AutoBot。本任务在本地把 Wayformer 从现在到"可以开训"的全部前置条件盘点清楚，并给出最快的可行路径和需要用户裁定的事项。**只读分析、只写本目录，不连任何服务器，不运行任何训练或数据处理。**

## 自动执行
用户已睡觉。整个任务一次做完，不要提问、不要中途停下等待。遇到不确定的地方，在报告里标明"待核"并给出依据与可选做法，然后继续。

## 只读输入（按需查找，只读不改；找不到就在报告中写"未找到"，不要猜）
- 冻结协议与数据边界：`D:\Codex\NewsLab RTX5090\冻结实验协议与数据边界\`
- 数据集记录：`D:\Codex\NewsLab RTX5090\数据集\`（split v2 等）
- 研究框架：`D:\Codex\2026-10-23\task-5\plan_2026-10-31_first_training\RESEARCH_CLAIM_FRAMEWORK_v1.md` 及该目录其他登记文件
- H5 合同与 Wayformer 相关：`D:\Codex\2026-10-23\task-5\cl61_h5_contract\`（含 `stage1r2\STAGE1R2_REPORT.md`）、`cl74_contract_revision\`
- Wayformer 读取/模型配置样本：`D:\Codex\2026-10-23\task-5\real_candidate_v0_6\comparison\wayformer_model_config.json`、`wayformer_read_config.json`（以及同名的其他候选目录）
- AutoBot 正式入口（只支持 AutoBot 的 route）：`D:\Codex\2026-10-23\task-5\cl98_server_test_d0_tools\cl99_formal\rev10\src\`（13 个文件，与 seed 1 正式运行的入口 SHA 一致）
- AutoBot H5 的构建历史（用于估算 Wayformer H5 的工作量与时间）：`cl63_serial_driver\`、`cl75_driver_v4\`、`cl83_driver_v4_1\`、`cl88_c2r_tools\`、`cl104_repack\` 等目录中的报告与回执
- 多服务器现状：`cl114_new_servers_survey\REPORT_CL114.md`、`cl115_port_prep\REPORT_CL115.md`、`cl118_transfer_243_to_139\PROMPT_CL118_transfer_243_to_139.md`、`cl119_readbench\REPORT_CL119.md`、`cl121_trainspeed_241\REPORT_CL121.md`
- 若本机能找到 UniTraj 源码副本（例如搜索 `wayformer.py`、`unitraj\models\wayformer`），读取 Wayformer 模型与数据集代码，确认其 import 链是否会碰到 natten 等缺失依赖（与 AutoBot 的 route 方式对照）。找不到就写"源码未在本机找到，需在 241 沙盒或服务器只读核对"。

## 交付（只写在 `D:\Codex\2026-10-23\task-5\cl122_wayformer_readiness\`）
`WAYFORMER_READINESS.md`，按以下结构：
1. **已登记的要求**：Wayformer 在研究中的角色、K=31、种子安排、H5 预算（协议中的上限）、训练配置项哪些已冻结哪些待定。每条给出处（文件 + 行号）。
2. **现有与缺失清单**（表格）：训练 H5（Wayformer 没有，需从 ScenarioNet 场景构建）、dev H5、入口 route（rev10 只支持 AutoBot）、依赖（natten 等）、显存（10/17 实测训练峰值约 26.6 GB，需基本独占一张 32 GB 卡）、每样本缓存约 1.5 MB、数据顺序方案（顺序 A 是否同样适用）、本地预算模式（随 CL117 rev11）。每项标"已有 / 缺失 / 待核"，并给出处。
3. **构建 Wayformer 训练 H5 的路径比较**：至少比较 (a) 在 243 上构建（磁盘与 seed 1 争用的影响）、(b) 把 ScenarioNet 训练与 dev 场景拷到 139 后在 139 上构建、(c) 其他你从材料中发现的可行做法。对每条给出：需要搬运的数据量（从现有记录中取实测字节，没有就写待核）、构建的 CPU/磁盘工作量估计（用 AutoBot H5 构建的实测耗时按样本数和字节数换算，明确标为估计并写出换算方式）、对 seed 1 和 CL118 的影响、风险、需要的新工具或审批。
4. **入口改造需求**：在 rev11（AutoBot）基础上支持 Wayformer 需要改哪些地方（route、配置、K、显存与 batch、身份清单），列出改动点与需要的测试；不要实际修改代码。
5. **建议的最快关键路径**：按天给出从现在到 Wayformer seed 1 开训的步骤序列与依赖关系，标出可与 AutoBot 工作并行的部分。所有时间都标为估计。
6. **需要用户裁定的事项清单**：每项给出选项、各自代价、你的倾向（标明是倾向）。

另交 `SHA256SUMS_CL122.txt`（覆盖交付文件）。

## 禁止
任何 SSH 或服务器操作；修改任何已有目录中的文件；运行训练、数据转换或 H5 构建；安装软件包；在报告中把估计写成事实。

批准语句：「批准 CL122：Wayformer 准备度盘点（本地只读）」
