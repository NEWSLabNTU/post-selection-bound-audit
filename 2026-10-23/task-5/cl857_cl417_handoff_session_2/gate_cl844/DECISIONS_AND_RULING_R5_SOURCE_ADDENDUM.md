# 待签事项与裁定 r5 的版本、来源附记

级别 1 — 本件整理可审阅的决定，不代负责人签字或放行一次性访问；签字前可改。
Action: none
写于 2026-12-01 16:39。使用 research-core [C01]、CL635 纪律 v4、提交检查 v5。输入为本轮把关、修订 r5、裁定 r5、SE 来源及收窄补记；写入本新件；下游为负责人确切字节签认；无运行花费。

## 1 S3 是否纳入触发

- **决定与方法：建议纳入。** 在 J 有可用带且半宽不超 Δ 时，任一可用主域 e(J)/e(H)/e(Hdel) 严格排零即触发；J 科学无带仍不让辅助量代为触发。最多第二对，方向仍按逐 Q 重复/合并条件。[C02][N01]
- **理由：** 三个 Q 都不允许单对写方向时，S3 给 H/Hdel 自己提示的方向取得重复机会；H 对可改善空间的论文问题有直接意义。否则 H 单独排零只能停在单对方向未定。新增的是重复条件，未使辅助量替代 J 精度门。[C02][C04][N01]
- **主要风险与改判条件：** 选择性重复及相关多指标带来的机会变化，名义日带未校正；同日重复不增加独立日，也不保证变窄。若负责人认为辅助量的方向没有论文用途，或这项额外重复成本不可接受，我改为 J 单独排零触发；当前未核服务器资源，不以旧情景概率替代成本事实。[C02][C03][N01]
- **至多一个备选：** 不纳入 S3，仅保留 J 排零触发，三个 Q 的单对方向禁令仍保留；需要同步修订草稿和披露后重新绑定，不能在读数之后选择。[C02][C03][N01]

## 2 修订签 r4 还是 r5

- **决定与方法：建议签 r5。** 相对 r4 的科学文字只补“仍待启动、训练或验收完成，且尚未确定不可用”及等待/不可用的边界。M1–M4 其余内容保留；签字须明确包含单对不写方向和所选 S3。实现缺口进 CL770 放行走查。[C02][C04][N01]
- **理由：** M4 允许触发后才开训，r4 的“仍在训练或验收中”漏掉排队状态；旧“未启动=不可用”与此衔接不清。r5 消除实际可达状态的文本空缺，且保留已确定不可用的终局。[C02][C04][N01]
- **主要风险与改判条件：** 暂定被误用为无限等待。r5 已写明已确定无法按权限合法完成就转不可用；不增加重跑权限。若存在另一个已签且优先的条款明确定义了排队状态，才有理由退回只签 r4；本轮所读绑定链未发现该条款。[C02][C04][N01]
- **至多一个备选：** 保留 r4 并单独签同等状态补充；不推荐，因为分散有效条款，实质仍需修改条文。[N01]

## 3 裁定 r5

- **决定与方法：建议签裁定 r5，并将本件第 4 节作为一并签认的附记。** 照记 FAIL，进入放行走查；不重做正对照、不测 m；如实披露两项让步和灵敏度/覆盖限制。裁定 r5 的旧修订引用以本附记明确替换为修订 r5，原裁定字节不覆盖。论文签署日期待实际签字后按读钟填写，未签前不能使用其过去时签署句。[C03][C05][N01]
- **理由：** 既有判据未过，但没有证据把统一臂差测成 m 或把结果改为 PASS。进入走查与批准 dev 是不同决定；现有数字与来源可追溯，足以如实陈述失败与限定的描述性对比。[C03][C04][C06][C07][N01]
- **主要风险与改判条件：** 灵敏度尚未确立、模型与块交互仍可能混入 e，不能把近零读成无效应。若身份/配对/台账审计出现新的实质矛盾，或正式实现不能维持一次性边界，应暂停受影响步骤而不是靠这份裁定放行。[C03][C04][N01]
- **至多一个备选：** 继续暂停 dev、停止这条附录描述线；理由须是认为限定后的信息价值仍不足，不再加一次结果不改变下一步的正对照。[C03][N01]

