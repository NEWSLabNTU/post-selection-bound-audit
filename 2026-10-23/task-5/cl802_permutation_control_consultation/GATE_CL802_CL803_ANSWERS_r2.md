# CL802/CL803 置换对照问询：两份答复的核对、四栏对照与修订 04 的建议

Tier 1 - 写错的代价是修订 04 建在误读的答复上，签字前可改；不读标签，不改任何已冻结字节。
Action: none
写于 2026-11-30 14:17，CL779 审查会话（skills 发布 `T5\cl635_skills_release_active`）。封存判断在答复全部到齐后才打开，摘要（前缀 4f3545a8）与写包前报给负责人的一致；问询包见 [C01]。

## 1 交付核对

- **Fable（CL802）：** 发送前审查结论 CLEAN，调用一次，回复 end_turn，约 981 词（要求约 800 词，未重发）[C02][C03]。审查列出四处轻度倾向和五处缺漏事实，均判定不影响作答 [C04]。
- **Codex（CL803）：** 答复与报告齐全 [C05][C06]。报告自述启动时多读了 `research-core` 流程文件，超出派发列举的范围。该文件不含本问题的判断，不影响答复的独立性。

## 2 四栏对照

| 项 | 我的原判断（封存） | 答复 | 我现在的判断与理由 |
|---|---|---|---|
| Q1 能否替代 | 能，作为管线完整性检查，附三个条件 | 两方都说能，附条件 | 不变。 |
| Q1 条件：未同步的置换仍要跑、且必须失败 | 有（防“置换根本没执行”也能通过） | 两方都主张保留原失败记录；都没点出这一类故障 | 保留，写进修订。 |
| Q1 条件：每颗末轮、同一窗口与顺序、同判据 | 有 | 两方都有 | 不变。 |
| Q1 新条件：覆盖未满槽 S0 与删除输入 | 没有 | Fable 提出 | 采纳，限测速名单，无标签，代价小。 |
| Q1 新条件：诊断副本的生成方式与检查点摘要要绑定 | 没有 | Fable 提出 | 采纳。 |
| Q1 盲点：只能证明与适配器自洽，不能证明与训练时布局一致 | 没有 | Fable 提出 | 部分反驳，见第 3 节第 1 条。 |
| Q2 零对照的判读价值 | 作门或登记读数没有；作描述有一点 | Fable：不是有效的零对照，可作无标签描述；Codex：主研究用方案 2，它回答的是另一个次要问题 | 不变。两方都不建议方案 1 原样执行。 |
| “样本数对不上”这条理由 | 弱，可按 31L 匹配 | 两方都指出可以匹配 | 不变，修订理由里删掉这一条。 |
| “不是数值噪声”这条理由 | 没想到 | Fable：N1 在 1–3 m 也不是数值噪声 | 采纳，理由改写。 |
| 名次检查的并列规则 | 没写 | 两方都问：锚帧无效对象都记 1e10，并列怎么算 | 采纳，写进修订。 |
| N1/N1b 平移后可能打乱名次 | 没想到 | Fable 提出（推断） | 采纳为无标签披露，见第 3 节第 3 条。 |
| 删除与同槽替换对比，分离候选的贡献 | 没想到 | Fable 建议新增 | 已有登记（θ4），不新增，见第 3 节第 2 条。 |

对照封存概率：
- Q1 两方都答“能”，我给的是各 0.80，结果成立。
- “至少一方点出空置换也能通过”0.50，结果没有。
- Codex“零对照仍有价值”0.55，结果是“有次要价值”；Fable 0.50，结果是“只有描述价值”。
- “至少一方建议方案 1 原样执行”0.35，结果没有。
- “至少一方指出样本数可以匹配”0.40，结果两方都指出了。

## 3 我自己核过的三点

1. **适配器布局（回应 Fable 的盲点）。** 适配器按原生前向的写法组装输入，再调用原生 `_forward`，两段代码逐行对应 [C07][C08]：取目标对象作 ego、拼上掩码、对智能体维转置、地图拼掩码。地图位置嵌入在源码里是注释掉的，所以除智能体位置参数外，没有别的按序号的部件 [C09]。我没有采纳 Fable 提的“与原生 dataloader 做同输入比对”：原生 `forward` 会用中心真值算损失 [C08]，在标签前跑不了；而组装代码相同，剩余风险小。审查方补充：这一点在修订里写明依据。
2. **候选贡献已有登记（回应 Fable 的建议）。** 替换 (s, c) 与删除 s 的区别只在末槽放 c 还是留空，前 30 个对象的槽位相同 [C10]。计划已登记 θ4：所选替换减去删除同一 o 的差 [C11]，所以不新增读数。
3. **噪声对照的名次问题（采纳 Fable 的旁注）。** N1/N1b 只平移坐标，其余字段不变，平移后也不重排 [C12]。δ 到 1–3 m 时，被平移的对象可能越过相邻对象的距离，名次因此失配，这是推断，未实测。审查方补充：修订里加一项无标签披露，按幅度报告 N1/N1b 抽样输入中违反名次的份额；噪声对照的定义与读法不改。

## 4 不采纳与反驳

- **Codex 的“次要问题”（允许重排的选择器能改善多少）：** 不在本文要回答的问题内，不做打分检验。
- **Fable 说“打分要等修订”比计划第 71 行更严 [C13]：** 这是负责人 13:43 的明确裁定，不是问询包的倾向。
- **Fable 说两个方案都预设了“替换”：** 两方都主张保留原失败记录作为调查依据，修订照此写，这条不影响结论。
- **问询包里的翻译瑕疵：** F5 漏译“只用种子 2”的“只”，F6 用省略号略去四句，承认。都不影响两个问题的答案。

```claims
C01 | sha | T5\cl802_permutation_control_consultation\PACKET_CL802_r4.md | de0a21f1a8e62af2e1db9b339b14c0cf83156a81c12da7f100d883053ee4e0ae
C02 | sha | T5\cl802_permutation_control_consultation\fable_response.md | cdfbdc8c6ffa412470822347647f49acaea0ce4c3cf3c7456e282b7f32fdc430
C03 | sha | T5\cl802_permutation_control_consultation\REPORT_CL802_PRESEND.md | 00cfc7a0b400d7140e2df887906d34a708e375028d8c639060f07fbfd38a25c0
C04 | sha | T5\cl802_permutation_control_consultation\PRE_SEND_REVIEW_CL802.md | 6803d310058e49c23d83898126753cb1974fc2e6931df833a34f584c41be6e26
C05 | sha | T5\cl803_permutation_control_codex_answer\ANSWER_CL803_CODEX.md | 0bf79f7ad8117911e2214a21a208ba8bc963811450245aaeff7770f85ca5d195
C06 | sha | T5\cl803_permutation_control_codex_answer\REPORT_CL803_CODEX.md | 923a79546e2bd0853d68553c110c371a5538a35d6923efb0e6e80ca155144008
C07 | line | T5\cl471_wayformer_training\cl787_stage_a\wfledger\adapter.py | 116 | contains "prediction = self.model._forward(history)"
C08 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\models\wayformer\wayformer.py | 178 | contains "output = self._forward(model_input)"
C09 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\models\wayformer\wayformer.py | 74 | contains "# self.map_positional_embedding"
C10 | line | T5\cl471_wayformer_training\cl787_stage_a\wfledger\history.py | 194 | contains "dst[-1] = window.candidates[name][action.candidate] if swapped else 0"
C11 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 35 | contains "所选替换减删除所选 o"
C12 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 276 | contains "只平移指定对象有效历史 xy"
C13 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 71 | contains "T5、置换或改批超差先调查后解释"
```
