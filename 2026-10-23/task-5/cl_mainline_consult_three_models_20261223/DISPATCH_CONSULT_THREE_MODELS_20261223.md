# 派发：三模型读数的跨家族咨询，经 OpenAI 接口发一次

Tier 1 - 若有错，损失一轮咨询和它的接口用量；重发一次即可恢复 [N01]。
Action: run

写于 2026-12-23 12:07，主线总表（二）（Claude 对话）。收件：新开的 Claude Code 会话，名字「跨家族咨询（三模型）」。先调用 research-core。负责人把本件转给你，即同意把第二节那一份文件发给 OpenAI 接口一次 [N02]。

## 一　做什么

把一份已经组好的咨询包原样发给 OpenAI 接口，拿回答复 [N02]。包由主线总表写好并核过，你不改它，也不替它下判断 [N02]。

## 二　发的就是这一份

- 咨询包 QUESTION.md [C01]，大小和摘要见拼包记录末行 [C02]。它由同目录的拼包脚本 [C03] 从 A 部分 [C04] 和八份原件拼成 [N02]。
- 包里有 DenseTNT 的内部汇总读数。这是负责人 12 月 23 日 11:57 的要求，原话全文在 [C05]，其中这一句在 [C06]。此前 DenseTNT 读数不外发的做法，对这一份包不适用 [N02]。
- 除这一份外，不发任何别的文件或文字 [N02]。

## 三　怎么发

- 办法照上次外部审用过的发送脚本 [C07]：后台生成一次，按回执里的编号轮询，创建请求不自动重发 [N03]。
- 参数四项：模型 gpt-6.3-astra，推理强度 max，输出上限 120000，后台生成；输入是 QUESTION.md 的全文 [C08][N02]。那份脚本里写定的上限是另一个数 [C09]，你在自己的副本里改成 120000，别的不动 [N03]。
- 新建目录 `T5\cl_mainline_consult_three_models_20261223\exec\`，请求、回执、答复和用量都留在里面，写之前先查同名文件在不在 [N02]。
- 密钥照已有安排只从环境变量取，不写进文件、日志或答复，也不在对话里显示 [N02]。
- 发之前再算一次 QUESTION.md 的摘要，与 [C01] 不同就停下告诉负责人 [N02]。
- 发之前你自己再扫一遍包：服务器地址、账号、密钥、标签、逐窗数值，见到任何一样就停下不发 [N02]。DenseTNT 的汇总读数不在此列 [N02]。

## 四　要成立的

|要成立的|护住什么|该拒的例子|
|---|---|---|
|发出的字节与第二节那份摘要相同|核过的就是发出去的|改一个字节，发送前的核对不过|
|请求参数与第三节四项逐项相同|负责人指定的模型、强度和上限|上限仍是旧数，核对不过|
|目录里任何文件都不含密钥|密钥不落盘|放进一段形如密钥的字符串，扫描报出|

验收计划由你写，每行给出核对脚本、期望值及其来源、一个通过例和一个单项违反例；计划的摘要在第一次运行前记下 [N02]。

## 五　交付

- 交 ANSWER.md 的路径和摘要、RECEIPT.json（状态、用量、是否截断）、验收计划和它的运行输出 [N02]。
- 状态不是 completed，或答复被截断：照原样交 PARTIAL，不重发，写明情况 [N02]。
- 不替主线下判断，不改咨询包，不联系别的会话，不连服务器 [N02]。交付后停下 [N02]。
- 工程问题在上面的约束内自己解决，事后记录 [N02]。commit_gate 对你自己未交付草稿的标注类拒绝（缺标签、手写时间之类）属于工程：补标签或不改实质地改写，重过门，保留被拒回执并列出改动行；MISMATCH 仍然停 [N02]。
- 不明白的地方停下来问，不猜 [N02]。核对纪律照现行版，从分隔线到文末 [C10]。

```access
READ | pc | T5\cl_mainline_consult_three_models_20261223
READ | pc | T5\cl_mainline_mtr_scope_20261221
READ | pc | T5\cl1337_external_review_mtr_reg\exec
READ | pc | T5\cl635_skills_release_active
WRITE | pc | T5\cl_mainline_consult_three_models_20261223\exec
FORBID | pc | T5\cl_mainline_sj_20261223
```

```claims
C01 | sha | T5\cl_mainline_consult_three_models_20261223\QUESTION.md | c7df7b9c3cd545e067d0ce0adcc8523b4d1ea4cdb68b68f54c76ef3b17dcdf84
C02 | line | T5\cl_mainline_consult_three_models_20261223\BUILD_LOG_QUESTION.txt | 14 | contains "QUESTION.md sha256 c7df7b9c3cd545e067d0ce0adcc8523b4d1ea4cdb68b68f54c76ef3b17dcdf84 bytes 352755"
C03 | sha | T5\cl_mainline_consult_three_models_20261223\build_question.py | c6b0c4d42eaf54957dd4870383eb85c46db2f202308a59cc8b8f2ba8cc63ec2b
C04 | sha | T5\cl_mainline_consult_three_models_20261223\PART_A_BRIEF_20261223.md | 7ac8b10e760768bef7f02b8d4414458828be646cf7ac74b41906d09b246ae362
C05 | sha | T5\cl_mainline_consult_three_models_20261223\OWNER_CONSULT_THREE_MODELS_20261223.txt | 8206110553b0889266e75d6347bdab7537e0192c79565becd8ca7ababd7cc0a9
C06 | line | T5\cl_mainline_consult_three_models_20261223\OWNER_CONSULT_THREE_MODELS_20261223.txt | 16 | contains "而且不只是DenseTNT，前面已经出数的Autobot和Wayformer也要写进材料包里面"
C07 | exec | T5\cl_mainline_mtr_scope_20261221\consult.py | 73974bba58d9fe1b1f4bfd7ee6ba2b08b016cf663aec3ed57a4055372533de9c
C08 | line | T5\cl_mainline_consult_three_models_20261223\OWNER_CONSULT_THREE_MODELS_20261223.txt | 14 | contains "选择GPT-6.3-Astra模型，推理强度max，输出上限12w tokens。"
C09 | line | T5\cl_mainline_mtr_scope_20261221\consult.py | 31 | contains "max_output_tokens=100000"
C10 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
N01 | nocode | 分级说明
N02 | nocode | 派发方对做法、范围和交付的要求
N03 | nocode | 对所绑发送脚本做法的转述，脚本本身由 C07 绑定
```
