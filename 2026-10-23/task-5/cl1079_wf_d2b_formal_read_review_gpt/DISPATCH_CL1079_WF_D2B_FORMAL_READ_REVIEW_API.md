# 派发 CL1079：Wayformer nuPlan D2-B 正式读取前的跨家族复审（终端调用 OpenAI API，一次）[C01]

Tier 1 - 写错的代价是复审读的不是这份包的确切字节，或回执不能证明送了什么；恢复途径：按包与回执重送一次。本件不改任何研究文件，不连服务器 [N01]。
Action: run [C01]

写于 2026-12-13 12:14，会话「科研（8）」（统筹，Claude 一侧），技能发布 `T5\cl635_skills_release_active` [C02]。
收件：负责人在本机终端新开的 Claude Code 会话 [N01]。别的会话收到本文件：不执行，回复负责人即可 [N01]。

**为什么做** [N01]：D2-B 的下一步是真实打开开发标签表。主对话 11:58 转来负责人的话，大意是这一步要确保万无一失，必要时请 GPT 做一次跨家族复审；这句话我只有转述，没有存快照，所以不当作裁定引用 [N01]。负责人转发本文件，即批准把第 1 节的包与指令送到 OpenAI API；不批准送任何别的文件，不批准任何构建、读取、推送或删除 [N01]。

## 1 要送的东西（第 0 步核对，不符就停）

