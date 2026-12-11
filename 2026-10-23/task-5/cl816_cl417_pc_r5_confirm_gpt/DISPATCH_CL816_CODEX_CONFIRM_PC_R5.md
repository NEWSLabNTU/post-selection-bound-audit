# CL816 派发：GPT 一侧复审——正对照修订稿 r5（r4 处置你 CL814 复审，r5 再改三处措辞）（给 Codex）

级别 1 - 写错的代价是正对照按仍有问题的措辞签字；恢复途径是本复审在任何训练标签打分之前完成，签字前可再改。
Action: read-only
写于 2026-11-30 23:51，CL765 M_Y terminal originals handoff 会话（负责 CL417 审查），skills 发布 `T5\cl635_skills_release_active`，核对纪律 v4 [C01]，提交检查 v5。收件：交付了 `CONFIRM_CL814_CODEX.md` [C02] 的 Codex 会话；不在了就开新会话。写入目标：只新建 `T5\cl816_cl417_pc_r5_confirm_gpt\CONFIRM_CL816_CODEX.md`。

发送条件：负责人把本派发发给你，即批准你照做。

## 0 自你的 CL814 复审以来改了什么

- 审查方对你各项的处置见把关记录 [C03]，据此出 r4 [C04]；负责人同意 r4 的处置 [N01]。
- r5 [C05] 按负责人的意见只改 r4 的三处措辞：第 3 行的写成时点（训练窗口台账已在建，改为"在任何训练标签打分之前写成"）；第 5 节通过行的论文句子改为第 1 节收窄后的那句；第 6 节第一条改为"在这一对拟合上测出了预期方向的删表差异" [N01]。差异见 [C06]。判据与构造不变 [N01]。
- 审查方的封存判断已在送审前写定，摘要前 12 位 `2344bc02bb6c`；它不在本派发列出的路径里，不必找。

## 1 要读的

差异 [C06] 读全文；r5 [C05] 读全文；把关记录 [C03] 与你的 CL814 复审 [C02]；需要时读 r3 到 r4 的变化（r4 [C04] 对 r3 [C07]）与冻结设计 [C08]。第 0 步核本派发旁原名回执以 `RESULT: PASS` 结尾、记的是收到的字节，并核各摘要；不符就停下。不读任何标签、打分输出或台账内容；不打开目录名以 `_s` 结尾或含 `judgement` 的目录。

## 2 要回答的

1. 你在 CL814 提的每一项（1–4 及摘要里关于 r3 第 28 行的路由）[C02]，在 r5 中：RESOLVED、PARTLY 或 NOT，各给文件与行 [N01]。
2. r5 的三处措辞改动是否准确、与第 1 节一致；有没有引入新问题（只报有具体触发条件的）[N01]。
3. 回答以上问题时缺了什么事实。

## 3 交付

`CONFIRM_CL816_CODEX.md`（英文，不超过约 300 词，第一行 `CONFIRMED` 或 `REVISE`），REVISE 逐条给文件与行；然后停下。不提新议题，不建议新增读数或防御性改动。

```claims
C01 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C02 | sha | T5\cl814_cl417_pc_r3_confirm_gpt\CONFIRM_CL814_CODEX.md | 3c9490a9a3eb30aac768d3cec7c6f5b49bac0eec3c22a5079cd077ffc844117b
C03 | sha | T5\cl814_cl417_pc_r3_confirm_gpt\GATE_CL814_CONFIRM.md | d81b6ce7c4e3a72909b7fe5384b9e09d2050efea703da1b67779c19dc59d74f0
C04 | sha | T5\cl799_cl417_positive_control\DESIGN_CL417_POSITIVE_CONTROL_20261130_r4.md | 8d4fdf307b7790bda609a9bca780019cf71d7ece97fccfec94506333e6a5e49d
C05 | sha | T5\cl799_cl417_positive_control\DESIGN_CL417_POSITIVE_CONTROL_20261130_r5.md | a542788e6e994b122f444d73733a0eb6dec548920655c75b3e3fb086ef3413d7
C06 | sha | T5\cl816_cl417_pc_r5_confirm_gpt\DESIGN_PC_r5_vs_r4.diff | 6ff43ea8254f2ec471b8a2da5b714a22434ff61d680d0c37477c7f6391ed88ab
C07 | sha | T5\cl799_cl417_positive_control\DESIGN_CL417_POSITIVE_CONTROL_20261130_r3.md | 1d561d4be94fc426cb8bcd4f305c959508f58efec1e19cff094b835a11390345
C08 | sha | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | bbafc8140b17fb7e997c0bfdaf571cfe43a2966f5f7ca5d9bcf8aea986a0b16e
N01 | nocode | background and questions for the reviewer; they restate rulings and ask for judgement, not what code does
```