## 4 供一起签认的具体附记

1. 在裁定 r5 的依据、决定和约束中，涉及“修订 01 r4”的规范引用以本件 C02 绑定的修订 01 r5 替换；原 r4 作为修订历史保留。本附记仅补排队状态的版本联动，不改变原裁定对 FAIL、披露偏离、放行走查和不重做正对照的决定。[C02][C03][N01]
2. 裁定披露的刀切 SE 来源正式绑定既有 `verify_review.py` [C06]、输入 `CL826_OMIT_ONE_POINTS.csv` [C08] 和输出 `verification.txt` [C07]；本轮独立验证 [C09] 得 2.0911245653870982 mm，九位与既存值一致，三位 2.091、两位 2.09。交接中“未存脚本、需另存”的说明错误，重复补存要求作废。[C04][C09][N01]
3. 原 CL826 把关第 46 行的读取范围按本轮收窄补记理解，独立数值重算不代替输入身份核验。原件保留。[C05][N01]
4. S3 选择及修订/裁定的签字状态按负责人实际答复记录。本件、修订 r5 与裁定 r5 当前均待签；没有 dev、预训练或远端运行授权。[C02][C03][N01]

负责人待填：S3（纳入／不纳入）：＿＿；修订 r5：＿＿；裁定 r5 连同本附记：＿＿；签署时间由签字时读钟记录，不预填。

SUPERSEDED-OK AMENDMENT_01_EXPOSURE_DESIGN_DRAFT_r4.md 只保留为被审基线；生效引用由本附记改为 r5

```claims
C01 | sha | T5\cl841_research_core_current_copy\SKILL_research-core_20261201_1301.md | 4707a609a3fc1fe63df82a892e0b4533b7b2e82e5424aeb6893d99bca7be6d38
C02 | sha | T5\cl844_cl417_design_amendment_01\AMENDMENT_01_EXPOSURE_DESIGN_DRAFT_r5.md | 2d9ffe7decfd111ba68bfd0476f7bfdda2060e9c0d1c27415ffeb4d5273d2a3d
C03 | sha | T5\cl826_cl417_pc_train_scoring\RULING_DRAFT_CL826_PC_FAIL_r5.md | 61b5f3c3540c6a5b46dd0e2b9c3abb4b69f829db645c2ef16f89ac3813f247ea
C04 | sha | T5\cl857_cl417_handoff_session_2\gate_cl844\GATE_CL844_CODE_REVIEW.md | 1ed661a2e08ddf9f1031e072331206790f81e788978824e8746f3c652947e0e5
C05 | sha | T5\cl857_cl417_handoff_session_2\gate_cl844\ADDENDUM_CL826_GATE_READING_SCOPE_01.md | 624c8e3361a71f40551204171bef1142ef9d3c755874aa6ea9f7ded23bdd6af1
C06 | sha | T5\cl844_cl417_design_amendment_01\codex\records\verify_review.py | b2ecaa9e9b1f467ffea8d1a56fa8b7a6048ac3d6b479679e88bdcf3ce4aa687e
C07 | sha | T5\cl844_cl417_design_amendment_01\codex\records\verification.txt | ea237a4b610121817dde725809678810a1623503ecc21e66f44d39deafb39a05
C08 | sha | T5\cl826_cl417_pc_train_scoring\run_02\CL826_OMIT_ONE_POINTS.csv | 8fa142d0d77f6401564d951e45701cab8c0d3f10633814ed8e6cec4ff013af23
C09 | sha | T5\cl857_cl417_handoff_session_2\gate_cl844\records\verify_gate_inputs.stdout.txt | 3b74c30301f77169a918371a5f8d06f3d8491146e2c3e198d8ff10fae60c36e5
N01 | nocode | Recommendations, conditional signature wording and reference disposition; no statement that proposed scientific behaviour is implemented or authorised.
```
