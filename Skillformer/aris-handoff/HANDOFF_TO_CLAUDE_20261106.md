# SkillFormer 交回 Claude — 2026-11-06

合同：`SF-OBS-BOUNDARY-20261026-v1`  
交接性质：Claude 额度不足期间由 Codex 继续执行的工程主线总结；不是合同修订、科学结论、K 冻结、A4/训练授权或 B 解锁。  
权威流水账：`aris-handoff/refine-logs/EXPERIMENT_TRACKER.md`。本文件只做导航和状态压缩；如有冲突，以原始证据、tracker、policy 和用户原文为准。

## 1. 当前一页状态

- D0/V0/A 工程提取与回执集合已闭合：D0 `174/174`、V0 `133/133`、A `45/45`，合计 `352/352` 个父日志工程验收完成。
- 读取二已完成，终态为 `COMPARISON_REQUIRES_USER`：D0/V0 共 307 个父日志、167,476 行；两种时间规则有 28,770 个差异（17.1786%），其中 28,209 个仅原因不同，561 个 eligibility 不同（D0 265、V0 296）。A 只使用 input-only 排除诊断；没有读 B、targets、DB、地图或未授权数组。
- 用户已批准的有界夹逼敏感性检查已完成。注册 proxy 与 complete input-only 两条路径在 E/M/N 三层选择完全一致：
  - `K_E=4`
  - `K_M=2`
  - `K_N=2`
  - `n_min=30`
  - 三层均使用已注册退路 `NO_PASSING_CANDIDATE_MINIMUM_FALLBACK`；不能表述为“所有父 cell 都稳定”。
- K 最终工程终态为 `K_BRACKET_SENSITIVITY_GO_REQUIRES_USER`；`actual_K_frozen=false`。因此目前唯一应向用户请求的科学决定是明确冻结 K，不能由执行者代签。
- A4 工具链已通过此前跨模型复审，但“K 已冻结”这一门禁仍未满足；A4 未启动。
- 没有启动训练，没有使用 GPU，没有接触 B，没有修改合同、预注册或注册 K 规则。
- 当前真实 policy SHA-256：`410f388609a6557993f320acbb0a1ecc6db1908c42f404f2e9e238bc8c72cf7e`。全部授权开关为 false，`execution_forbidden=true`。
- `read2-final-20261105-hold` 仍为 ACTIVE、尚未释放。后续协调时需由用户明确决定何时释放。

## 2. Claude 无额度期间完成了什么

### 2.1 完成 V0 全量与历史缺口

1. `v0b07` 完成剩余 13 个 V0 父日志，13/13 工程验收通过；记录/排除/提取器网格为 `2,971/1,493/4,464`。完整 validator v5 exit 0，policy 收尾全锁。
2. 导入历史首个 D0 `2021.05.14.00.01.18_veh-30` 的只读元数据回执：239 records、10 exclusions；没有打开数值数组。补齐批准上下文后，fresh Claude Opus 5.5 复审 PASS。
3. 处理两个 V0 `FAILED_PRESERVED`：
   - `2021.07.22.17.54.22_veh-17`：新 attempt，972 records + 7 exclusions = 979 grid，工程验收通过；旧失败历史保留。
   - `2021.07.23.00.10.00_veh-47`：经历多次固定 I/O PSI 门禁失败和一次 SSH 关闭。每次均用新的版本/attempt/root，未重试同字节动作、未清理、未放宽门槛；最终 `v0r02i` 工程验收通过。验收器补齐 runtime/plan/ledger/cutoff/worker/request/CUDA/限额绑定后获 fresh Opus PASS。
4. 最终权威账本闭合为 D0 `174/174`、V0 `133/133`、A `45/45`。

### 2.2 完成 B 类本地工具包与正式跨模型复审

Claude 不可用时，fresh Codex/Astra 只作为 same-family provisional；没有用它替代必须的跨模型审查。用户配置 Anthropic API 后，相关包改用 fresh `claude-opus-5-5` 单轮只读复审，记录 reviewer/provider/fresh 状态、输入输出与费用。

