# CL v1.00 F3 本地开发报告

状态：STOPPED（依赖接口与任务要求不一致；未完成实现）。日期：2026-11-03。

## SHA 核对

- 首个操作为核对指定提示文件，完整 SHA-256 为 `a52523be540b22494c29f4658905cc3526bbfbbf9937dd3bc2e5304f2dc6d5e7`，与用户给定值完全一致。
- 第 1 节五个带 SHA 前缀的依据文件均匹配；对应 cl80 测试的完整 SHA 也已登记。
- 本机找到并核对两个只读依赖，均匹配指定前缀：
  - `D:\Codex\2026-10-23\task-2\task_A_staging\code\eligibility_v1_0_1.py`：`0de573016638ddb4315b7961d1611565926fba933c0290946f9846e9f2727945`。
  - `D:\Codex\2026-10-28\task\cl69_1_transfer_stage\stat_inference.py`：`f102a34b8bc02e156a229cf4bc926c5401947efbba14ce254ff9701d061a89df`。
- 完整依据 SHA 见 `FINAL_SHA_CL_v1_00.txt`。

## 停止问题及证据

提示文件第 0 节第 4 条（第 9 行）要求上游代码与本文不一致时停止；第 2.3 节要求调用现有日级配对 bootstrap，使用 95% 上界，接口不合用即停。

SHA 匹配的 `stat_inference.py` 实际提供按 city 分层的比率统计量 studentized bootstrap，不能直接提供本任务所需的日级配对差值 95% 区间：

1. `D:\Codex\2026-10-28\task\cl69_1_transfer_stage\stat_inference.py:152–174`：`ratio_and_se` 将日级 D 均值除以 B 均值，`theta = numerator / denominator`（第 164 行），并非直接计算配对差值均值。
2. 同文件第 177–200 行：`analyze_effect` 输入必须提供 `city`、`vehicle_day`、`B`、`D`，按 city 建组；函数参数没有置信水平或分位数选项。
3. 同文件第 27 行：`BONFERRONI_TAIL_QUANTILE = 0.9875`；第 252–260 行用该固定分位数计算绝对 bootstrap-t 临界值和区间。它不是本任务指定的普通 95% 区间接口。
4. 同文件第 266–312 行：`analyze_family` 面向固定模型与 S0/Bstar 比较族，仍调用上述 `analyze_effect`，没有另一条适用的 F3 日级配对流程。
5. `D:\Codex\2026-10-23\task-5\cl80_local_prep\ego_scorer.py:187–190` 的 `day_rows` 仅生成 `vehicle_day` 和 `D`；该草稿第 25–26 行也明确 bootstrap 尚未运行，不能证明接口已经闭合。

因此停止。未自行指定 B 或 city 的适配语义，未改全局分位数，未重写 bootstrap，也未替换依赖。尚待明确可用于 F3 的既有 bootstrap 接口及 95% 区间口径。

## 相对 cl80 草稿的改动

- `reference_predictors.py`：未改动，未创建 cl100 版本。
- `ego_scorer.py`：未改动，未创建 cl100 版本。
- 对应测试：未改动，未创建 cl100 两个测试文件。
- 仅创建本停止报告和 SHA 清单，均为第 3 节允许的文件；未创建占位实现或占位测试。

## 坐标系与名单核验状态

- 已定位仓库内 UniTraj 本地源码，但依赖接口核对触发停止，未完成坐标系与米制单位的证据链，未形成坐标系结论。
- 登记名单的 `vehicle_id`、`date` 来源尚未完成核验；未推断或补造字段。
- 不声称已完成这两项前置核验，也不声称六文件实现已交付。

## 测试结果与边界

- 新写测试：0；运行测试：0。第 5 节的 15 条测试均未执行，不报告为通过。
- 只读检查本地代码、文档和文件 SHA；未连接服务器，未读取真实数据或真实 H5，未运行模型，未做 bootstrap 生产计算。
- 未改依赖、训练入口 rev9/rev10 或任何已有代码；停止后仅整理本报告与 SHA 证据。
