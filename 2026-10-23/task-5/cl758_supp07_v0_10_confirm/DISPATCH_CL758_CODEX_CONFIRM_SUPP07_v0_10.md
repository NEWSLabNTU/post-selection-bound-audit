# CL758 派发：07 v0.10 与设计页 r5 相对 v0.9 / r4 的差异确认（给 Codex）

级别 3 - 写错的代价是签字的 07 里留着有歧义的聚合规则或一句前提写错的推论；恢复途径是签字前改。本派发不批准任何运行。
Action: read-only
写于 2026-11-29 00:33，审查方，skills 发布 `T5\cl635_skills_release_active`，核对纪律 v4 [C01]。收件：交付了 `CONFIRM_CL757_CODEX.md` [C02] 的 Codex 会话；不在了就开新会话。写入目标：只新建 `T5\cl758_supp07_v0_10_confirm\CONFIRM_CL758_CODEX.md`。

发送条件：负责人把本派发发给你，即批准你照做。

## 范围

- 旧稿 v0.9 [C03]、设计页 r4 [C04]；新稿 v0.10 [C05]、设计页 r5 [C06]；审查方把关记录 [C07]；负责人 00:26 裁定 [C08]；补充说明 05 冻结版 [C09]。
- 第 0 步核回执与 [C01]–[C09] 的摘要；不符就停下。用 `diff` 只看改动。

## 要回答的

1. 你 CL757 的两点（三系统先平均带符号 β 再分支；置换共用措辞）是否落实正确。
2. v0.10 第 5 节第 7 项（负责人 00:26：05 第 6 节第 1 条后半句只在对应策略的“真实运行对零档”三系统平均 U 落在零档范围之内时写，范围之外只写前半句）：前提、范围划分、各形式对应的策略、范围外两侧的处理，与 05（尤其第 44、51、71、74 行）是否一致；写法有无说过头或新的矛盾。
3. 改动处有没有其他新错。

## 交付

`CONFIRM_CL758_CODEX.md`（英文，不超过约 250 词，第一行 `VERDICT: CONFIRMED` 或 `VERDICT: REVISE`），REVISE 指出文件与行；然后停下。不提新议题，不建议新增读数（负责人已定“此后不再加读数”）；只读引用的文件，不读任何收益或标签表。

```claims
C01 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C02 | sha | T5\cl757_supp07_v0_9_confirm\CONFIRM_CL757_CODEX.md | 5ea5efb4bbe43ba530a9676f665ecac292958f3b2eb1baaeb839ea51523a76ae
C03 | sha | T5\cl747_addendum07_draft\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_07_DRAFT_v0_9.md | 921aa8c9517cb4a16afd22ebcb0bd6d3e021452a65bd504bf02ca2ffc66ccb62
C04 | sha | T5\cl747_addendum07_draft\DESIGN_SUPP07_20261128_r4.md | 742dd7d5a43e293a294358c34b510fbbab57577cb6be64ce054ac9e02c175c39
C05 | sha | T5\cl747_addendum07_draft\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_07_DRAFT_v0_10.md | 096375bea196db7f81d266ada1edef77b8d49f1481851cf9c2b7c7e4b26894b8
C06 | sha | T5\cl747_addendum07_draft\DESIGN_SUPP07_20261128_r5.md | 09b4f6e13a0e4f92186d48c40ab0bfdf7f068c2593cd6b54558afe091ee1e680
C07 | sha | T5\cl758_supp07_v0_10_confirm\GATE_CL757_CODEX_CONFIRM.md | 1e9e5a05dd97df1d8358ed54542e5dc7fe0075cc2345f7d1583b8d5f35aade3e
C08 | sha | T5\cl758_supp07_v0_10_confirm\RULINGS_2026-11-29_0026.md | eaa7b8e97272e979845d3c7eca902f2520deb2a09f911b2b4b345c8eda892899
C09 | sha | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_05.md | dcd7b4bc21eae945ad4af6d9cb3ef4cf82164aff4f6d9751096ae8035e51a40e
```