- K 选择 B1/B2：第一次 BLOCK，因 canonical 字节等价证据不足；补真实 return-envelope 证据并修复 Python 3.9 本地写证据兼容后 PASS。
- V0 重跑规划工具：第一次 BLOCK，因证据 manifest 不完整；补确定性证据树并如实标注未知 attempt 后 PASS。
- 历史首个 D0 导入：第一次 BLOCK，因缺原始字节/批准上下文；补齐原文件和批准问答时间线后 PASS。
- A4 执行链：PASS；但保持 `K frozen` 未满足，未运行。
- 读取二 catalog：工具复审 PASS；在三处工程缺口闭合后生成并执行真实 352-parent catalog。

### 2.3 完成读取二

1. 真实 catalog 覆盖 352 个父日志，所有回执固定 SHA、无 active attempt，角色仅 D0/V0/A。
2. 最初完整 Claude 封套超过 Anthropic 1M token 限制，未形成推理或结论；随后改为紧凑封套。紧凑包第一次 BLOCK，补固定旧 catalog、工具级 SHA 校验证据及真实 policy 不含 read2 条目的证明后，fresh Opus PASS。
3. 首次 upload 因 SSH timeout 失败，未自动重试或清理；另建远端 root 和版本化重启包，重新复审/批准后成功上传 356/356。
4. 读取二唯一成功 read 得到：
   - D0/V0 307 parents、167,476 rows/rule；
   - 28,770 differences（17.1786%）；
   - 28,209 reason-only；
   - 561 eligibility differences（D0 265、V0 296），方向均为 full-time-rule eligible、lidar proxy ineligible；
   - A 仅 input-only exclusion diagnostics；无 B、DB、targets、feature/map arrays。
5. 因合同/预注册没有“差异显著”的执行者阈值，未擅自裁决。fresh Opus 方法意见建议方案 B：在不改变注册 K 规则、候选、阈值和 seeds 的前提下，做 registered-proxy 与 complete-input-only 的有界夹逼。用户明确批准方案 B，并保留“最终由用户冻结 K”。

### 2.4 完成 K 有界夹逼与真实数值 read

1. 本地实现夹逼链。fresh Codex 初审 BLOCK：invalid-candidate STOP 语义和 17,501 数字来源未固定。修复后：
   - invalid candidate 结构化 STOP；
   - `actual_K_frozen=false`；
   - 固定当前 A input-only 精确数 `17,620`；旧 `17,501` 只保留为历史估算，119 差异不作虚假解释。
   - fresh Opus 复审 PASS。
2. 真实 bundle：D0 174 parents/60,830 records；A 45 parents/17,620 input-only records；合计 219 parents/78,450 records；352-parent missing ego pose 计数为 0。禁止 B/targets/DB/maps。
3. 取得 exact `input_only_K` 授权和新时钟。修复 approval schema/cap 两项执行前问题，fresh Opus limited rereview PASS。
4. 初次 real read 因 400 分钟批准窗口在本地准备阶段被消耗，SSH 前 fail-closed；无服务器连接/数组读取。改为独立 410 分钟 reapplication，经 fresh Opus PASS 后执行。
5. 410 分钟 real read 在远端 reader 早期失败，固定白名单回传 `reader.stderr` 得到：`policy freeze binding differs`；当时 reader 尚未进入数值数组。
6. 根因是同一冻结 SHA 的字段适配不一致：K 授权使用 `input_only_K.control_sha256.freeze`，legacy validator 期待 `role_freeze.sha256`。版本化 v7/v2/v4 只构造 validation-only projection；原授权字节、数据角色、阈值和 K 规则均未改变。
7. 持续授权范围内共进行了三次 fresh Opus 5.5 只读复审，均 PASS/0 blocking：
   - readback：回复 SHA `eeeb8328…8f97`，费用 US$0.436664；
   - operational fix：回复 SHA `59d22d2c…2490c`，费用 US$1.205168；
   - final read：回复 SHA `62c8206d…82cd`，费用 US$1.033580；
   - 合计 US$2.675412；获准上限内仍有一次调用未使用。
8. 新远端 root 上传 262/262 回读 SHA 一致；最终数值 read exit 0：
   - report size 23,555,115 B；report SHA `2a4b3762…695ba`；stderr 0 B；
   - registered proxy 与 complete input-only 在 E/M/N 均选 `(4,2,2)`；
   - `first_divergent_or_invalid_level=null`；
   - 三层均为 `NO_PASSING_CANDIDATE_MINIMUM_FALLBACK`；
   - `A_future_read=false`、`B_access=false`、`registered_K_rule_unchanged=true`；
   - `actual_K_frozen=false`、`all_parents_stable_claimed=false`。

