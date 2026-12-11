# Q2 冻结 VAE 与 z_stats 来源审计

日期：2026-10-15（Asia/Shanghai）。本轮仅阅读本机既有源码、配置及历史来源审计文件，并重新计算文件哈希和名单交集；无 SSH、训练、预测器前向或原始 DB/封存集访问。未将 teacher_manifest 对 A/运动辅助网络的无交集结论直接推广给 VAE。

## 结论

**来源范围已有条件支持，不是完全未知；精确历史复现链仍不完整。** 2026-10-11 已保存作者原话“**三者都只使用过 mini**”，对应问题范围是原始 WF 训练、VAE 训练、z 统计生成。后续审计将整个官方 mini 的 **52 个 recordings** 作为保守上界，而非仅用现存 VAE 输入的 43 个 recordings。独立重新核对 Q2 学习曲线 `plan.json` 的五折留出名单并集：**开发 80 recordings 与 mini52 的 recording 交集为 0，vehicle-day 交集也为 0**。

因此可以沿用既有“作者声明的来源上界 + 独立名单隔离核对”的证据级别。缺少逐样本历史 manifest 本身不要求重训、不自动推翻既有来源范围判断；不能将它表述为已由同期训练文件无条件证明全流程未见。Q2 执行前仍须核对实际加载的两个二进制文件 SHA256。

## 已证实的文件事实

|核对项|本轮结果及证据性质|
|---|---|
|当前管线所登记 VAE 身份|`teacher_manifest.json:specs.SF.vae_sha256`、跨骨干配置及旧代码上下文一致：`2006c18213da648f06d0cca11e6dda80844906ab33a054d2ca5b4129dc2f0d30`|
|当前管线所登记 z_stats 身份|对应元数据一致：`13edb8f53390f02a9aae2d5d3186dce0ef8666d9a6f501853ef5447d1fa7a2b9`|
|本机 z_stats 副本|`source_provenance_followup_v2/received/z_stats.pt` 本轮重新 SHA256，等于上述登记值；未反序列化执行模型|
|本机当前 VAE 二进制|本轮限定目录中未找到待执行副本，故不能声称本轮重新计算了实际 VAE 权重哈希；目前绑定的是管线登记及旧来源审计的身份|
|加载前的旧代码约束|学习曲线 `common.py:donor_protocol()` 对实际 `vae_weights.pt` 和 `z_stats.pt` 重新 SHA256 后，才返回模型配置；旧 `skill_future_selector_v1_1/data.py:sources()` 也检查同一身份|
|VAE 使用方式|`learning.py:vae_and_stats()` 载入后执行 `eval().requires_grad_(False)`；`motion.py:predict()` 仅解码辅助网络的历史输入输出，不以该窗口真值重新训练 VAE|
|作者声明|已保存于 `AUTHOR_MINI_ONLY_ATTESTATION.json`；属于作者声明，文件本身明确不是同期训练 manifest|
|现存 VAE 输入来源|历史 `HISTORICAL_INPUT_BINDING.json` 与 `HISTORICAL_PROVENANCE_STATUS.json` 记录：`ego_trajs.npy` 为 `[1460,30,2]`，全部 1460 行匹配、0 未匹配、逐行 recording 唯一，来源 43 recordings；与原 SF train+val 缓存的多重集合完全相同，不能混写成 WF 缓存|
|保守来源上界|`SOURCE_SCOPE_AUDIT.json` 的 52 recordings；官方 mini v1.1 的 64 DB 目录已由旧审计核验。此次未重新下载或打开官方 DB|

现存输入 NPY 的旧身份为 `209f27948cf6a90f3266744ccc45cd16a4a71b17bd6bdf8374b3106773d06773`；它证明被恢复输入文件的来源，不证明该快照必定生成了当前 best 权重。

## 本轮名单重算

只从学习曲线 `plan.json:outer_splits.*.test` 取五折并集，不读取封存名单或文件。vehicle-day 定义为 recording 的日期与车辆编号组合。

|集合/交集|recording 数|vehicle-day 数|
|---|---:|---:|
|Q2 开发五折留出并集|80|80|
|mini 保守来源上界|52|35|
|两集合交集|0|0|

本次重算使用的 `SOURCE_SCOPE_AUDIT.json` 与旧数据扩量目录中的同名副本 SHA256 完全一致；作者声明和来源审计的 SHA256 也与既有 `PROVENANCE_GATE.json` 引用一致。

## 尚未证实的范围

1. **VAE best 权重到实际输入快照的同期绑定。** 旧源码 `train_VAE.py` 的 SHA256 为 `d804147cff306ec8bab881995cb8851bfa945ef6426a6545c81707e17b8fd85f`，已恢复代码的抽取默认 `modes=('train','val')`，并读取 `ego_trajs.npy`；旧 loss CSV 和 plain state_dict 不能证明该次 best 权重的确切输入 SHA、训练/验证划分及选择记录。
2. **z_stats 的精确生成链。** 已验证同一数值文件身份，但旧审计未找到生成脚本、实际输入 trajectory manifest、使用的 VAE encoder 权重版本及预处理谱系。归档内只有 mean/std 等数值字段，没有来源字段。
3. **作者声明没有逐项展开 checkpoint 选择。** 原问范围字面为“训练/统计生成”，未单独列出训练验证、早停、best 权重选择或后续人工选择的数据。既有审计接受的是 mini-only 的来源上界；现存输入含 SF train+val，支持这个上界，但不能凭这一点声称每次历史验证与选择事件均已逐条恢复。本轮也没有证据表明用了开发80的验证/选择数据。

