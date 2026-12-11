# CL758 派发：07 v0.11 与设计页 r6 相对 v0.9 / r4 的差异确认（给 Codex）

级别 3 - 写错的代价是签字的 07 里留着有歧义的聚合规则或一句前提写错的推论；恢复途径是签字前改。本派发不批准任何运行。
Action: read-only
写于 2026-11-29 00:39，审查方，skills 发布 `T5\cl635_skills_release_active`，核对纪律 v4 [C01]。收件：交付了 `CONFIRM_CL757_CODEX.md` [C02] 的 Codex 会话；不在了就开新会话。写入目标：只新建 `T5\cl758_supp07_v0_10_confirm\CONFIRM_CL758_CODEX.md`。同目录里的 `DISPATCH_CL758_CODEX_CONFIRM_SUPP07_v0_10.md` 未发出，作废，以本文件为准。

发送条件：负责人把本派发发给你，即批准你照做。

## 范围

- 旧稿 v0.9 [C03]、设计页 r4 [C04]；新稿 v0.11 [C05]、设计页 r6 [C06]；审查方把关记录 [C07]；负责人 00:26、00:37 裁定 [C08][C09]；补充说明 05 冻结版 [C10]。
- 第 0 步核回执与 [C01]–[C10] 的摘要；不符就停下。用 `diff` 只看 v0.9 → v0.11、r4 → r6 的改动。

## 要回答的

1. 你 CL757 的两点（三系统先平均带符号 β 再分支；置换共用措辞）是否落实正确。
2. v0.11 第 5 节第 7 项：
   - 前提（05 第 6 节第 1 条后半句只在对应策略的“真实运行对零档”三系统平均 U 落在零档范围之内时写，范围之外只写前半句）：范围划分、各形式对应的策略、范围外两侧的处理，与 05（尤其第 44、51、62、71、74 行）是否一致；
   - 对齐反证一格（前提成立，但某形式的三系统投影同向且不小于该形式的 L* 时，后半句不写，两个事实并列）：所写理由的推导是否成立，边界（全精度、恰等于、同向、单位、反向不作条件）有无漏洞；
   - 写法有无说过头或新的矛盾。
3. 改动处有没有其他新错。

## 交付

`CONFIRM_CL758_CODEX.md`（英文，不超过约 300 词，第一行 `VERDICT: CONFIRMED` 或 `VERDICT: REVISE`），REVISE 指出文件与行；然后停下。不提新议题，不建议新增读数（负责人已定“此后不再加读数”）；只读引用的文件，不读任何收益或标签表。

```claims
C01 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C02 | sha | T5\cl757_supp07_v0_9_confirm\CONFIRM_CL757_CODEX.md | 5ea5efb4bbe43ba530a9676f665ecac292958f3b2eb1baaeb839ea51523a76ae
C03 | sha | T5\cl747_addendum07_draft\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_07_DRAFT_v0_9.md | 921aa8c9517cb4a16afd22ebcb0bd6d3e021452a65bd504bf02ca2ffc66ccb62
C04 | sha | T5\cl747_addendum07_draft\DESIGN_SUPP07_20261128_r4.md | 742dd7d5a43e293a294358c34b510fbbab57577cb6be64ce054ac9e02c175c39
C05 | sha | T5\cl747_addendum07_draft\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_07_DRAFT_v0_11.md | 01f8fd56ecf1acc55b3309d670a277ea32c103a4a57efa8f36d5831f5a408190
C06 | sha | T5\cl747_addendum07_draft\DESIGN_SUPP07_20261128_r6.md | ec810d8a449bc2c915fa0d299f357a790289beb817309d00b7fd546f9b09ec7d
C07 | sha | T5\cl758_supp07_v0_10_confirm\GATE_CL757_CODEX_CONFIRM.md | 1e9e5a05dd97df1d8358ed54542e5dc7fe0075cc2345f7d1583b8d5f35aade3e
C08 | sha | T5\cl758_supp07_v0_10_confirm\RULINGS_2026-11-29_0026.md | eaa7b8e97272e979845d3c7eca902f2520deb2a09f911b2b4b345c8eda892899
C09 | sha | T5\cl758_supp07_v0_10_confirm\RULINGS_2026-11-29_0037.md | d6336a332800cf3525b3322fbaf1bc0c23985bf6dc39f446cbdfe0adb975f808
C10 | sha | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_05.md | dcd7b4bc21eae945ad4af6d9cb3ef4cf82164aff4f6d9751096ae8035e51a40e
```