## 3. 采用的执行方法与不变量

- 每个服务器动作均采用 `policy init/open -> runner 一次 -> close -> 读取证据 -> record-result`；runner 返回后先 close，再解读证据。
- request、plan、工具、review response 均以完整 SHA 绑定；SSH 使用 `shell=False` 和原始字节脚本输入。
- load/memory/I/O PSI、地址空间、文件大小、读盘和输出门槛没有放宽。门禁不满足就等待到有界上限或 fail-closed。
- 不自动重试、不自动清理、不自动重连；失败需要新的用户批准、新 attempt，必要时新版本和新远端 root。所有负面结果、旧文件和失败证据保留。
- Claude 无额度时 same-family reviewer 只标 provisional；需要 cross-family 的工具在 Anthropic API 可用后由 fresh Claude Opus 5.5 正式复审。
- 没有因为 reviewer 分数或工程 GO 改合同、预注册、数据角色、K 规则或主张。

## 4. 当前权威证据

- 最终 K 工程报告：
  `aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261106_K_BRACKET_REAL_EXEC_PREP_V1/K_BRACKET_OPERATIONAL_FIX_V1/REAL_EXECUTION_V1/K_BRACKET_FINAL_READ_ENGINEERING_REPORT_V1.md`
  
  SHA-256 `ee54e19468bb16ae479a9accbc71992cb21d4d83b718dec6c7451af33bc059a2`
- 最终 K report 数值产物 SHA-256：`2a4b3762…695ba`（23,555,115 B；完整值见上述工程报告和 policy 证据）。
- 当前 policy：`aris-handoff/config/execution_policy.json`
  
  SHA-256 `410f388609a6557993f320acbb0a1ecc6db1908c42f404f2e9e238bc8c72cf7e`
- 当前 tracker：`aris-handoff/refine-logs/EXPERIMENT_TRACKER.md`
  
  本交接生成前 SHA-256 `43b42773acafe38f807613891a2dc47cb638dff318db2ab6c613606facb07d4b`
- policy 关键条目：
  - `k_bracket_real_v2_upload`: PASS、attempts 1、全锁；
  - `k_bracket_real_v2_read`: `K_BRACKET_SENSITIVITY_GO_REQUIRES_USER`、attempts 1、全锁；
  - `k_read2_fv2br`: `COMPARISON_REQUIRES_USER`、attempts 1、全锁。

## 5. Claude 接手后的严格下一步

1. **先等用户明确冻结 K。** 推荐使用不含歧义的原话：

   > 我明确冻结 K 为 K_E=4、K_M=2、K_N=2；接受注册退路理由 NO_PASSING_CANDIDATE_MINIMUM_FALLBACK。

2. 收到上述明确决定后，才可版本化生成 K freeze artifact，并把用户原文、最终 report、复审回复和 policy/plan/tool SHA 绑定进 freeze evidence。不能把当前 GO 自动写成 FROZEN。
3. 然后检查 A4 的 codec-1 复用五项条件，并确认其中“K 已冻结”由新 freeze artifact 满足。A4 仍需自己的当前 policy、时钟、用户服务器动作批准和复审；不要因已有工具 PASS 自动执行。
4. 正式训练仍不是下一条自动命令。训练前仍需 S6/A4 输出所决定的 U、预算和 grid/codec-2 fallback 完整冻结，GPU 空闲/共存策略、独立训练授权、唯一输出目录和验证器，以及用户明确的服务器/GPU 批准。
5. `read2-final-20261105-hold` 的释放必须单独和用户确认；不要在 K freeze 之外代替用户释放。

## 6. 明确禁止的误读

- `K_BRACKET_SENSITIVITY_GO_REQUIRES_USER` 不等于 K 已冻结，也不等于训练获批。
- `(4,2,2)` 来自已注册 minimum-fallback；不是“所有 cell 稳定”的证据。
- 352/352 是工程提取与回执完成，不是科学结果，也不解锁 B。
- 读取二与夹逼没有改变注册 K 规则；它们只处理已披露的时间规则敏感性。
- 当前没有正式训练在运行，也没有 GPU 动作在运行或被本文件授权。
