# CL787 A 阶段验收计划

Tier 1 - 账本或评分约束写错会影响 B 阶段，恢复以独立替身复核及另行放行为准。
Action: none

以原派发 CL787 r2 为范围 [C01]。十项检查均由 `cl787_stage_a/test_stage_a.py` 执行，脚本摘要为 `ccc8371222c01725a71d54e9a91a121e4556158832e8b88a6fc3027ac61eb1de` [C02]。代码逐文件清单绑定同一次运行 [C03]。原始规范分别由计划 v1.0、修订 03 r10 与 CL784 已提交报告支持 [C04][C05][C06]。

| # | 脚本入口 | 对照及出处 | 正例 | 单字段反例 |
| --- | --- | --- | --- | --- |
| 1 | test_01 | 计划 308、319 与已绑定 Wayformer 源码要求严格末轮 state_dict、评估态、全输出、一次 softmax 和首个最大 [C04][C06] | 自造 150 轮小模型，6×60×5，两项相同最高时取原序第一个 | 只把概率换成 logits 或二次 softmax，各自拒收。另检一个不同摘要、一个缺键和一个早期 epoch。 |
| 2 | test_02 | 派发第 2 节第 2 项要求五个未来键零化后，替身评估输出逐位不变 [C01] | 5 键分别填两种非零替身值，边界产生全零，轨迹、概率、Top-1 字节相同 | 只把一个未来掩码改成非零，零边界核验失败。 |
| 3 | test_03 | 计划 303–305 固定 32 总槽、31 非目标槽，候选 UTF-8、槽主序，动作从缓存逐位重建 [C04] | 满槽、4 候选，动作数 1／31／124；独立缓存核验两窗 159 行 | 只改总槽为 15 或将替换行减成 14L，各自拒收。 |
| 4 | test_04 | r10 §1.1–1.2，窗内连续 128 加余数、证书为 1；头部独立且绑定共同身份 [C05] | 两窗实际调用大小 128、28、3；证书 159 次均为 1 | 只把正式头批大小改为 127，拒收。 |
| 5 | test_05 | 计划 308、派发第 2 节第 5 项，双账本均存全轨迹、六概率、Top-1 和动作／输入身份 [C01][C04] | 两账本重开，156 行的 6×60×5 和对应字段均保留 | 只把轨迹字段裁成 xy30，拒收。另改单一 Top-1，拒收。 |
| 6 | test_06 | r10 §1.3、§2、§3 的 e、e6、可及翻转、概率和 1e−6、坐标线 0.1／1 mm [C05] | 合成单翻转给 e=1000、e6≈0.01、最大坐标差≈0.3 mm；两档阈值等号保持低档 | 只改变一个概率使总和超限，拒收；只把翻转参照差距加过两倍边界，可及性为假。 |
| 7 | test_07 | r10 §5A 先正式、再半径、再证书，正式输出持久化，合成来源每窗一次，后续失败独立 [C01][C05] | 正式、正式半径、证书、证书半径的顺序，两个窗各读取一次 | 只换成缺失证书目录或只注入正式半径失败，保留正式摘要，各自失败回执可读。另改单一预检摘要，标签未打开。 |
| 8 | test_08 | r10 §5A.2 与随附精确算术说明 [C05][C07] | 3–4–5 精确欧氏范数；sqrt(2) 对有理区间的外向半径 | 只缩小半径一格 binary64，不能覆盖该测试的两个端点。 |
| 9 | test_09 | 计划 304 与 r10 §4，严格正值后方选择，正并列取首，否则弃权 [C04][C05] | 两个同收益替换选第一；最大归零则弃权 | 只把第二项提高一格，原先的首选身份核对不应再成立。 |
| 10 | test_10 | 计划 310、327 的身份、锚点、压紧、置换、7a、测速名单 [C04] | 假 H5 字节身份、合成锚点及 S0、全部 156 动作压紧、固定置换、分组计数、HF7 和名单摘要 | 分别只改变一个身份摘要、锚点字段、置换位置、7a 对照值、名单摘要，各自触发对应核验失败。 |
 
测试在本机 CPU 执行，以 NumPy 和 CPU PyTorch 生成并保存替身 checkpoint、历史、账本和标签映射。真实开发数据、真实检查点、远端训练与真实标签访问均不进入本计划。现有登记的 AutoBot 计数复现门用合成列表验证其拒绝规则；真实输入复现仍属 B 阶段 [C01][C04]。

```claims
C01 | sha | cl787_wayformer_ledger_stage_a/DISPATCH_CL787_WAYFORMER_LEDGER_SCORING_STAGE_A_r2.md | 7f82c511fad4b89db326f5e2e7c6382fe728972313237f4f4d51a01200a43de3
C02 | sha | cl471_wayformer_training/cl787_stage_a/test_stage_a.py | ccc8371222c01725a71d54e9a91a121e4556158832e8b88a6fc3027ac61eb1de
C03 | sha | cl471_wayformer_training/cl787_stage_a/SHA256SUMS_CODE.txt | 9a05e5a0a0a888c1fec6ee76d8d2287a022dccc0866dda9ed21e2c6d0ed2e639
C04 | sha | cl443_wayformer_plan_v0_3/out/WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e
C05 | sha | cl779_wayformer_amendment_03_packing/AMENDMENT_03_WAYFORMER_NUPLAN_v1_0_DRAFT_r10.md | 6dd9cd9f6bf709eb7411301db7fde4d92d42d2dcf8dc5e0c465da15dfd3cf301
C06 | sha | cl471_wayformer_training/REPORT_CL784_WAYFORMER_LEDGER_WALK_20261130_r2.md | 9230fb81c1aef5608ea21b2dd02c9053399bd07f7b45b8474649326cff6b4e90
C07 | sha | cl471_wayformer_training/cl787_stage_a/ERROR_RADIUS_CL787.md | ddb48c0f252bcd8652309b07845d18aaad3e4129fe76bee3a55a6b46e2f0c9fb
```
