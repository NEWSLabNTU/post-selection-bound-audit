# 派发：机制读取设计页的跨家族复核，经 OpenAI 接口发一次

Tier 1 - 若有错，损失一轮咨询和它的接口用量；重发一次可恢复 [N01]。
Action: run
写于 2026-12-26 10:09，主线总表（二）（Claude 对话）。收件：交付过 `T5\cl_mainline_consult_baseline_20261226\exec\ANSWER.md` 的 Claude Code 会话 [C01]；那个会话若已不在，就新开一个 Claude Code 会话，名字「跨家族复核（机制读取设计）」。先调用 research-core [N01]。

## 一　做什么

- 统筹建议设计页送一次跨家族复核 [C02]。请把下面的咨询包发给接口一次，取回答复 [N02]。
- 你不必判断科学内容，不改问题文字，不加自己的分析 [N02]。

## 二　咨询包

由一份问题和六份原件拼成，顺序如下，原件全文照录，每份前加一行标签（Material A 至 F），不写路径 [N03]：

- 问题：`QUESTION_SECOND_USE_DESIGN.md` [C03]
- A　机制读取设计页第二版 [C04]
- B　总表（六）第三版 [C05]
- C　WOMD 分析合同 R3 [C06]
- D　各臂定义的代码之一，`cl298_core.py` [C07]
- E　各臂定义的代码之二，`cl259_core.py` [C08]
- F　负责人 12 月 26 日同意这一步时的原话 [C09]

问题和 B 含 DenseTNT 的内部汇总读数；负责人已许可咨询包带这类读数发给这个接口，别处不外传 [N03]。

## 三　怎么发

- 参数四项与前几次相同：模型 gpt-6.3-astra，推理强度 max，输出上限 120000，后台生成 [C10]。发送脚本用上次那份的你自己的副本 [C11]。
- 密钥照已有安排从环境变量取，不写进文件、日志或答复，也不在对话里显示 [N04]。
- 发之前用你的扫描脚本 [C12] 对拼好的包跑一次。报出服务器地址、主机名、账号或本机路径时，把那个字段替换成 `<host>`、`<user>`、`<path>` 这类占位，别的字不动，记下每处的材料标签、行号和替换前后的长度，再扫到 CLEAN 才发 [N04]。报出别的种类就停下报告 [N04]。
- 轮询照脚本做，不设你自己的时间上限；会话中断后用脚本的 poll 接着取，不重新创建 [N04]。
- 接口若因输入长度拒收：整份去掉 Material D 和 E，在包的最前面加一行 `Materials D and E omitted for length.`，重发一次，并在交付里写明；再被拒就停下报告，不自行删别的 [N04]。

## 四　要成立的

|性质|它保护什么|该失败的例子|
|---|---|---|
|包里问题与各份原件除占位替换外逐字节等于原文件 [N05]|复核看到的是原文|删掉原件一行，比对报出|
|请求参数与第三节四项逐项相同 [N05]|指定的模型、强度和上限|上限改成别的数，核对不过|
|发送前扫描结果是 CLEAN [N05]|地址、路径、账号、密钥不外发|放进一个地址，扫描报出|
|目录里任何文件都不含密钥 [N05]|密钥不落盘|放进一段形如密钥的字符串，扫描报出|

验收计划由你写，摘要在第一次运行前记下 [N05]。

## 五　交付

- 在 `T5\cl_mainline_consult_second_use_20261226\exec\` 下交：ANSWER.md 的路径和摘要、RECEIPT.json（状态、用量、是否截断）、拼包记录（含每处占位替换，以及有没有去掉 Material D 和 E）、验收计划和运行输出 [N06]。
- 我的判断已另行封存，摘要已交负责人；答复回来后对照 [N06]。
- 答复是据含 DenseTNT 内部读数的包写的，与总表同级保护，不外传 [N06]。
- 交付后停下 [N06]。

```access
READ | pc | T5\cl_mainline_consult_second_use_20261226
READ | pc | T5\cl_mainline_second_use_20261226
READ | pc | T5\cl_mainline_board6_20261225
READ | pc | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen
READ | pc | T5\cl_mainline_owner_20261226
READ | pc | T5\cl_mainline_consult_baseline_20261226
READ | pc | T5\cl_mainline_ruler_audit_20261225
READ | pc | T5\cl_mainline_mtr_scope_20261221
READ | pc | T5\cl_mainline_consult_three_models_20261223
READ | pc | T5\cl635_skills_release_active
WRITE | pc | T5\cl_mainline_consult_second_use_20261226\exec
FORBID | pc | T5\cl_mainline_sj_20261223
FORBID | pc | T5\cl_mainline_sj_20261224
FORBID | pc | T5\cl_mainline_sj_20261225
```

```claims
C01 | sha | T5\cl_mainline_consult_baseline_20261226\exec\ANSWER.md | df9520bad1de7ac4af9c059e66952fe91c590a703808b44e075af2f06cd537bf
C02 | line | T5\cl_mainline_owner_20261226\COORDINATOR_MSG_1003_20261226.txt | 5 | contains "建议设计页送一次跨家族复核，材料包请你写"
C03 | sha | T5\cl_mainline_consult_second_use_20261226\QUESTION_SECOND_USE_DESIGN.md | f41218ed5c80f89d92e489e8fadaefaae97116dde970decf398c6fb4c02f85df
C04 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r2.md | ca9e459fd23927192c359b66126fef4552fbf54d5d850f74d9c26dbcc27cd76f
C05 | sha | T5\cl_mainline_board6_20261225\MAINLINE_BOARD_6_20261226_r3.md | c9f0eee47e8bf690ffdd18d9925ff48e02e47cc2dd2ea9594be39d3cf59fffed
C06 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd
C07 | sha | T5\cl_mainline_consult_baseline_20261226\materials\cl298_core.py | 9fd6ea7099520865658a11ed7e69f6f1ea9faf876ed0be0392ec96b2d83a4468
C08 | sha | T5\cl_mainline_consult_baseline_20261226\materials\cl259_core.py | cbd7725a2a193e5c922b9d16951b07b9d937097992de75c05d666c466d319bae
C09 | sha | T5\cl_mainline_owner_20261226\OWNER_COMPARATOR_SECOND_USE_BOARD_0044_20261226.txt | c3955afd23b0a19e81b046d344823792d56e44f2a735349a089c99e45acc1dbc
C10 | line | T5\cl_mainline_ruler_audit_20261225\DISPATCH_CONSULT_RULER_AUDIT_20261225.md | 28 | contains "模型 gpt-6.3-astra，推理强度 max，输出上限 120000，后台生成"
C11 | exec | T5\cl_mainline_mtr_scope_20261221\consult.py | 73974bba58d9fe1b1f4bfd7ee6ba2b08b016cf663aec3ed57a4055372533de9c
C12 | exec | T5\cl_mainline_consult_three_models_20261223\exec\tools\scan_package.py | 462831facedaf5d97404bcc046afed81f2bcd2054ae711dad34d1d26e4deb827
N01 | nocode | 本件的定级、收件
N02 | nocode | 任务范围
N03 | nocode | 咨询包的组成与 DenseTNT 读数的许可范围
N04 | nocode | 发送办法、密钥、扫描与占位替换、轮询、输入过长时的处置
N05 | nocode | 要成立的性质与验收计划归属
N06 | nocode | 交付物、封存判断、答复的保护级别、交付后停下
```
