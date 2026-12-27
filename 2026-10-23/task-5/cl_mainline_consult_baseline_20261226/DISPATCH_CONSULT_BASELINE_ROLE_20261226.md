# 派发：基线角色的跨家族咨询，经 OpenAI 接口发一次

Tier 1 - 若有错，损失一轮咨询和它的接口用量；重发一次可恢复 [N01]。
Action: run
写于 2026-12-26 00:03，主线总表（二）（Claude 对话）。收件：交付过 `T5\cl_mainline_consult_strengthen_20261225\exec\ANSWER.md` 的 Claude Code 会话 [C01]；那个会话若已不在，就新开一个 Claude Code 会话，名字「跨家族咨询（基线角色）」。先调用 research-core [N01]。

## 一　做什么

- 负责人提出，这个问题可以再经 OpenAI 接口问一次 [C02]。请把下面的咨询包发给接口一次，取回答复 [N02]。
- 你不必判断科学内容，不改问题文字，不加自己的分析 [N02]。

## 二　咨询包

由一份问题和八份原件拼成，顺序如下，原件全文照录，每份前加一行标签（Material A 至 H），不写路径 [N03]：

- 问题：`QUESTION_BASELINE_ROLE.md` [C03]
- A　总表（六）第二版 [C04]
- B　总表（五）[C05]
- C　研究逻辑一页（r2）[C06]
- D　WOMD 分析合同 R3 [C07]
- E　各臂定义的代码之一，`materials\cl298_core.py` [C08]
- F　各臂定义的代码之二，`materials\cl259_core.py` [C09]
- G　负责人 12 月 25 日深夜的第一段话 [C10]
- H　负责人 12 月 25 日深夜的第二段话 [C14]

问题、A、B 含 DenseTNT 的内部汇总读数；负责人已许可咨询包带这类读数发给这个接口，别处不外传 [N03]。

## 三　怎么发

- 参数四项与前几次相同：模型 gpt-6.3-astra，推理强度 max，输出上限 120000，后台生成 [C11]。发送脚本用上次那份的你自己的副本 [C12]。
- 密钥照已有安排从环境变量取，不写进文件、日志或答复，也不在对话里显示 [N04]。
- 发之前用你的扫描脚本 [C13] 对拼好的包跑一次。报出服务器地址、主机名、账号或本机路径时，把那个字段替换成 `<host>`、`<user>`、`<path>` 这类占位，别的字不动，记下每处的材料标签、行号和替换前后的长度，再扫到 CLEAN 才发 [N04]。报出别的种类就停下报告 [N04]。
- 轮询照脚本做，不设你自己的时间上限；会话中断后用脚本的 poll 接着取，不重新创建 [N04]。
- 接口若因输入长度拒收：整份去掉 Material E 和 F，在包的最前面加一行 `Materials E and F omitted for length.`，重发一次，并在交付里写明；再被拒就停下报告，不自行删别的 [N04]。

## 四　要成立的

|性质|它保护什么|该失败的例子|
|---|---|---|
|包里问题与各份原件除占位替换外逐字节等于原文件 [N05]|咨询看到的是原文|删掉原件一行，比对报出|
|请求参数与第三节四项逐项相同 [N05]|负责人指定的模型、强度和上限|上限改成别的数，核对不过|
|发送前扫描结果是 CLEAN [N05]|地址、路径、账号、密钥不外发|放进一个地址，扫描报出|
|目录里任何文件都不含密钥 [N05]|密钥不落盘|放进一段形如密钥的字符串，扫描报出|

验收计划由你写，摘要在第一次运行前记下 [N05]。

## 五　交付

