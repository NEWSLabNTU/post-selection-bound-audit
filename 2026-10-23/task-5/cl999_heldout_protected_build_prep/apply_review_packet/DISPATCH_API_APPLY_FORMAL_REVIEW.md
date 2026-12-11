# 派发：留出集 7b 无标签套用正式运行的跨模型族终审（终端调用 OpenAI API）

Tier 1 - 写错的代价是终审读的不是包的确切字节，或回执不能证明送了什么；恢复途径是按包与回执重送一次。本派发不改任何研究文件，不连服务器。
Action: run build_packet_apply.py [C01]
写于 2026-12-08 11:34，会话「留出线7b」。[N01]

**收件：** 负责人在本机终端新开的 Claude Code 会话，会话名「套用终审API调用」。别的会话收到本文件：不执行，回复负责人即可。[N01]

**为什么送：** 负责人要求把套用正式运行的 WALK、EVIDENCE 和派发送 GPT 侧跨模型族审 [C02]。负责人发送本文件，即批准把下面这份包送到 OpenAI API。[N01]

## 1 要送的东西（第 0 步核对，不符就停）

都在 `D:\Codex\2026-10-23\task-5\cl999_heldout_protected_build_prep\apply_review_packet\` 下：[N01]

- 打包脚本 `build_packet_apply.py` [C01]：把 WALK、EVIDENCE、派发 CL999F、r3 驱动、载入器、r2 到 r3 的差异、真实配置、两份执行方交付、预接与标签前模块、读取隔离模块，以及登记、补充登记、暴露设计、7b 资格凭据、cl449 监督程序与报告的相关行、负责人 12-07 13:03 的消息，逐行编号原样拼成一份。[N01]
- 拼好的包 `PACKET_APPLY_FORMAL_REVIEW.md` [C03]。[N01]
- 给评审的指令 `INSTRUCTIONS_APPLY_FORMAL_REVIEW.md` [C04]：7 个问题，要求逐条给文件:行、严重程度与总判断。[N01]

第 0 步：核上面三个文件的摘要；在临时目录重跑一次打包脚本（`python3 -I build_packet_apply.py <T5 根> <临时目录>/P.md`），打印的包摘要必须等于 C03；本派发旁的 CLAIMS 回执末行是 PASS 且记录的摘要等于你收到的字节。任一不符就停。[N01]

## 2 要做的事

1. 调用脚本照上次 7b 终审的 `call_review.py` [C05] 写一份，放在同级 `review\` 目录下，只改包、指令和输出文件名，记下它的摘要。一次调用 OpenAI Responses API：模型与上次回执记的相同，`gpt-6.2-astra` [C06]；`instructions` 为指令全文，`input` 为包全文；推理强度与上次相同，取 high [C07]。[N01]
2. API 密钥只从环境变量读。不打印、不写进任何文件或输出；环境里没有密钥就停下报告，不要自己找。[N01]
3. 保存，都放在 `review\` 下：[N01]
   - `REVIEW_APPLY_FORMAL_GPT.md`：评审回复的原文，不改一字；
   - `GPT_RECEIPT_APPLY_FORMAL.json`：模型、响应编号、状态、包摘要、指令摘要、回复原文摘要、用量、本机时刻（UTC+08:00）。
4. 状态不是 completed（例如因长度截断而 incomplete）：照样保存回复与回执，停下报告，不要自行改指令或拆包重送。只有网络错误（没有拿到响应）可以原样再调一次；再失败就停。[N01]

## 3 约束

- 只送第 1 节的包与指令，不送任何别的文件，不加你自己的说明。[N01]
- 不改包、指令、打包脚本或任何研究文件；不写派发、补丁或修正版。[N01]
- 不连服务器。不打开名字含 truth、真值、sealed、封存、DEV_TRUTH、confirmation、judgement 的路径；不打开开发集访问日志。[N01]
- 看不懂就经负责人问，不要猜。[N01]

## 4 交付

`review\REPORT_APPLY_API_CALL.md`：第 0 步的核对输出、调用脚本的路径与摘要、回执内容、回复原文的路径与摘要。交付后停下；评审意见由「留出线7b」逐条判断。[N01]

```access
READ   | pc  | T5\cl999_heldout_protected_build_prep
READ   | pc  | T5\cl965_heldout7b_apply_entry\exec
READ   | pc  | T5\cl949_heldout_v1_1_scripts\exec_r2
READ   | pc  | T5\cl943_keyan2_heldout_v1_1_freeze
READ   | pc  | T5\cl413_rulings_1635_freeze_heldout
READ   | pc  | T5\cl410_rulings_1539_freeze_exposure
READ   | pc  | T5\cl997_heldout7b_approval_package
READ   | pc  | T5\cl449_heldout_blind_fit_entry
WRITE  | pc  | T5\cl999_heldout_protected_build_prep\apply_review_packet\review
```

```claims
C01 | exec | T5\cl999_heldout_protected_build_prep\apply_review_packet\build_packet_apply.py | 77f399e1b62c61e7a53b6837e011a270527170ba124ca5ebdef60bb344ce9795
C02 | ruling | T5\cl999_heldout_protected_build_prep\OWNER_MESSAGE_2026-12-08_0835.txt | 2 | contains "要送，开始吧"
C03 | sha | T5\cl999_heldout_protected_build_prep\apply_review_packet\PACKET_APPLY_FORMAL_REVIEW.md | 20787ac3611c52f64d1fe65eaa03ce4021b84df12c80df418db651a0085ffc8b
C04 | sha | T5\cl999_heldout_protected_build_prep\apply_review_packet\INSTRUCTIONS_APPLY_FORMAL_REVIEW.md | 5920a270cb1a541a25e53d46b62262aef79fdc75f41327b8042201467b5c09cb
C05 | sha | T5\cl997_heldout7b_approval_package\review\call_review.py | 5bae58605181bdf9d0eabf9226631bbead88f71bb6a1c17062923673a359dee6
C06 | line | T5\cl997_heldout7b_approval_package\review\GPT_RECEIPT_7B.json | 39 | contains "gpt-6.2-astra"
C07 | output | T5\cl997_heldout7b_approval_package\review\GPT_RECEIPT_7B.json | regex .reasoning_effort_requested.: .high. | exactly 1
N01 | nocode | API review dispatch: what is sent, how, constraints and delivery
```
