# 用户裁定记录：训练配置五项（2026-10-30 13:57，UTC+08:00）

用途：CL v0.86 交付（`CL86_REPORT.md` 1e580994b6f63526719ddd9dcc8f9f773806aa9d8a831d60ec0c6d9538e8cf88）之后，用户对审查方 13:5x 列出的五项待裁定事项的裁定原文。供后续本地任务（v0.86 的「待核」填实、训练入口实现、配置清单审查）按本文件引用；本文件本身不是批准任何任务、冻结或训练放行。新形成记录的签署日期用实际日期，不倒签。

## 用户原文（逐字）

这几项现在可以定，不必等 C-2 恢复方案才能澄清；实际执行仍按你说的优先顺序。
1. A1：采用无验证训练，撤掉不必要的"开／关验证轨迹等价"要求。
你这一点成立。我之前把"事后评估口径一致"和"有无验证时训练轨迹相同"混在了一起，要求过强，已记下并纠正。
冻结的实现要求改为：训练期不构建或读取 dev loader，sanity validation 为 0，无依赖验证指标的训练调度、早停或模型选择；测试本方案自身的重复性与无 dev 依赖即可。不需要证明它复现上游带验证的训练轨迹。
dev 最优登记为"训练结束后，在预先规定的 checkpoint 集合上，用冻结评分器和冻结 dev 名单计算的补充结果"，不称为上游 monitor 会选中的 checkpoint。主检查点仍是最后 epoch。这不取消四道门或提前批准训练。
2. checkpoint：两处偏离同意登记。

* 每个完成的 epoch 保存 checkpoint，不按 dev 指标淘汰；monitor=None。具体保存参数须按绑定 Lightning 版本核实，不能只改 monitor 就认为实现完成。
* 禁止按 mtime 自动找文件续训。新训练显式 ckpt_path=None；恢复必须指定路径、SHA 和对应运行身份。
* 保留范围、恢复所需状态及空间预算须在训练前闭合。每 epoch 全存是今天明确同意的规则，不倒填成 10/28 的逐字裁定。

