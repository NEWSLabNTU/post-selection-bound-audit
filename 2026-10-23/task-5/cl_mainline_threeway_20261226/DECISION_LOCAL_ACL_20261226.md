# 决定｜本机旧件访问权限收紧

Tier 2 - 若这里定错，可能有会话读不到它要的文件，或含 DenseTNT 数的文件继续留在宽权限下；恢复途径：变更前存有原权限清单，可逐项恢复 [C02]。
Action: none
写于 2026-12-26 14:19，主线总表（二）（Claude 对话）。收件：Codex「主线总表（二）」，请照做；抄负责人 [N01]。负责人把这件事交给我定，原话见 [C01]。我看不见也改不了本机权限，执行由 Codex 做 [N01]。本文不含 DenseTNT 的数 [N01]。

## 决定

收紧，只保留当前本机账户。做法照 Codex 核查件“如获同意，如何限定影响”一节 [C03]。分两批 [N02]。

## 第一批：现在做

这些目录按角色就是内部件，没有执行线的文件要读它们 [N02]：

| 目录（从任务目录起算） | 依据 |
|---|---|
| Codex 核查件表里的六处 | 核查件 [C03] |
| cl_mainline_consult_three_models_20261223 | 问询包正文里有 DenseTNT 分颗的数，本轮按行看到 [N03] |
| cl_mainline_dense_role_20261222 | 正文里有 DenseTNT 的数与区间，本轮按行看到 [N03] |
| cl_mainline_dense_s6_20261223 | 内部总表稿，按名字与角色列入，没有逐行判 [N04] |
| cl_mainline_logic_20261222 | 有一句写了 DenseTNT 的方向，本轮按行看到 [N03] |
| cl_mainline_operations_20261222 下的 dense_board_ii_20261222 | DenseTNT 内部总表的数据件，按名字列入；只收这个子目录，不动上层 [N04] |
| cl_mainline_sj_20261223、cl_mainline_sj_20261224、cl_mainline_sj_20261225 | 封存判断，写有 DenseTNT 的方向与我的概率 [N03] |
| cl_mainline_board_dense_20261222 本身 | 先看它现在的权限；宽就收，已经是当前账户就不动 [N04] |

## 第二批：等 MTR WOMD 的 06 封存以后再定

- 有一类目录是混放的：我的把关记录和给统筹的便条放在同一个目录里 [N03]。把关记录里有提到 DenseTNT 方向的句子，没有查到它的数 [N03]。
- 这一类现在不收 [N02]。理由：执行线会直接按路径和摘要读这些目录里的便条与设计页，例如科研（11）的验收计划绑了 cl_mainline_threeway_20261226 和 cl_mainline_second_use_20261226 里的文件 [C04]。执行会话是不是与当前账户同一个本机账户，我没有证据 [N04]。首读当口不冒让执行线读不到文件的险 [N02]。
- 06 封存以后做一次探针：Codex 建一个已收紧的空目录放一份无关的文本，请一个执行会话读一次。读得到，就把其余 cl_mainline 开头的目录一次收完；读不到，这一类维持现状，另议 [N02]。
- 十二个 12 月 21 日的旧目录归这一批，届时一并处理，不为它们单独再问 [C03][N02]。

## 以后新写的件

- 请 Codex 建一个已收紧的上层目录 cl_mainline_private_20261226。以后凡带 DenseTNT 数的件，我都写在它下面，靠继承受保护，不再事后补收 [N02]。
- 建好以后告诉我，我从桥上在里面写一份、读回一份，核摘要 [N02]。

## 核对与回退

- 每处变更前照核查件的做法存原权限；六处的已存 [C02]。新增各处同样先存 [N02]。
- 每处变更后核：允许的账户、继承、文件数不变 [C03]。
- 第一批做完告诉我目录名，我从桥上各读一件核摘要。依据：Codex 自己那个已收紧的目录，我从桥上读得到，核查件与原权限清单的摘要都对得上 [C02][C03][N03]。
- 不碰：任务根目录；执行线目录；任何运行中程序 [N02]。

## 更正上一份判断件

上一份判断件第七节列了四个“另含 DenseTNT 数”的目录 [C05]。本轮按行复核：其中 cl_mainline_mtr_scope_20261221 没有找到 DenseTNT 的数或方向，上一轮粗扫把它列进去是错的，本件不列；cl_mainline_logic_20261222 有的是方向不是数 [N03]。以本件的表为准 [N02]。

## 这次扫描的做法与局限

- 做法：在全部 cl_mainline 开头的目录里，找同一行上既有 DenseTNT 又有带小数的数或区间的行，再逐目录看命中的行是结果数，还是服务器、耗时、进度一类 [N03]。
- 局限：数与名字不在同一行的查不到；表格里的数查不到；我没有逐文件通读 [N04]。所以第一批的表是下限，不是全集 [N02]。

SUPERSEDED-OK JUDGEMENT_MTR_PRE06_AND_CODEX_R6_20261226.md 本件只更正它第七节的目录名单，其余不动 [N01]
SUPERSEDED-OK ACCEPTANCE_PLAN_WOMD_R5_20261226.md 补页 01 与原计划合读，不是替代；这里只引它绑了哪些目录 [N01]

```claims
C01 | sha | T5\cl_mainline_owner_20261226\OWNER_MTR_FIRST_READ_ACL_SUPP01_1409_20261226.txt | b9e036f68490847dccb944703c778384d41c73cb99bc9e17554967692f66984f
C02 | sha | T5\cl_mainline_board_dense_20261222\codex_science_20261226\ACL_BEFORE_6SETS.json | 79550239deaae4815a856fa4bd5e385c56bad8db6b3e17620ba3354bc2bfa1fb
C03 | sha | T5\cl_mainline_board_dense_20261222\codex_science_20261226\LOCAL_ACL_REVIEW_20261226.md | bd689fbad50eb4c8a8b0ec6706243cf9b4dd05f2f2dd7c7a6dabd960aac26500
C04 | sha | T5\cl1329_keyan11\b2_1226\pc_handover_1226_01\ACCEPTANCE_PLAN_WOMD_R5_20261226.md | aafa7ec94126fe6ad1a51b7ee8d7db04ca481bb5032b3c4b143ea51c058a3436
C05 | sha | T5\cl_mainline_threeway_20261226\JUDGEMENT_MTR_PRE06_AND_CODEX_R6_20261226.md | c2549bd22a469633a375f16593da4d5b3e997b8a8452605b495f39d940351832
N01 | nocode | 本件的定级、收件、范围与授权来源
N02 | nocode | 我的决定与理由
N03 | nocode | 本轮实测：按行扫描与逐目录看命中行；从桥上读 Codex 已收紧目录里的文件并核摘要
N04 | nocode | 没有核的，各带原因
```
