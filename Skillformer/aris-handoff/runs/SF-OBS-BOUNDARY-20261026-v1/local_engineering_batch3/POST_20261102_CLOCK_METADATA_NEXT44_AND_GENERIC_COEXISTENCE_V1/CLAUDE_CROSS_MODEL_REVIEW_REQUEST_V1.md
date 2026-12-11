# Claude cross-family 复审请求：通用共存门禁 v1

请做一次**只读、限定范围、cross-family** 复审。不要改文件，不要连接服务器，不要读取
真实数据/mini/数组，不要使用 GPU，不要修改真实 `execution_policy.json`。请在回复中写明：
审查者身份、模型家族、会话是否 fresh、实际读取/运行了什么，以及总体 `PASS` 或 `BLOCK`。

## 固定输入

review manifest：

`aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261102_CLOCK_METADATA_NEXT44_AND_GENERIC_COEXISTENCE_V1/REVIEW_MANIFEST_V1.json`

SHA-256：`2280de456a8482ac409ed592f73fa57e05425dfbac8cc789cf865ef97a2661ee`

先逐项核对 manifest 内 SHA。主要复审范围是 manifest 的 `new_files`；
`tier1_context` 只作已完成的本地准备背景，不需要把它们误判为服务器授权。

## 用户要求与判定重点

用户要求把三类二级门禁的另一主线共存证据从 T7 专用值改为通用形式，旧版本不改：

1. 批次 gate v10；
2. 可复用时钟 gate v5（因 runner 会在 SSH 前复核，连同 runner v6、preparer v3）；
3. 历史首个 D0 元数据 gate v3（连同 runner v4）。

当 `other_mainline_server_action_running_user_confirmed=true` 时，批准必须绑定一个绝对路径
普通 JSON 决定文件及其 SHA。决定文件含另一主线作业名、用户共存决定原文、另一主线回复
SHA；批准逐字重复三项，门禁须核对决定文件 SHA、schema/精确键集及三项一致。当 running
为 false 时，决定路径、决定 SHA 和三项重复值必须全部为 JSON null。旧门槛、开关集合、
状态机、超时、读取/写入范围、无重试规则均不得放宽。

请重点判断：

- helper 是否 fail-closed，是否拒绝 symlink、缺失/过大/坏 UTF-8/坏 schema/坏 SHA 和三项
  不一致；false 路径是否严格要求五项 null；
- 三个 gate 是否只替换共存批准 schema/校验，并继续固定允许开启的开关、原状态机和原
  门槛；旧版本是否逐字保留；
- 时钟与元数据的新 runner 是否只为新 gate/request/record 绑定和 SSH 前相同共存校验，
  没有改变远端动作、资源阈值、超时、读取边界或重试规则；
- request/init/preparer 的路径和 SHA 是否互相一致，能否在未来另行批准时使用；当前真实
  policy 没有被初始化；
- `test_generic_coexistence_gates_v1.py` 是否确实使用真实 gate/runner，policy 副本，只在
  最终 SSH `Popen` 创建边界替换调用；12 项正负例是否足以证明作业名、用户原文、回复
  SHA、决定文件 SHA 与 false/null 规则；历史失败证据是否被保留且未冒充 PASS；
- 是否存在批准者可以选择任意开关、绕过固定 SHA、复用旧证据或越过一次性记录目录的
  路径。

## 回复格式

请按批次 / 时钟 / 首个 D0 元数据三条链分别给出结论，再给总体 `PASS` 或 `BLOCK`。
blocking 问题请给文件、位置、最小复现和最小修复要求；non-blocking 单列，不混入当前修复
门槛。若总体 BLOCK，用户已授权 Codex 对二级工具直接修一轮再交回 Claude；重审仍 BLOCK
才停下询问用户。

这次复审不授权服务器动作，也不审 K、A4、训练、角色定义、合同或预注册。
