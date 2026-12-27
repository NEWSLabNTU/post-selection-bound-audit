# 派发：MTR WOMD 登记页经 OpenAI 接口审一次

Tier 1 - 若有错，审查意见会漏或偏；签字之前都能补 [N01]。
Action: run

写于 2026-12-23 01:16，统筹（Claude 会话）。收件：科研（11）。先调用 research-core。负责人把本件转给你，即同意把第二节的材料发给 OpenAI 接口一次。

对象是主线总表写的登记页 [C01]，负责人要签的就是这一份。签字之前让另一家的模型看一遍。

## 一　只问两件，用英文，不加别的问题

1. Is there any sentence on the page that contradicts the source it cites? Quote the sentence and the source line.
2. Under Annex W, the projection–sign addendum v0.10, contract rows K4 and K5, and reader amendment 02 r5: is there a registered element that the page should state and does not? Name the element, its source line and why it applies here.

另请它列出：为回答这两问还缺哪些材料。不问该不该签，不透露我们任何一方的看法。

## 二　材料

全文放进：

- 登记页，连声明块 [C01]
- MTR 复制方案 v2 [C02]，投影与符号增补 v0.10 [C03]，合同 r3 [C04]
- 读取修订 02 r5 [C05]，修正 03 [C06]

登记页声明块里其余的文件，**只放它绑定的那一行，前后各带两行**，由脚本从原件取出，注明文件和行号。

不许放进去的：

- DenseTNT 的任何读数。声明块绑的文件里可能有，所以上面只取绑定行。带到的前后两行里若有 DenseTNT 的数，就只留绑定行。
- 标签、逐窗文件、私有汇总、服务器地址、账号和密钥。
- 本件、统筹和主线总表的往来文字。

全文材料里带的服务器路径，统一换成 `[server path]`，其余一字不动，并在包头说明。

## 三　怎么发

- 照上次那一套：组包脚本自己写，发送用 `consult.py` [C07] 的办法，模型、推理强度和输出上限都照它。只发一次，不自动重发。
- 新建目录 `T5\cl1337_external_review_mtr_reg\exec\`，请求、回执、答复和用量都留在里面。写之前先查同名文件在不在。
- 密钥只从环境变量取，不写进文件、日志或答复。
- 登记页发出前再算一次摘要。变了就停下告诉我。

## 四　要成立的

|要成立的|护住什么|该拒的例子|
|---|---|---|
|包里每一段都能对回原件的文件和行号，除换掉的服务器路径外逐字相同|不让模型审错字|改一个字，检查必须不过|
|包里没有 DenseTNT 读数、地址、账号、密钥|只限内部的东西不外发|塞进一行带 DenseTNT 数值的文字，检查必须报出|
|发出的字节与检查过的字节相同|检查的就是发出去的|—|

## 五　交付

原样交答复的路径和摘要，附用量。不替主线下判断，不改登记页。主线总表逐条判完，才请负责人签。

你手上的 S5 看守不停；总报第 5 版排在本件后面。

```access
READ | pc | T5\cl1335_mtr_womd_s7_registration
READ | pc | T5\cl858_handoff_wayformer_review_4
READ | pc | T5\cl486_projection_sign_v0_4
READ | pc | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath
READ | pc | T5\cl436_womd_reader_implementation
READ | pc | T5\cl779_wayformer_amendment_03_packing
READ | pc | T5\cl_mainline_mtr_scope_20261221
WRITE | pc | T5\cl1337_external_review_mtr_reg\exec
```

```claims
C01 | sha | T5\cl1335_mtr_womd_s7_registration\REGISTRATION_SUPPLEMENT_MTR_WOMD_S7_20261222.md | 275fcb6611548dd9ed81251b08afa6060ddb9e9c09d5f5fb9e5d81ccc4d802ed
C02 | sha | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 291d9d0d657f4d10c484b7fc323695c7e056d294e4c356cf1c5e444d6cf9653d
C03 | sha | T5\cl486_projection_sign_v0_4\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 3c21d155441b2d16d8fffd126ebc53399ba2f19e590f5030b319d6536d53e57b
C04 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd
C05 | sha | T5\cl436_womd_reader_implementation\s12\records\cl879_merged_amendment\SPEC_WOMD_READER_AMENDMENT_02_r5_CL884_SIGNATURE_CANDIDATE.md | 3f0745eabdc85201bdd2d833b28a21a1702727a2d9195341272537e0ceca26d1
C06 | sha | T5\cl779_wayformer_amendment_03_packing\AMENDMENT_03_WAYFORMER_NUPLAN_v1_0_DRAFT_r10.md | 6dd9cd9f6bf709eb7411301db7fde4d92d42d2dcf8dc5e0c465da15dfd3cf301
C07 | exec | T5\cl_mainline_mtr_scope_20261221\consult.py | 73974bba58d9fe1b1f4bfd7ee6ba2b08b016cf663aec3ed57a4055372533de9c
N01 | nocode | 分级说明
```