都在 `D:\Codex\2026-10-23\task-5\cl1079_wf_d2b_formal_read_review_gpt\review_packet\` 下 [N01]：

- 打包脚本 `build_packet_wf_d2b.py` [C01]：把走查、证据清单、设计页、把关件、入口与日序列等 9 个 D2 代码文件、冻结包的标签模块与报告器、`core.py` 与拟合管线的两段、拟合的授权与解锁（只作格式先例）、演练报告与原始输出，共 25 份，逐行编号拼成一份；逐个核摘要，不符即停 [C03]。
- 拼好的包 `PACKET_WF_D2B_FORMAL_READ_REVIEW.md` [C03]。
- 给评审的指令 `INSTRUCTIONS_WF_D2B_FORMAL_READ_REVIEW.md` [C04]：7 个问题，要求逐条给文件与行、严重程度和总判断。

包里没有真值，没有标签数值；有服务器上的路径和账户名 [N01]。

第 0 步 [N01]：核上面三个文件的摘要；在本机重跑一次打包脚本（它发现包已存在且字节相同就只打印摘要，不重写），打印的包摘要必须等于 C03；本派发旁的 CLAIMS 回执末行是 PASS，且记录的摘要等于你收到的字节。任一不符就停。

## 2 要做的事

1. 写一个调用脚本 `call_review.py`，放在 `T5\cl1079_wf_d2b_formal_read_review_gpt\review\` 下，记下它的摘要 [N01]。做法照上一次终审的脚本 [C05]：标准库 urllib，POST 到 OpenAI Responses API，非流式；先 `--dry`（不送、不写），再 `--mock`（在你的临时目录里试保存路径），最后 `--send` [N01]。
2. 请求体只有四个字段 [N01]：
   - `model` = `gpt-6.2-astra` [C06]；
   - `reasoning` = `{"effort": "high"}` [C07]；
   - `instructions` = 指令文件全文；
   - `input` = 包全文。
   两个文件都按字节原样读入。不设输出长度上限 [N01]。
3. 密钥只从环境变量 `OPENAI_API_KEY` 读。不打印，不写进任何文件或输出；环境里没有就停下报告，不要自己找 [N01]。
4. 保存，都在 `review\` 下，独占创建，已存在就停 [N01]：
   - `REVIEW_WF_D2B_FORMAL_READ_GPT.md`：评审回复原文，不改一字；
   - `GPT_RAW_RESPONSE_WF_D2B.json`：接口返回的原始内容；
   - `GPT_RECEIPT_WF_D2B.json`：模型、推理强度、响应编号、状态、包的摘要、指令的摘要、回复原文的摘要、用量、本机时刻（UTC+08:00）。
5. 状态不是 completed：照样保存回复与回执，停下报告，不要自行改指令或拆包重送。只有网络错误（没有拿到响应）可以原样再调一次；再失败就停 [N01]。

## 3 约束

- 只送第 1 节的包与指令，不送别的文件，不加你自己的说明 [N01]。
- 不改包、指令、打包脚本或任何研究文件；不写派发、补丁或修正版 [N01]。
- 不连服务器。不打开名字含 truth、真值、sealed、封存、DEV_TRUTH、confirmation、judgement、own_view 的路径；不打开开发集访问记录 [N01]。
- 不要读回复内容来替我判断；评审意见由「科研（8）」逐条独立判断哪些必须改、哪些次要 [N01]。
- 我自己的判断已在送审前另存，摘要 `892cabe865fbb2c1dd0fdb2e7efb37cfa7db20af78b40b7842c96da1cae6f2a0`；路径不给你，你不需要它 [N01]。
- 看不懂就经负责人问，不要猜 [N01]。

## 4 交付

`review\REPORT_WF_D2B_API_CALL.md`：第 0 步的核对输出、调用脚本的路径与摘要、回执内容、回复原文的路径与摘要。交付后停下 [N01]。

SUPERSEDED-OK GATE_CL1078_D2B_REHEARSAL_ACCEPT_AND_FORMAL_PREP_r2.md 包里收的就是过门通过的这一版

```access
READ   | pc  | T5\cl1079_wf_d2b_formal_read_review_gpt
READ   | pc  | T5\cl997_heldout7b_approval_package\review\call_review.py
WRITE  | pc  | T5\cl1079_wf_d2b_formal_read_review_gpt\review
RUN    | pc  | T5\cl1079_wf_d2b_formal_read_review_gpt\review_packet\build_packet_wf_d2b.py
WRITE  | pc  | T5\cl1079_wf_d2b_formal_read_review_gpt\review_packet\PACKET_WF_D2B_FORMAL_READ_REVIEW.md
FORBID | pc  | T5\cl149_seed2_usability_gate
FORBID | pc  | T5\cl250_womd_eval_ledger_forward
FORBID | 241 | *
FORBID | 142 | *
FORBID | 243 | *
FORBID | 118 | *
```

```claims
C01 | exec | T5\cl1079_wf_d2b_formal_read_review_gpt\review_packet\build_packet_wf_d2b.py | a61793f1e5bcd126f8ef406eb4d4a6c331d7d49a672b541ceea54878dd97779a
C02 | sha | T5\cl635_skills_release_active\ENVIRONMENT.md | e7f47de5d980b02c9c8533fe04da28de0684aaf552092eaa5f5ec2af778ae93c
C03 | sha | T5\cl1079_wf_d2b_formal_read_review_gpt\review_packet\PACKET_WF_D2B_FORMAL_READ_REVIEW.md | 780e9d231844ffc971665abfb54fd8a546165ce62c3c32bffcf5ec3ea7bd664e
C04 | sha | T5\cl1079_wf_d2b_formal_read_review_gpt\review_packet\INSTRUCTIONS_WF_D2B_FORMAL_READ_REVIEW.md | 3b9300ba4f89d77de3647c220cbad38b1c68e3fc3e16e83a361f3ba41ef19eac
C05 | sha | T5\cl997_heldout7b_approval_package\review\call_review.py | 5bae58605181bdf9d0eabf9226631bbead88f71bb6a1c17062923673a359dee6
C06 | line | T5\cl997_heldout7b_approval_package\review\GPT_RECEIPT_7B.json | 5 | contains "gpt-6.2-astra"
C07 | line | T5\cl997_heldout7b_approval_package\review\GPT_RECEIPT_7B.json | 6 | contains "high"
N01 | nocode | 一次接口复审调用的范围、步骤与约束；打包脚本带 exec 声明
```