3. "不重排"的所指已经查到历史依据。
10/26 21:33:10 的最终方案明确写的是："撤回'距离＋ID破平、强制中心槽0'"，以及"swap只原位替换，不重新排序其他槽"。你在 21:33:39 回复"ok，那就这样子做"。因此，它针对的是 agent／槽位及 S0 输入基线，不是禁止训练样本顺序打乱。
来源消息：Sentinel_6f2036bccc288191a708f7ab1a6a6561；确认消息：Sentinel_faa39b83b0d4819199cbb73fa451e72a。
但你另一句"DataLoader 没传 shuffle，所以每个 epoch 顺序相同"仍不能成立。Lightning 在分布式策略下可能替换 sampler；须核最终 strategy、sampler、shuffle、set_epoch、drop_last 和种子，才能描述实际顺序。服务器版本尚未核出，先不作结论。[Lightning 官方说明](https://lightning.ai/docs/pytorch/2.0.5/api/lightning.pytorch.trainer.trainer.Trainer)
4. 同意把"不随机截掉冻结训练成员"写入冻结要求。
在当前按训练根截取的分支，max_data_num ≥ 该根 |H| 应落实；但这个不等式不能独自证明成员完整。还要核实际构建的数据集身份与获准 H 完整对应，无遗漏、重复或额外成员。
数据集成员和每 epoch 实际采样是两层：sampler、drop_last、分布式补齐造成的曝光变化另外登记。numpy 种子应在构建数据集前设定；只设一次种子也不能替代对加载调用次序的绑定。
5. 同意第 8 批 S 的来源写法。
取该批正式 ACCEPTANCE 记录中 expected_set_sha256 绑定的 ACCEPT_EXPECT expected_set.json；同时核 token、产物身份、规则版本和接受结果。按内容 SHA 定位，不按"最新文件"或目录猜测。它是已验收依据的取用，不是新造一套 S。
D2 的引用应改成对应补登记文件及第 217 行，并绑定文件 SHA；不改其完成时点的内容。
上条已逐字贴回 10/28 的原消息，足以补 #9、#10、A5、#21–#23，以及种子顺序和 100 epoch 的规则来源。原文日期准确到 18:59:18；新形成记录的签署日期仍用实际日期，不倒签。
其他配置项不在这条里一揽子批准，留到入口实现与配置清单一起审。第 9–20 批缺失的产物 SHA 随后续获批读取补齐，不为此单独开 SSH。

请注意，我的看法和裁定不一定对，如果你觉得不好，你也可以提出然后给一个更好的方法，你作为我的科研合伙人，你需要有独立思考的思辨性和批判性。

## 审查方附注（非用户原文；只作定位与落实；与上文冲突以上文为准）

- 审查方认错：13:5x 回复中「训练 DataLoader 没传 shuffle，每个 epoch 用同一（加载时打乱的）顺序」是把 `train.py` 的 DataLoader 参数当成了实际采样顺序；在 `strategy="ddp"` 等分布式策略下 Lightning 会替换 sampler（DistributedSampler 的 shuffle、set_epoch、drop_last 与补齐都改变顺序与曝光），服务器 Lightning 版本未核出，实际顺序不能描述。该句撤回；改为「实际顺序待按绑定版本核 strategy / sampler / shuffle / set_epoch / drop_last / 种子后登记」。
- 第 1 条落实位置：`config\RESOLVED_MODEL_CONFIG_v2_DRAFT.json` 与 `CONFIG_DECISIONS_PENDING.md` 中 A1 相关项改为「训练期不构建或读取 dev loader；`num_sanity_val_steps=0`；无依赖验证指标的调度、早停、模型选择；重复性与无 dev 依赖的测试另定判据」；`TRAIN_PY_VALIDATION_REVIEW.md` §3 的「开/关验证实测」改为非必需；dev 最优的登记措辞按用户原文；主检查点 = 最后 epoch 不变；四道门与训练放行不变。
- 第 2 条落实位置：入口偏离登记（`ENTRYPOINT_DEVIATION_REGISTER`）两条——(a) 每个完成的 epoch 保存、不按 dev 指标淘汰、`monitor=None`，保存参数按绑定 Lightning 版本核实后才算实现；(b) 不按 mtime 自动续训，新训练显式 `ckpt_path=None`，恢复须指定路径、SHA 与运行身份；保留范围、恢复所需状态、空间预算在训练前闭合（进账本）。
- 第 3 条：「读取时不重排」的所指按用户查到的 10/26 21:33:10 / 21:33:39 消息（Sentinel_6f2036bccc288191a708f7ab1a6a6561 / Sentinel_faa39b83b0d4819199cbb73fa451e72a）登记为 agent / 槽位与 S0 输入基线，不是训练样本顺序；`CONFIG_DECISIONS_PENDING.md` 6.2「B5 读取时不重排的含义」待核项据此关闭，样本顺序另列为「实际采样顺序待核」。
- 第 4 条落实位置：冻结记录 B 段新增要求——每个训练根 `max_data_num ≥ |H|`，并核实际构建的数据集身份与获准 H 完整对应（无遗漏、重复、额外成员）；「成员」与「每 epoch 曝光」分两层登记；numpy 种子在构建数据集前设定，并绑定加载调用次序。
- 第 5 条落实位置：7a 登记 C 段与 `SEVENA_REGISTRATION_v1_DRAFT.md`——第 8 批 S = 正式 ACCEPTANCE 记录中 `expected_set_sha256` 绑定的 ACCEPT_EXPECT `expected_set.json`，同时核 token、产物身份、规则版本、接受结果，按内容 SHA 定位；`STAT_GATE_RECORD_v1_DRAFT.md` D2 引用改为补登记文件及第 217 行并绑定文件 SHA，内容不改。
- 10/28 18:59:18 原消息：用户称「上条已逐字贴回」，但该消息未到达审查方所在的本对话（本对话中用户 13:45 与 13:57 之间没有其他消息）；审查方已请用户重贴或指明文件路径，收到后另存为 `RULINGS_2026-10-28_1859.md` 并核 SHA。
- 其他配置项不在本条批准；第 9–20 批产物 SHA 随后续获批读取补齐。
