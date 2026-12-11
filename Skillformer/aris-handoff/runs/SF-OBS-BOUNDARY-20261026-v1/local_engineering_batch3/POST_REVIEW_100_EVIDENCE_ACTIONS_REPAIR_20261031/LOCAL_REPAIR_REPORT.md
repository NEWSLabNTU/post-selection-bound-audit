# 复审 100 本地修复报告

状态：`IMPLEMENTED_AND_LOCALLY_TESTED / NOT_SELF_REVIEWED / PENDING_CROSS_FAMILY_REVIEW`

本轮只做本地实现、合成测试、记录更新和按键 policy 绑定刷新。没有连接服务器，没有读取真实数据或 mini，没有运行 GPU，也没有对真实 policy 执行 gate 的 open/close/record-result/approve-retry 测试。

## 1. 问题到修复的映射

| 复审 100 项 | 修复 | 主要证据 |
|---|---|---|
| P1-1 output-root 已存在 | `map_recheck_execute_v2.sh` 改为未预创建的 `$RUN/visible_output`；报告仍写 `$RUN/report.json`；记录三类文件实际大小；要求 `final_output_bytes=0` | WSL E2E PASS；真实 supervisor v4；最终 0 B visible output |
| P2-1 20 分钟窗口不足 | gate v5 与 runner v2 对 map 硬编码 35 分钟；stat/readback 保持 20 | 34 分钟拒绝、35 分钟通过；policy-copy 工作流 PASS |
| P2-2 无结果登记 | gate v5 增加 `record-result` 和 `approve-retry`；实现未登记阻断、stat PASS 防重开、FAILED/retry 状态机 | gate 9/9；真实 policy 副本 10 项 PASS；E2E 实际登记结果 |
| P3-1 command substitution 吞 `set -e` | 顶层 `read_pressure PREFLIGHT > "$RUN/preflight.txt"` | 新脚本 bash -n；E2E 运行函数 |
| P3-2 runner 状态误导 | finalize、map summary、readback 解析前写 pending-local-validation 状态 | runner v2 单元测试与代码审计 |
| P3-3 stat 目录无编号 | prepare/finalize v2 和 runner v2 统一使用 upload attempt 编号目录 | 代码审计与 diff；未服务器运行 |
| P3-4 review SHA open 仅格式校验 | 按复审意见仅披露：open 仍由批准原文绑定；`record-result` 必须读取并核验回复文件 SHA | `PARAMETER_AUDIT_V2.md` |

旧 gate v4、runner v1、旧脚本/请求文档与所有失败测试证据均保留；新版本没有覆盖旧文件。driver v3、worker v2、监督器、地图工具均未修改。

## 2. 测试结论

- WSL 地图执行端到端：PASS。测试副本只替换 `WORK` 和 `TOOL_SHA`，反向重建与生产脚本逐字节相同；真实 supervisor v4 和真实包装链被执行。
- 真实 map tool v4 + 合成 SQLite/GPKG：5/5 PASS。它与 byte-faithful 主链分开运行，报告没有把两者混称为一次真实链路验证。
- 真实 policy 的逐字节副本：10 项状态机检查 PASS；真实 policy 未被 gate 测试修改。
- gate v5：9/9 PASS；runner v2：6/6 PASS；Python AST：8 文件 PASS；新 shell：3/3 `bash -n` PASS。
- 所有非成功尝试原样保留，未静默覆盖；完整列表见 `TEST_SUMMARY.json`。

## 3. policy 绑定刷新

只对真实 policy 的 `post_review_099_scaleout_evidence_actions_20261031` 条目作按键更新，没有运行 gate：

- before SHA-256：`e43d8ca08ff9a1cee0099f183b3abb8f98cde4fd63757130a74c9a52b8c84db7`
- after SHA-256：`4ebbf78e3620c3cfcc7754bb8cbf789d08fca62d984e963a0feccb54c04a19e2`
- 其他 46 个条目相等；非目标聚合前后均为 `f1be3f478ba20eca4b63cbd2fb598855fc775fe1480c33680019e76c8fdeec97`
- 目标值外原始字节不变；目标条目全部 21 个授权开关为 false，`execution_forbidden=true`
- 审计：`POLICY_BINDING_REFRESH_ATTEMPT1/POLICY_BINDING_REFRESH_AUDIT_V2.json`

## 4. 当前边界与下一步

三份执行请求仍是 `UNAPPROVED / PENDING_CROSS_FAMILY_REVIEW`。本轮没有验证 SSH/SCP、服务器目录、真实 DB/GPKG、服务器资源读数或真实地图复查。不得据此批准或执行任何服务器动作。

下一步仅为 Claude cross-family 复审本轮 diff、测试与参数审计；本报告不是自审结论。