- 在 `T5\cl_mainline_consult_baseline_20261226\exec\` 下交：ANSWER.md 的路径和摘要、RECEIPT.json（状态、用量、是否截断）、拼包记录（含每处占位替换，以及有没有去掉 Material E 和 F）、验收计划和运行输出 [N06]。
- 我的判断已另行封存，摘要已交负责人；答复回来后对照 [N06]。
- 答复是据含 DenseTNT 内部读数的包写的，与总表同级保护，不外传 [N06]。
- 交付后停下 [N06]。

```access
READ | pc | T5\cl_mainline_consult_baseline_20261226
READ | pc | T5\cl_mainline_board6_20261225
READ | pc | T5\cl_mainline_board_dense_20261222
READ | pc | T5\cl_mainline_logic_20261222
READ | pc | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen
READ | pc | T5\cl_mainline_owner_20261225
READ | pc | T5\cl_mainline_ruler_audit_20261225
READ | pc | T5\cl_mainline_mtr_scope_20261221
READ | pc | T5\cl_mainline_consult_three_models_20261223
READ | pc | T5\cl_mainline_consult_strengthen_20261225
READ | pc | T5\cl635_skills_release_active
WRITE | pc | T5\cl_mainline_consult_baseline_20261226\exec
FORBID | pc | T5\cl_mainline_sj_20261223
FORBID | pc | T5\cl_mainline_sj_20261224
FORBID | pc | T5\cl_mainline_sj_20261225
```

```claims
C01 | sha | T5\cl_mainline_consult_strengthen_20261225\exec\ANSWER.md | 2c6b653ebb0b2ef56c814a2cfb4e13d64968358491aa386a7f031d01ebfe80e8
C02 | line | T5\cl_mainline_owner_20261225\OWNER_N6_BASELINE_ROLE_2351_20261225.txt | 9 | contains "也可以拿去在问询一次openai api"
C03 | sha | T5\cl_mainline_consult_baseline_20261226\QUESTION_BASELINE_ROLE.md | bbcaf44cf30fef5bce49d5c3d7f039b393c960dc1aa68daf607c869de8e30d48
C04 | sha | T5\cl_mainline_board6_20261225\MAINLINE_BOARD_6_20261225_r2.md | 8ec2c9c39402e90334ae2792e50fd11d5df0966a4b961f99c4c4e1cef3276c7e
C05 | sha | T5\cl_mainline_board_dense_20261222\MAINLINE_BOARD_DENSE_20261222.md | 7319f78c11320798ed697062124839089bc4d5f1682ee20f9e3b9a5894c77c09
C06 | sha | T5\cl_mainline_logic_20261222\RESEARCH_LOGIC_ONEPAGE_20261222_r2.md | c7bcdb204a74b05f3069f8b7051742858b7bc8e60ce93e2d4b68d3e3a7b526e2
C07 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd
C08 | sha | T5\cl_mainline_consult_baseline_20261226\materials\cl298_core.py | 9fd6ea7099520865658a11ed7e69f6f1ea9faf876ed0be0392ec96b2d83a4468
C09 | sha | T5\cl_mainline_consult_baseline_20261226\materials\cl259_core.py | cbd7725a2a193e5c922b9d16951b07b9d937097992de75c05d666c466d319bae
C10 | sha | T5\cl_mainline_owner_20261225\OWNER_SELECTOR_STANDARD_AND_NUPLAN_ORIGIN_2332_20261225.txt | f5cce37e85981fbfcf80930237f75fc745fad27a2dfb118f1523a66144ee4efa
C11 | line | T5\cl_mainline_ruler_audit_20261225\DISPATCH_CONSULT_RULER_AUDIT_20261225.md | 28 | contains "模型 gpt-6.3-astra，推理强度 max，输出上限 120000，后台生成"
C12 | exec | T5\cl_mainline_mtr_scope_20261221\consult.py | 73974bba58d9fe1b1f4bfd7ee6ba2b08b016cf663aec3ed57a4055372533de9c
C13 | exec | T5\cl_mainline_consult_three_models_20261223\exec\tools\scan_package.py | 462831facedaf5d97404bcc046afed81f2bcd2054ae711dad34d1d26e4deb827
C14 | sha | T5\cl_mainline_owner_20261225\OWNER_N6_BASELINE_ROLE_2351_20261225.txt | f9f85f1f9062d9f0212fb3f93212590b67e34607923145f355de33a4fec681e3
N01 | nocode | 本件的定级、收件
N02 | nocode | 任务范围
N03 | nocode | 咨询包的组成与 DenseTNT 读数的许可范围
N04 | nocode | 发送办法、密钥、扫描与占位替换、轮询、输入过长时的处置
N05 | nocode | 要成立的性质与验收计划归属
N06 | nocode | 交付物、封存判断、答复的保护级别、交付后停下
```