这些分别是历史复现局限与声明精细度局限，不等于发现泄漏，也不自行新增“必须重训”的停止条件。若希望论文使用“所有训练、验证及 checkpoint/人工选择均未接触开发80”的更强表述，应补充该范围的明确事实依据；否则沿用条件式措辞。

**本轮人工核实的最新状态：** 已明确向用户询问验证、best checkpoint选择及z_stats估计/选择是否也全部限于mini来源，用户回复“暂不能确认”。这不是确认无交集，也不是发现交集。Q2锁定文件第6节的来源事项仍未完全解决，不能在执行清单里标成通过；可继续不依赖这一事实的CPU准备。正式执行前若无法恢复来源依据，须预先明确如何处理这一未决项并留存协议版本，不得由本审计自行豁免原要求。

## Q2 执行前必须核对，与可选历史补证分开

**执行必要核对：** 在最终执行平台上，对实际待加载 VAE 与 z_stats 两文件重新计算 SHA256，必须等于本报告上列身份；将路径、哈希及其引用配置冻结。文件迁移只能复制这些身份，不能默默替换。此次本机未找到实际 VAE 执行副本，故该核对尚未完成，但不妨碍先写 Q2 补登记。

**历史补证的精确缺项：** 如仍保留，提供生成 `trajectory_vae_8d_best.pth` 的训练命令/运行日志或快照 manifest（应同时包含输入 NPY SHA、训练/验证来源、划分和 checkpoint 选择规则）；提供生成 `z_stats.pt` 的脚本/命令、输入清单、encoder SHA及预处理定义。若这些资料已不可恢复，只需明确说明不可恢复，并保留 mini-only 作者声明的证据级别。关于验证和选择的声明范围可以先核实，不要求为此再开封存集或重训。

**建议登记措辞：** “冻结 VAE 与 z_stats 的训练/生成来源范围，依据既有作者 mini-only 声明及 mini52 与本开发80在 recording、vehicle-day 层面的零交集核对得到条件支持；精确历史输入至 best 权重和 z 统计生成链未完整恢复。执行前校验实际加载文件的既定 SHA256。该结论不是仅由 A 或运动网络的 teacher_manifest 无交集推得。”

## 关键证据路径与 SHA256

下列相对目录均位于本机根目录 `C:/Users/12254/Documents/Codex/2026-10-07/referenced-chatgpt-conversation-this-is-an-4/outputs/`。本轮重新计算如下哈希；没有修改这些旧文件。

|相对路径|SHA256|
|---|---|
|`local_source_scope_audit_v3/AUTHOR_MINI_ONLY_ATTESTATION.json`|`1afe53c6ff029c808ba8da09003098dc4963cdf85b8bb14d4ce6a2b6094f0986`|
|`local_source_scope_audit_v3/SOURCE_SCOPE_AUDIT.json`|`a248c5298dc2f7ba21563d568e5f88d161fc6e2feb7a06b6ca831a40ebae975c`|
|`data_expansion_audit_v1/SOURCE_SCOPE_AUDIT.json`|`a248c5298dc2f7ba21563d568e5f88d161fc6e2feb7a06b6ca831a40ebae975c`|
|`data_expansion_audit_v1/PROVENANCE_GATE.json`|`dd5b42342699bb60f226988fcf308e1b25db888dad7299629c80a48c5af263be`|
|`source_provenance_followup_v2/HISTORICAL_PROVENANCE_STATUS.json`|`fd737301c9a2dd77e0d74da74f3a6da4a42fb1682a84971cb7c9b9b4fb11cbf2`|
|`source_provenance_followup_v2/HISTORICAL_INPUT_BINDING.json`|`358e73adc91c6bce64c7ff8bd903ba6728c4c60584b8c5320e74eaff6e889803`|
|`source_provenance_followup_v2/received/z_stats.pt`|`13edb8f53390f02a9aae2d5d3186dce0ef8666d9a6f501853ef5447d1fa7a2b9`|
|`data_size_learning_curve_v1/teacher_manifest.json`|`bd6113e2831b2505c4121cfeb2d9108df4e5563e8cc3cea03e5d062321773c29`|
|`data_size_learning_curve_v1/plan.json`|`abb5e9d21ac8cf6f4074452f2c3261a5855dcd5e7729dcbe97fdf25263b4bda4`|
|`cross_backbone_validation/config.server.json`|`b13a535ef574d27d37af3ee863878dd2be5d4f5173de3d7270eb1397d4f4f6a3`|
|`data_size_learning_curve_v1/common.py`|`26b85d4dae7644e59417b4410dc7c93b106949be9739fa37ca107a7fe9370560`|

另读：`local_source_scope_audit_v3/训练来源范围审计.md`、`EXPLICIT_LOCAL_PROJECT_AUDIT.json`；`source_provenance_followup_v2/上游来源追查报告.md`、`HISTORICAL_SOURCE_PROBE.json`；以及 `cross_backbone_validation/legacy/skill_future_selector_v1_1/{data.py,learning.py}`、`legacy/skill_context_selector_v2/motion.py`。它们用于解释旧文件与源码链；未访问上述文件中所指向的原始 DB。
