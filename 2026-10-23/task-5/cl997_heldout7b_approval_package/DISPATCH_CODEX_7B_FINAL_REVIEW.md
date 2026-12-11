# 派发：nuPlan 留出集第二轮 7b 批准包的跨家族终审（终端调用 OpenAI API）

Tier 1 - 写错的代价是终审读的不是批准包的确切字节，或回执不能证明送了什么；恢复途径是按包与回执重送一次。本派发不改任何研究文件，不连服务器。
Action: run build_packet_7b.py [C01]
写于 2026-12-06 22:21，会话「留出线7b」（Claude 一侧），skills 发布 `T5\cl635_skills_release_active` [C02]。

**收件：** 负责人在本机终端新开的 Claude Code 会话，会话名「7b终审API调用」[N01]。别的会话收到本文件：不执行，回复负责人即可。

**为什么改道：** Codex 额度已用完，负责人要求改为在终端调用 OpenAI API 做跨家族终审 [C03]。负责人 21:41 要求 7b 批准包整包送 GPT 侧终审，处理完必须改的项再交他签 [C04]。负责人发送本文件，即批准把下面这份包送到 OpenAI API；不批准送任何别的文件，不批准任何构建、读取、推送或删除。[N01]

## 1 要送的东西（第 0 步核对，不符就停）

都在 `D:\Codex\2026-10-23\task-5\cl997_heldout7b_approval_package\review_packet\` 下：[N01]

- 打包脚本 `build_packet_7b.py` [C01]：把批准包 4 份文件、第 8 项草稿、回执汇编、登记 v1.0 全文、v1.1 两份、规格第 85–110 行、冻结入口的 4 个代码文件、三张回执、三份把关记录、推送报告与 CL165 报告第 80–96 行原样逐行编号拼成一份，逐个核摘要，不符即停 [C05]。
- 拼好的包 `PACKET_7B_FINAL_REVIEW.md` [C05]。
- 给评审的指令 `INSTRUCTIONS_7B_FINAL_REVIEW.md` [C06]：7 个问题，要求逐条给文件:行、严重程度与总判断。

第 0 步：核上面三个文件的摘要；在本机重跑一次打包脚本，打印的包摘要必须等于 C05；本派发旁的 CLAIMS 回执末行是 PASS 且记录的摘要等于你收到的字节。任一不符就停。[N01]

## 2 要做的事

1. 写一个调用脚本 `call_review.py`，放在同级的 `review\` 目录下，记下它的摘要。一次调用 OpenAI Responses API：模型 `gpt-6.2-astra`，与本研究此前跨家族终审回执记的模型相同 [C07]；`instructions` 为指令文件全文，`input` 为包全文，两者都按文件字节原样读入。[N01]
2. API 密钥只从环境变量读。不打印、不写进任何文件或输出；环境里没有密钥就停下报告，不要自己找。[N01]
3. 保存，都放在 `review\` 下：[N01]
   - `REVIEW_7B_APPROVAL_PACKAGE_GPT.md`：评审回复的原文，不改一字；
   - `GPT_RECEIPT_7B.json`：模型、响应编号、状态、包的摘要、指令的摘要、回复原文的摘要、用量、本机时刻（UTC+08:00）。
4. 状态不是 completed（例如因长度截断而 incomplete）：照样保存回复与回执，停下报告，不要自行改指令或拆包重送。只有网络错误（没有拿到响应）可以原样再调一次；再失败就停。[N01]

## 3 约束

- 只送第 1 节的包与指令，不送任何别的文件，不加你自己的说明。[N01]
- 不改包、指令、打包脚本或任何研究文件；不写派发、补丁或修正版。[N01]
- 不连服务器。不打开名字含 truth、真值、sealed、封存、DEV_TRUTH、confirmation、judgement 的路径；不打开开发集访问日志。[N01]
- 看不懂就经负责人问，不要猜。[N01]

## 4 交付

`review\REPORT_7B_API_CALL.md`：第 0 步的核对输出、调用脚本的路径与摘要、回执内容、回复原文的路径与摘要。交付后停下；评审意见由「留出线7b」逐条判断。[N01]

```access
READ   | pc | T5\cl997_heldout7b_approval_package
WRITE  | pc | T5\cl997_heldout7b_approval_package\review
RUN    | pc | T5\cl997_heldout7b_approval_package\review_packet\build_packet_7b.py
FORBID | pc | T5\cl149_seed2_usability_gate
FORBID | pc | T5\cl250_womd_eval_ledger_forward
FORBID | 241 | *
FORBID | 142 | *
FORBID | 243 | *
FORBID | 118 | *
```

```claims
C01 | exec | T5\cl997_heldout7b_approval_package\review_packet\build_packet_7b.py | 602212cdc8d8f2071eb2dd0ecd3eb42447237a8e795ca0f677f416ce4418453a
C02 | sha | T5\cl635_skills_release_active\ENVIRONMENT.md | e7f47de5d980b02c9c8533fe04da28de0684aaf552092eaa5f5ec2af778ae93c
C03 | ruling | T5\cl997_heldout7b_approval_package\OWNER_MESSAGE_2026-12-06_2218.txt | 2 | contains "只能在终端调用OpenAI API来跨家族终审"
C04 | ruling | T5\cl996_heldout7b_item08_sizes\OWNER_MESSAGE_2026-12-06_2141.txt | 2 | contains "三项齐了就把 7b 批准包整包送 GPT 侧跨模型族终审，回来处理完必须改的项再交给我签"
C05 | sha | T5\cl997_heldout7b_approval_package\review_packet\PACKET_7B_FINAL_REVIEW.md | b35d37845d79f2eaf1f494d29d155c0e775944043a0057a36f8796f3a27a8259
C06 | sha | T5\cl997_heldout7b_approval_package\review_packet\INSTRUCTIONS_7B_FINAL_REVIEW.md | 77094bd7005e7e418393078e45c16a7899d4caa0b7dfbb7d0aa7f0fc8246b9e2
C07 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\final_review_v2\gpt_receipt.json | 2 | contains "gpt-6.2-astra"
N01 | nocode | scope, steps and constraints of one API review call; the packet builder carries the exec claim
```
