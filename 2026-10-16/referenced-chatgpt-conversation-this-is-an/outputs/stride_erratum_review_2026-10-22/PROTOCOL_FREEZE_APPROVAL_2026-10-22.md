# Protocol freeze批准记录

批准时间：2026-10-22 10:34:21 +08:00  
批准结论：`APPROVE FOR FREEZE`  
冻结阶段：`APPROVED_AND_FROZEN_PRE_DB`

## 冻结对象

- 来源候选：`TRAINING_STRIDE_AND_BUDGET_ERRATUM_V1_CANDIDATE.md`
- 来源候选SHA256：`d11eaf48f9970bf0fb9c77e2770c69187b9e77af192135cb269d507851faa3c1`
- 不可变冻结副本：`TRAINING_STRIDE_AND_BUDGET_ERRATUM_V1_FROZEN_2026-10-22.md`
- 冻结副本SHA256：`138a626edde77f2e6b03b4142a4855f3bc0d0f9b933e533defe25640e98b44af`

## 批准依据

用户确认先前blocker均已闭合，包括：

- shard上界只接受`SCHEMA_PROOF`或`WRITER_HARD_LIMIT`，经验统计不得冒充上界；
- pilot层覆盖在任何转换前验证，Gate C后再按正计费`(layer, component)`复核；
- Cap500身份验收、跨stride一致性、Gate F、禁止跨层fallback、全量精确计数、机械选择`s*`和实际超限只STOP的逻辑成立。

保留并接受的非blocker风险：15-recording observed-max可能在小样本层高估真实单位成本，使`s*`偏粗并降低训练数据效率；不得根据后续结果事后修改本版本。

## 授权边界

本批准只冻结协议。它不授权打开DB、运行转换、生成pilot、构建缓存、启动训练或访问confirmation/sealed数据。

下一阶段顺序固定为：

1. 验证冻结副本及依赖哈希；
2. pilot分层覆盖预检；
3. Gate F只读writer/config/schema审计；
4. 停止并提交审计报告；
5. 只有另行批准后才可启动任何转换或pilot。

预算参考测试35项、stride/Cap500参考测试16项只作为规则实现一致性的附加证据，不替代真实Gate F。
