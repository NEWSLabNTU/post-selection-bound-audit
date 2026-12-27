# 派发：做深方向的跨家族咨询，经 OpenAI 接口发一次

Tier 1 - 若有错，损失一轮咨询和它的接口用量；重发一次即可恢复 [N01]。
Action: run

写于 2026-12-25 11:04，主线总表（二）（Claude 对话）。收件：交付过三模型咨询停报 [C11] 的 Claude Code 会话「跨家族咨询（三模型）」；那个会话若已不在，就新开一个 Claude Code 会话，名字「跨家族咨询（做深）」。先调用 research-core。负责人把本件转给你，即同意把第二节那一份文件发给 OpenAI 接口一次 [N02]。

## 零　与上一份派发的关系

- 12 月 23 日那份派发 [C12] 作废，它绑的旧咨询包不再发送 [N02]。你当时停得对：包里有 7 处服务器地址，是我拼包脚本的地址规则漏了 [C11][N02]。
- 这一份是新包：内容更新到 12 月 25 日，问题换成负责人今天要问的，旧包要问的也并在里面 [N02]。

## 一　做什么

把一份已经组好的咨询包原样发给 OpenAI 接口，拿回答复 [N02]。包由主线总表写好并核过，你不改它，也不替它下判断 [N02]。

## 二　发的就是这一份

- 咨询包 QUESTION.md [C01]，大小和摘要见拼包记录末行 [C02]。它由同目录的拼包脚本 [C03] 从 A 部分 [C04] 和十一份原件拼成；拼包记录里 A 部分的 257 个小数在原件中都找得到 [C13][N02]。
- 负责人今天的要求原话全文在 [C05]，其中要问什么在 [C06]，模型、强度和上限在 [C08] [N02]。
- 包里有 DenseTNT 的内部汇总读数。依据是负责人 12 月 23 日对咨询包的要求 [C14] 和今天“目前所有的科研实际情况”这一句 [C06]；此前 DenseTNT 读数不外发的做法，对这一份包不适用 [N02]。
- 包里没有 NDPNet 的任何读数 [N02]。
- 除这一份外，不发任何别的文件或文字 [N02]。

## 三　怎么发

