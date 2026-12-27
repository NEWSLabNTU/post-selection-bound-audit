# 派发：尺子复盘的跨家族咨询，经 OpenAI 接口发一次

Tier 1 - 若有错，损失一轮咨询和它的接口用量；重发一次可恢复 [N01]。
Action: run
写于 2026-12-25 15:05，主线总表（二）（Claude 对话）。收件：交付过 `T5\cl_mainline_consult_deepen_20261225\exec\ANSWER.md` 的 Claude Code 会话「跨家族咨询（三模型）」[C01]；那个会话若已不在，就新开一个 Claude Code 会话，名字「跨家族咨询（尺子复盘）」。先调用 research-core [N01]。

## 一　做什么

- 负责人要求复查已正式出数的结果里，并排比较的数是不是同一把尺子量的 [C02]。请把下面的咨询包发给 OpenAI 接口一次，取回答复 [N02]。
- 你不必判断科学内容，不改问题文字，不加自己的分析 [N02]。

## 二　咨询包

由一份问题和六份原件拼成，顺序如下，原件全文照录，每份前加一行标签（Material A 至 F），不写路径 [N03]：

- 问题：`QUESTION_RULER_AUDIT_PART1.md` [C03]
- A　总表（五）[C04]
- B　研究逻辑一页（r2）[C05]
- C　WOMD 分析合同 R3 [C06]
- D　MTR 复现方案 [C07]
- E　nuPlan 留出登记 [C08]
- F　校准菜单审阅稿 [C09]

A、B 含 DenseTNT 的内部汇总读数；负责人已许可咨询包带这类读数发给这个接口，别处不外传 [N03]。

## 三　怎么发

- 参数四项与上一次相同：模型 gpt-6.3-astra，推理强度 max，输出上限 120000，后台生成 [C10]。发送脚本用上次那份的你自己的副本 [C11]。
- 密钥照已有安排从环境变量取，不写进文件、日志或答复，也不在对话里显示 [N04]。
- 发之前用你的扫描脚本 [C12] 对拼好的包跑一次。报出服务器地址、主机名、账号或本机路径时，把那个字段替换成 `<host>`、`<user>`、`<path>` 这类占位，别的字不动，记下每处的材料标签、行号和替换前后的长度，再扫到 CLEAN 才发 [N04]。报出别的种类就停下报告 [N04]。
- 轮询照脚本做，不设你自己的时间上限；会话中断后用脚本的 poll 接着取，不重新创建 [N04]。

## 四　要成立的

|性质|它保护什么|该失败的例子|
|---|---|---|
|包里问题与六份原件除占位替换外逐字节等于原文件 [N05]|咨询看到的是原文|删掉原件一行，比对报出|
|请求参数与第三节四项逐项相同 [N05]|负责人指定的模型、强度和上限|上限改成别的数，核对不过|
|发送前扫描结果是 CLEAN [N05]|地址、路径、账号、密钥不外发|放进一个地址，扫描报出|
|目录里任何文件都不含密钥 [N05]|密钥不落盘|放进一段形如密钥的字符串，扫描报出|

验收计划由你写，摘要在第一次运行前记下 [N05]。

## 五　交付

- 在 `T5\cl_mainline_ruler_audit_20261225\exec\` 下交：ANSWER.md 的路径和摘要、RECEIPT.json（状态、用量、是否截断）、拼包记录（含每处占位替换）、验收计划和运行输出 [N06]。
- 我的判断已另行封存，摘要已交负责人；答复回来后对照 [N06]。
- 交付后停下 [N06]。

```access
READ | pc | T5\cl_mainline_ruler_audit_20261225
READ | pc | T5\cl_mainline_board_dense_20261222
READ | pc | T5\cl_mainline_logic_20261222
READ | pc | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen
READ | pc | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep
READ | pc | T5\cl413_rulings_1635_freeze_heldout
READ | pc | T5\cl_mainline_calibrated_menu_20261222
READ | pc | T5\cl_mainline_consult_deepen_20261225
READ | pc | T5\cl_mainline_mtr_scope_20261221
READ | pc | T5\cl_mainline_consult_three_models_20261223
READ | pc | T5\cl_mainline_owner_20261225
READ | pc | T5\cl635_skills_release_active
WRITE | pc | T5\cl_mainline_ruler_audit_20261225\exec
FORBID | pc | T5\cl_mainline_sj_20261223
FORBID | pc | T5\cl_mainline_sj_20261224
FORBID | pc | T5\cl_mainline_sj_20261225
```

```claims
C01 | sha | T5\cl_mainline_consult_deepen_20261225\exec\ANSWER.md | d58916644aefd3def9740f91d52464bfd569bf9fd56fe3f0c0a1e750dc636c55
C02 | line | T5\cl_mainline_owner_20261225\OWNER_RULER_AUDIT_1457_20261225.txt | 3 | contains "先回去复查和检查看看是否也犯了这个错误"
C03 | sha | T5\cl_mainline_ruler_audit_20261225\QUESTION_RULER_AUDIT_PART1.md | 5c6bcab50943e2c2dfd409e7eb03a155dbf0468774450a6df33bbb596c35079e
C04 | sha | T5\cl_mainline_board_dense_20261222\MAINLINE_BOARD_DENSE_20261222.md | 7319f78c11320798ed697062124839089bc4d5f1682ee20f9e3b9a5894c77c09
C05 | sha | T5\cl_mainline_logic_20261222\RESEARCH_LOGIC_ONEPAGE_20261222_r2.md | c7bcdb204a74b05f3069f8b7051742858b7bc8e60ce93e2d4b68d3e3a7b526e2
C06 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd
C07 | sha | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 291d9d0d657f4d10c484b7fc323695c7e056d294e4c356cf1c5e444d6cf9653d
C08 | sha | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 739332491b7586da4264cdf5fd6f9c10e7c02ea8f970c4970641c2283de76d87
C09 | sha | T5\cl_mainline_calibrated_menu_20261222\MENU_COSINE_20261222.md | 47fb4a845e13d45e5fa06316a1d3e8b8e5c2aa9f170a00866e83f534ff9d562b
C10 | line | T5\cl_mainline_consult_deepen_20261225\DISPATCH_CONSULT_DEEPEN_20261225.md | 28 | contains "模型 gpt-6.3-astra，推理强度 max，输出上限 120000，后台生成"
C11 | exec | T5\cl_mainline_mtr_scope_20261221\consult.py | 73974bba58d9fe1b1f4bfd7ee6ba2b08b016cf663aec3ed57a4055372533de9c
C12 | exec | T5\cl_mainline_consult_three_models_20261223\exec\tools\scan_package.py | 462831facedaf5d97404bcc046afed81f2bcd2054ae711dad34d1d26e4deb827
N01 | nocode | 本件的定级、收件
N02 | nocode | 任务范围
N03 | nocode | 咨询包的组成与 DenseTNT 读数的许可范围
N04 | nocode | 发送办法、密钥、扫描与占位替换、轮询
N05 | nocode | 要成立的性质与验收计划归属
N06 | nocode | 交付物、封存判断的摘要、交付后停下
```
