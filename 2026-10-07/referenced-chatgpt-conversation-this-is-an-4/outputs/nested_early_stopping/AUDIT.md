# Inner-validation 前端隔离审计

2026-10-09。Selector本身可完全使用CPU；无需重新运行SF/WF下游predictor或重算exact gains。

## 已确认的inner-CV问题

原outer-train80包含4个20-scene cross-fit组。inner-val所属组的旧donor训练于另外60scenes，因此该组自身feature来源满足heldout条件。但是，若直接把其余60scenes的旧feature用于inner-selector训练，这些feature的donor训练域包含当前20个inner-val scenes，形成上游间接泄漏。

严格执行必须重建inner-train特征。每个outer fold训练6个motion donor：每个donor排除两个20-scene组，只在剩余40scenes训练。对一个inner split，train60的三个组分别使用“同时排除inner-val组和自身组”的donor；inner-val20使用训练于完整inner-train60的parent donor。共30个新40-scene donors，SF/WF按token共用预测，保留原184D family和CV fallback。所有donor使用原motion架构、loss、optimizer及内部train-only stopping规则，完成后冻结。

## 新发现的历史provenance缺口

| Outer fold | V2 motion_inner模型/metadata | 一个缓存scene的CPU donor重放误差（future16最大绝对差） | 判断 |
|---|---:|---:|---|
| 0 | 4/4 | 3.8e-6 | 样例来源一致；还需全量audit |
| 1 | 4/4 | 1.5e-5 | 样例来源一致；还需全量audit |
| 2 | 4/4 | 3.8e-6 | 样例来源一致；还需全量audit |
| 3 | 0/0 | 已知V1/V2候选donor无法复现 | 不能认证原feature donor训练域 |
| 4 | 0/0 | 已知V1/V2候选donor无法复现 | 不能认证原feature donor训练域 |

原stage审计核验了split和feature hashes，但没有覆盖fold3/4实际motion donor来源。这是provenance不足，并非已证明原outer-test泄漏；旧实验数值仍是对旧缓存的实际结果，不能把hash复现等同于完整nested隔离认证。

## 可执行修复方案

1. 保留全部旧缓存/报告，不覆盖。
2. 若能提供fold3/4实际donor checkpoint和训练记录，先核验并复用，保持原80-scene refit feature值。
3. 若原donor不可恢复，按原已声明V2 motion架构与训练规则重建fold3/4的8个60-scene donors及2个80-scene final donors，并重新生成这两折的outer feature。同一套新feature必须对early-stopping、fixed100、fixed1000三个controls对称使用，不能与旧数值混称纯step对比。
4. 每outer fold×backbone独立选择step，唯一准则为4个inner folds×3seeds的scene-equal mean U；候选50/100/250/500/1000，同分取早。trimmed/worst-tail仅报告敏感性。
5. 选择记录锁定后，使用完整80scenes按三seeds从头重训至选定预算；outer-test20只在最终评估阶段读取gain。固定100/1000同scene配对比较；不跨outer folds选全局step。

本轮尚未运行step选择或发布新实验收益；先补齐该前端证据/修复版本，避免输出不符合用户要求的nested-CV结果。

## 修复及执行结果

上段是修复授权前的审计状态。用户随后明确批准“重建两折并同步重跑控制组”。2026-10-09 已完成30个40-scene subcrossfit donors、8个60-scene及2个80-scene修复 donors，所有模型采用同一修复版outer features对照；旧文件未覆盖。

原folds0/1/2共300份scene×fold前端记录已全部对照原冻结权重重放并核验训练域。新3600份特征domain/hash、120条inner轨迹及其12000次validation决策、10个独立选步、30条scratch refits及1800次外层决策全部审计通过。没有inner-val/outer-test进入其对应motion donor的可用训练域；没有outer-test参与selector选步。证据见results/audit/final_protocol_audit.json、verified_legacy_parent_sources.json与results/feature_provenance.json。

模型与选择协议完成不代表科研成功。修复版early stopping的WF mean-U CI仍覆盖0，极端场景敏感性仍很强；详细数值和限制见实验结果.md。
