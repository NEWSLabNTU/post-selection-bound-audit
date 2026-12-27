# 停止报告 CL1017-02：交付稿第二次过闸出现 NO MATCH（C86），按补充第 63 行停下 [C02]

Tier 1 - 若判错，交付晚一轮，或一条写错的声明随交付发出；恢复靠统筹定修法后重过闸。本件不读标签，也不改任何服务器状态 [C01][N01]。
Action: none
Inputs: 交付稿与它两次过闸的回执；r3 草稿第一次过闸的回执；commit_gate.py；诊断脚本的输出 [C03][C04][C05]。下游：统筹定 C86、C72 的修法，以及 r3 第一次被拒算不算 MISMATCH。

2026-12-11 20:43，「NDPNet 和 DenseTNT 训练准备（2）」执行会话写。时间为 UTC+08。

## 1 发生了什么

- **规则：** 补充 02 第 63 行写明，过闸出现 MISMATCH 仍须停下 [C02]。commit_gate 对不符的声明打印的是 NO MATCH，不打印 MISMATCH 这个词 [C06]。所以我把 NO MATCH 当作 MISMATCH。
- **交付稿：** `DELIVERY_CL1017_02_WITHDRAW_08LEDGER_R3_20261211.md` 没有交出 [C03]。
- **第一次过闸：** REFUSE，2 处标注问题；没有 NO MATCH，也没有失败的声明 [C07]。我补了标签，并在文中列出改动行。
- **第二次过闸：** REFUSE，1 处：C86 NO MATCH [C08]。
  - C86 声称第一次的回执里没有 MISMATCH 一词，写法是对词 MISMATCH 计数，要求 0。
  - 实际计数为 1 [C20]。这一行是 C72 回显我自己写的正则文本，在回执第 79 行 [C18]。
  - 同一份回执里，以 NO MATCH 结尾的行为 0，失败的声明为 0 [C07][C19]。
- **原因：** C86 背后的事实成立（第一次被拒没有失败的声明），但这条声明的写法错了：它检查了一个 commit_gate 不会打印的词 [C06]。
  - C72 用同样的写法检查 r3 第一次过闸的回执，得 0 而通过；它同样没有检查它说要检查的东西 [C09]。
- **我没做的事：** 没有改 C86 再过闸。

## 2 r3 草稿第一次被拒，也请统筹定性

- r3 草稿第一次过闸的回执里有 C92 ERROR，记为一条失败的声明（claim C92 failed）[C09]。
- 原因是 claims 行里的竖线没转义，闸解析不了，没能比较 [C09]。
- 当时我把它当作标注问题，补了转义，重过闸 PASS [C10]。若统筹认为失败的声明也算 MISMATCH，那次重过闸同样是偏离，在此列出。

## 3 我提的修法（等统筹同意再做）

- **C86：** 改为对第一次回执里以 NO MATCH 结尾的行计数，要求 0；另加一条，对失败的声明计数，要求 0。
- **C72：** 改为对 r3 第一次回执里以 NO MATCH 结尾的行计数，要求 0；另加一条，失败的声明计数为 1（C92 的 ERROR）。交付稿正文相应写成：r3 第一次被拒没有 NO MATCH，但有一条解析错误。
- 其他不动，重过闸后交出。

## 4 停下时的状态

- **08 主账本：** 未开跑。
  - 118 回执不存在，133 GPU0 仍是 MTR 06 证书 [C11]。
  - 本地只读等待程序 20:33:19 起跑，每 60 分钟读一次；应用关掉它就停 [C12]。
  - 补充 02 第 3 节的放行与本停止无关，条件满足后我照常开跑 [C13]；统筹若要开跑也等交付，告诉我即可。
- **入口：** 133 的绑定入口不认 20261008。我在 `$W/entry_s08` 放了一份副本，两个文件共改 3 行，20:32 部署 PASS [C14][C15]。改法与三处出处写在交付稿第 2.2 节 [C03]。
- **r3 草稿：** 已过闸 PASS，可单独送统筹 [C16][C17]。
- **文件：** 交付稿、两次过闸的回执、被拒版 refused01 都留着 [C03][C07][C08]。

## 5 本报告第一次过闸也有一条 NO MATCH

- 本报告第一次过闸被拒 3 处，其中 C07 NO MATCH [C21][C22]。
- **原因：** C07 的正则里我写了转义竖线。闸把它还原成竖线，正则就成了二选一，三行都匹配上，计数为 3 [C22][C24]。被比较的事实没有变：诊断输出里，以 NO MATCH: 0 结尾的那种行有两行 [C07]。
- **改动：**
  - C07 改用点号代替竖线，仍要求计数为 2；
  - 标题补上 [C02]，原因一句补上 [C06]；
  - 时间行恢复为占位符；
  - 新增本节与 C21–C24 [C23]。
