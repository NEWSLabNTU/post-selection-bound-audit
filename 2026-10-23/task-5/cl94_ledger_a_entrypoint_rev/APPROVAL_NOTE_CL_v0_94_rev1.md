# APPROVAL NOTE — CL v0.94 本地补充修订（rev1）

- 记录时间：2026-10-31 15:07（Asia/Shanghai），用户消息原文如下，逐字保存。
- 本附言优先于任何提示文本；提示与本附言冲突时以本附言为准。
- 绑定（审查方在设备上核过的 SHA-256）：
  - REPORT.md `c98f4c8b02540fbfa2379f2f867a4ffc8a1123af65686dcb8306e193703a7705`
  - DELIVERY_MANIFEST.sha256 `f03e9bf2694ab83e83a0872a03cc620628c1e9985bb1a1449b9288cd89402c1a`（64/64 一致）
  - LEDGER_ADAPTATION_PLAN_A.md `f4635a893293cdfb0fbe03c7f56cac73501c2cb436404a2542a6e93f83baa2f1`
  - SERVER_TEST_PLAN_CL94_v2.md `c06251b8d2f9708d71489feae95333335a286ff037b7e1175544678d76ca7efe`
  - src/train_entry.py `ca598c029cb14c5bd2b3076a2bce11f48dab0cf0d226a47ecdcb4ec1e2558556`
  - src/entry_env.py `21daf2c3465761a86a580d25d01daa3e435d52b676de423940a89f11457e3658`
  - src/entry_ledger.py `58c539c3e867546754a9df8b245e4adba9ea21b8f19a809fc85728eb65f47021`
  - 原批准附言 APPROVAL_NOTE_CL_v0_94.md `58da581e7525e825fdf64b8c07d75e0a6a604f7193183719cab78fc221ced72a`
  - 原提示 PROMPT_CL_v0_94_ledger_a_entrypoint_revision_local.md `7093ffaf3e0f3a8006baa75ebc27997d2433a99983de26dc296d96635036d75d`
  - 13:38 裁定 RULINGS_2026-10-31_1338_cl94_values.md `2137d1143dedb186b5c4c5f2d783f1b3688e30fdd774a2ce2a676423f6cf3f0b`

## 用户原文（逐字）

CL94 这轮收下为本地实现候选。选 A：旧 HELD 原样保留迁移；dev-v1／B1 不前移，后续实际使用新账本时再绑定新配置。
我已核 64/64 项清单，并读了关键实现。报告 SHA：c98f4c8b02540fbfa2379f2f867a4ffc8a1123af65686dcb8306e193703a7705；清单 SHA：f03e9bf2694ab83e83a0872a03cc620628c1e9985bb1a1449b9288cd89402c1a。
保存后校验、预算后检、完成行及候选资格的顺序已经修好；16 GiB 聚合口径、跨根规则也有落实。真实 Lightning／H5 未测不推翻本地交付，留到服务器测试组验证。
批准 CL v0.94 一次本地补充修订，只合并以下三项，不另拆 CL。
1. 修正 L2，并补带 HELD 的迁移测试。
迁移要求无 ACTIVE、账本服务及写入客户端已停止、无并发写；已有 HELD 不构成必须清除的障碍。
旧 HELD 973eb53b… 的 token、task、root、原阶段、状态、reserved／actual 等字段全部保持不变，继续按原阶段计费。不得为了迁移释放、关闭或删除它。
数据库变更限于增加 autobot_training 预算项及更新必要的当前配置身份，旧预算、预占、产物和历史行不改。这里要求的是逻辑记录逐字段不变，不是迁移后的 SQLite 文件字节不变。保存迁移前绑定和逻辑 diff，测试新配置重开后 HELD 仍计费，失败不留下半套迁移状态。
旧代码、配置和回执保留历史效力；未来 dev 验收／B1 等使用新账本时另出对应运行绑定，不回写历史，也不要求它们先全部完成才允许 D0。D0 仍按此前规则排在 0001 验收正常完成取证之后，或等待异常处置裁定。
2. T1 必须机器停止，不能只靠人工看报告。
这里不能按“披露即可”放过：现代码在版本 conflicts／missing 非空时仍可能成功退出，而成组执行可能据退出码继续 T2，与计划的停止条件冲突。
最小修法：在 T1／stop-after imports 中，计划要求停止的 conflicts、missing 或非预期提前导入出现时，保留报告并返回非零、明确不可继续；不进入预占和训练。补相应反例即可，不改成新的版本兼容性研究。
3. 同一轮补薄型进程外结算入口。
它是运行生命周期工具，不是部署脚本，不必再单独立一个 CL。只封装现有 hold／close_held 接口，显式绑定 token、task、root、PID／start identity；核验身份和接口前提，活进程不得被错误结算为已退出。hold 与 close_held 的条件分别遵守现有语义。
本地测试身份不符、活进程拒绝关闭、退出后结算等必要分支。不得自动接管旧 HELD，不增加自动清理、释放、kill、SSH 或部署功能。服务器上的实际结算操作仍按后续批准范围执行。
接受执行方其余三项选择： --stop-after、显式 logger=none、第四项子预留用于核验记录。九个 .py 的实际处理如实登记即可；四份旧依据仅核 SHA 的事实保留，不为此另开补读任务。
这三项在 cl94 另存修订，旧交付保留，完成本地回归和必要反例后一次交付、停止。D0、T-pack 和正式训练仍未批准；S 类取值集中放进测试申请，不再逐项另起准备任务。CL97 按原授权继续。
请注意：我的想法和裁定不一定对，需要你独立思考和挑战

## 审查方核对（不改变上文，仅供执行方定位）

- [已核] `train_entry.py` 第 401–407 行：`sha_problems` 非空才 `Refused(EXIT_CONFIG)`；`--stop-after imports` 直接返回 `status: stopped_after_imports`，不看 `conflicts` / `missing`。`entry_env.py` 第 110 行 docstring 写明 conflicts / missing「reported whole」。用户第 2 项所述缺口属实。
- [已核] `entry_ledger.py` 第 5–6 行：close_held 在进程外、证明退出之后运行；第 195–203 行 `_start_ticks` 取 `/proc/<pid>/stat` 第 22 字段，`/proc` 不存在时返回 None。
- [已核] LEDGER_ADAPTATION_PLAN_A 第 71 行：实际 > 预占时 hold / close_held 被拒（已知缺口，`extend` 需另裁定）；第 88 行 L2 原前提「无 ACTIVE / HELD」即本次修正对象。