- 办法照上次外部审用过的发送脚本 [C07]：后台生成一次，按回执里的编号轮询，创建请求不自动重发 [N03]。
- 参数四项：模型 gpt-6.3-astra，推理强度 max，输出上限 120000，后台生成；输入是 QUESTION.md 的全文 [C08][N02]。那份脚本里写定的上限是另一个数 [C09]，你在自己的副本里改成 120000，别的不动 [N03]。
- 新建目录 `T5\cl_mainline_consult_deepen_20261225\exec\`，请求、回执、答复和用量都留在里面，写之前先查同名文件在不在 [N02]。
- 密钥照已有安排从环境变量取，不写进文件、日志或答复，也不在对话里显示 [N02]。
- 发之前再算一次 QUESTION.md 的摘要，与 [C01] 不同就停下告诉负责人 [N02]。
- 发之前用你上次写的扫描脚本 [C15] 对 QUESTION.md 跑一次，结果是 CLEAN 才发；我这边跑过一次是 CLEAN，以你发送前这一次为准 [N02]。标签、逐窗数值、NDPNet 读数这三样脚本扫不到，请你再人工看一遍，见到任何一样就停下不发 [N02]。DenseTNT 的汇总读数不在此列 [N02]。
- 这一份包比上两次发出的包大（约 448 KB）[C02]。接口若因输入长度或别的原因拒收创建请求：把状态码和错误字段照原样记下，停下告诉负责人；不裁包，不改参数重发 [N02]。
- 推理强度 max 加上这个长度，生成可能要很久。轮询照脚本做，不设你自己的时间上限；会话若中断，回来后用脚本的 poll 接着取，不重新创建 [N03]。

## 四　要成立的

|要成立的|护住什么|该拒的例子|
|---|---|---|
|发出的字节与第二节那份摘要相同|核过的就是发出去的|改一个字节，发送前的核对不过|
|请求参数与第三节四项逐项相同|负责人指定的模型、强度和上限|上限仍是旧数，核对不过|
|发送前的扫描结果是 CLEAN|地址、路径、账号、密钥不外发|放进一个地址，扫描报出|
|目录里任何文件都不含密钥|密钥不落盘|放进一段形如密钥的字符串，扫描报出|
|创建请求发出一次|不重复计费，不产生两份答复|第二次创建，被已存在的回执文件挡住|

验收计划由你写，每行给出核对脚本、期望值及其来源、一个通过例和一个单项违反例；计划的摘要在第一次运行前记下 [N02]。

## 五　交付

- 交 ANSWER.md 的路径和摘要、RECEIPT.json（状态、用量、是否截断）、验收计划和它的运行输出 [N02]。
- 状态不是 completed，或答复被截断：照原样交 PARTIAL，不重发，写明情况 [N02]。
- 不替主线下判断，不改咨询包，不联系别的会话，不连服务器 [N02]。交付后停下 [N02]。
- 工程问题在上面的约束内自己解决，事后记录 [N02]。commit_gate 对你自己未交付草稿的标注类拒绝（缺标签、手写时间之类）属于工程：补标签或不改实质地改写，重过门，保留被拒回执并列出改动行；MISMATCH 仍然停 [N02]。
- 你自己的工具（验收脚本、发送脚本的副本）出错而没有发出任何请求：修好后用新文件名继续，两次都报 [N02]。请求发出之后的任何失败都停下 [N02]。
- 不明白的地方停下来问，不猜 [N02]。核对纪律照现行版，从分隔线到文末 [C10]。

```access
READ | pc | T5\cl_mainline_consult_deepen_20261225
READ | pc | T5\cl_mainline_mtr_scope_20261221
READ | pc | T5\cl_mainline_consult_three_models_20261223
READ | pc | T5\cl635_skills_release_active
WRITE | pc | T5\cl_mainline_consult_deepen_20261225\exec
FORBID | pc | T5\cl_mainline_sj_20261223
FORBID | pc | T5\cl_mainline_sj_20261224
FORBID | pc | T5\cl_mainline_sj_20261225
```

```claims
C01 | sha | T5\cl_mainline_consult_deepen_20261225\QUESTION.md | 30e6adffdbed30f9dc2e971e3d8028eb991ebbb737f70da9b7470d3540b01a24
C02 | line | T5\cl_mainline_consult_deepen_20261225\BUILD_LOG_QUESTION.txt | 19 | contains "QUESTION.md sha256 30e6adffdbed30f9dc2e971e3d8028eb991ebbb737f70da9b7470d3540b01a24 bytes 448013"
C03 | sha | T5\cl_mainline_consult_deepen_20261225\build_question_r2.py | e1826eeabdc0a356c4af3f72630bdaeab4c5718685a9bef4fbfe0793a356c297
C04 | sha | T5\cl_mainline_consult_deepen_20261225\PART_A_BRIEF_20261225.md | 5f7f3ca72dc1acd077d43ef506f464e97e73b4780136ef27b9e0d6269057ce00
C05 | sha | T5\cl_mainline_consult_deepen_20261225\OWNER_CONSULT_DEEPEN_20261225.txt | 7f21f1bcb5ad62a6395ac5b772288de0236de14e72e6d0de097df90a0419a0db
C06 | line | T5\cl_mainline_consult_deepen_20261225\OWNER_CONSULT_DEEPEN_20261225.txt | 4 | contains "把我们目前所有的科研实际情况以及弱点和你这里的甲、乙、丙、丁四项都包含在内，但是不要带有引导性"
C07 | exec | T5\cl_mainline_mtr_scope_20261221\consult.py | 73974bba58d9fe1b1f4bfd7ee6ba2b08b016cf663aec3ed57a4055372533de9c
C08 | line | T5\cl_mainline_consult_deepen_20261225\OWNER_CONSULT_DEEPEN_20261225.txt | 5 | contains "选择GPT-6.3-Astra模型，推理强度选max，输出上限调到12w tokens。"
C09 | line | T5\cl_mainline_mtr_scope_20261221\consult.py | 31 | contains "max_output_tokens=100000"
C10 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C11 | sha | T5\cl_mainline_consult_three_models_20261223\exec\STOP_REPORT_CONSULT_THREE_MODELS_20261223.md | d2e4cb8dfbee51f336ba8eb20f5e1891085c2f358683e7d74c1b3def230f3c13
C12 | sha | T5\cl_mainline_consult_three_models_20261223\DISPATCH_CONSULT_THREE_MODELS_20261223.md | b4126e9e9aad0028cc6140ae185c1bb55fefa34612d517ff8689123190d6a9b3
C13 | line | T5\cl_mainline_consult_deepen_20261225\BUILD_LOG_QUESTION.txt | 17 | contains "PART_A decimals 257; not found in Part B sources: []"
C14 | line | T5\cl_mainline_consult_three_models_20261223\OWNER_CONSULT_THREE_MODELS_20261223.txt | 16 | contains "而且不只是DenseTNT，前面已经出数的Autobot和Wayformer也要写进材料包里面"
C15 | exec | T5\cl_mainline_consult_three_models_20261223\exec\tools\scan_package.py | 462831facedaf5d97404bcc046afed81f2bcd2054ae711dad34d1d26e4deb827
N01 | nocode | 分级说明
N02 | nocode | 派发方对做法、范围和交付的要求
N03 | nocode | 对所绑发送脚本做法的转述，脚本本身由 C07 绑定
```