- 被拒版与回执都留着：`STOP_CL1017_02_DELIVERY_GATE_20261211.refused01.txt`，`CLAIMS_STOP_CL1017_02_DELIVERY_GATE_20261211.txt` [C23]。
- 我已停下，不再做别的事。改这一条只是为了让本报告能交出去；若统筹认为也不该改，以被拒版为准 [N02]。

```claims
C01 | sha | T5\cl1017_ndp08_243_and_118_reuse\SUPPLEMENT_CL1017_02_DENSETNT_SCOPE_AND_08_LEDGER.md | 48bb061721f9fbb64682c31c5dacf3189bcc115c5ac9ac3c8eb582fdf6215fed
C02 | line | T5\cl1017_ndp08_243_and_118_reuse\SUPPLEMENT_CL1017_02_DENSETNT_SCOPE_AND_08_LEDGER.md | 63 | contains "出现 MISMATCH 仍须停下"
C03 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\DELIVERY_CL1017_02_WITHDRAW_08LEDGER_R3_20261211.md | 946da8dd132c0aa2042fd044fd214be7655afc1de5edc73c63437086edaf0326
C04 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\tools\diag_c86.sh | 9e710350bec4b8bccc4c191ff8af0f69bae64e30786ef16c82c2bbc5dcbc0997
C05 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\outputs\DIAG_C86_20261211.txt | d6cf1b2bf94692ad37c28a7a8390d58f7e08cdf27ce66ce29727c6c81a547640
C06 | line | T5\cl958_reviewer_tools_v6\r3\commit_gate.py | 145 | contains "{'MATCH' if res else 'NO MATCH'}"
C07 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\outputs\DIAG_C86_20261211.txt | regex ^lines ending in . NO MATCH: 0$ | exactly 2
C08 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\CLAIMS_DELIVERY_CL1017_02_WITHDRAW_08LEDGER_R3_20261211_2.txt | 105 | contains "claim C86 failed"
C09 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\CLAIMS_DRAFT_CONTRACT_R3_20261211.txt | 41 | contains "C92 ERROR AttributeError"
C10 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\CLAIMS_DRAFT_CONTRACT_R3_20261211_2.txt | regex ^RESULT: PASS$ | exactly 1
C11 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\records\wait08_20261211_01.log | 16 | contains "MTR_PID 3777192"
C12 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\records\wait08_20261211_01.log | 1 | contains "WAIT08_START 2026-12-11T20:33:19"
C13 | line | T5\cl1017_ndp08_243_and_118_reuse\SUPPLEMENT_CL1017_02_DENSETNT_SCOPE_AND_08_LEDGER.md | 44 | contains "发出本件即是放行"
C14 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\outputs\ENTRY_S08_DIFF_20261211.txt | regex ^\+[^+] | exactly 3
C15 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\deploy_entry_s08_01.txt | 9 | contains "DEPLOY_PASS"
C16 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\DRAFT_CONTRACT_R3_20261211.md | 08b8c54d4f7cbafdfc60c028f08b541d316c5f863f6506faf11dd9e6e78fc0f4
C17 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\CLAIMS_DRAFT_CONTRACT_R3_20261211_2.txt | regex ^RESULT: PASS$ | exactly 1
C18 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\outputs\DIAG_C86_20261211.txt | 3 | contains "79:C72 output"
C19 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\outputs\DIAG_C86_20261211.txt | 5 | contains "claim failed lines: 0"
C20 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\outputs\DIAG_C86_20261211.txt | 2 | contains "lines containing MISMATCH: 1"
C21 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\CLAIMS_STOP_CL1017_02_DELIVERY_GATE_20261211.txt | 26 | contains "flags: 3"
C22 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\CLAIMS_STOP_CL1017_02_DELIVERY_GATE_20261211.txt | 27 | contains "claim C07 failed"
C23 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\STOP_CL1017_02_DELIVERY_GATE_20261211.refused01.txt | cbf7f451c625238597d3f2c67a27d31b025d848f98f147599253b9964e9fcde8
C24 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\CLAIMS_STOP_CL1017_02_DELIVERY_GATE_20261211.txt | 10 | contains "observed 3"
N01 | nocode | Tier wording is the executor's own risk statement for this stop report.
N02 | nocode | The executor's own disposition of its stop report; the refused copy is kept unchanged for the coordinator.
```
