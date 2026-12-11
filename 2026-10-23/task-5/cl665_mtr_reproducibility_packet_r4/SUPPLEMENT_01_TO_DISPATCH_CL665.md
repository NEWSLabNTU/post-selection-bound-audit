# CL665 补充 01：发送改用发送脚本第 2 版（输出上限 64000）

级别 1 - 写错的代价是这一次调用把额度花在思考上而没有正文，损失一次调用；恢复途径是负责人另行决定是否再发。
Action: run [C01]
写于 2026-11-27 21:46，审查方（问询包第 4 稿的撰写会话）。收件：交付了 `PRE_SEND_REVIEW_CL665.md` 并提出输出上限问题的那个 Claude Code 会话。输入：本文件、发送脚本第 2 版 [C01]、原派发 [C02]。写入目标：与原派发相同。下游：与原派发相同。可能的花费：一次 API 调用，预留 3.8612 美元 [C08]，上限 4 美元不变 [C04]。

发送条件：负责人把本补充发给你，即批准按本补充发出这一次调用。原派发 [C02] 除下面改动的两处外全部照旧，包括禁读清单、发送做一次、预留文件写出后不重发。

## 审查方的错误

原派发绑定的发送脚本把输出上限定为 32000，我照交接里的一句话采用了它，没有去查本机上已有的调用记录。你提出的两条事实我已打开文件核对，都成立：

- 输出上限包含思考与正文。CL252 那一轮在 32000 下的调用以 max_tokens 结束 [C09]，思考用掉了全部 32000 [C10]；改成 64000 重发后输出共 39,779 [C11] [C12]。
- 我在派发里称为“成功过的请求形式”的那份脚本，上限是 64000 [C13]，不是 32000。

32000 这个数出自先前的把关记录，理由是不用流式的长请求可能超时；它是审查方的约束，不是负责人的裁定。脚本现在提供流式方式，这个理由不再成立。这是看过你的报告之后改的参数；改动方向是放宽输出上限，花费仍在原上限之内。

## 改动的两处

1. 原派发第 1 节“第二件”里的三条命令，改为对发送脚本第 2 版 [C01] 运行：先 `python send_packet_cl665_r2.py check`，再 `python send_packet_cl665_r2.py selftest`，再发送一次。原脚本 `send_packet_cl665.py` 不再用于发送，留着不删、不改。
2. 原派发第 3 节表中最后一条性质里的上限，改为 64000 [C03]。钉住的问询包摘要不变 [C05]，结论行的判断不变 [C06]，请求体的键不变 [C07]。

第 2 版与原脚本的差别限于：上限的数值、文件头的一段说明、用法行里的文件名、自检里的预留数。你在第 0 步用 diff 核一遍，有别的差别就停下。

发送方式仍由你在发出请求前决定。供你判断的事实：在 64000 这个上限下，本机有成功记录的是流式 [C13]；不用流式的方式在这个上限下没有记录。

你的审查文件与结论不需要重写。check 与 selftest 对第 2 版重跑一次，输出存入 `records\`，用新文件名。

## 发送之后

响应的 stop_reason 是 max_tokens，或保存下来的正文为空时：保全现场，停下报告，不重发；是否再发由负责人决定。其余照原派发第 4 节交付。

要防的失误：对原脚本运行 send；为了省一步跳过对第 2 版的 check；请求失败或正文为空后自行重发。

```claims
C01 | exec | T5\cl665_mtr_reproducibility_packet_r4\send_packet_cl665_r2.py | a8c56803677dca721c8ff3bb2183384ab29a11593de3351c7432f42e31200674
C02 | sha | T5\cl665_mtr_reproducibility_packet_r4\DISPATCH_CL665_PRESEND_REVIEW_AND_FABLE_CALL.md | 29a93e7c4970f360e97016057ecf5cd34d438f6541ad94aaaab08513c51b7d25
C03 | line | T5\cl665_mtr_reproducibility_packet_r4\send_packet_cl665_r2.py | 38 | contains "MAX_TOKENS = 64000"
C04 | line | T5\cl665_mtr_reproducibility_packet_r4\send_packet_cl665_r2.py | 39 | contains "CAP_USD = 4.0"
C05 | line | T5\cl665_mtr_reproducibility_packet_r4\send_packet_cl665_r2.py | 35 | contains "PIN = "a4ca64b8c0a386bd772e35d6d8553719a741503a7b5d0ab31c10006f59dc6cdf""
C06 | line | T5\cl665_mtr_reproducibility_packet_r4\send_packet_cl665_r2.py | 74 | contains "assert verdicts == ["VERDICT: CLEAN"]"
C07 | output | T5\cl665_mtr_reproducibility_packet_r4\records\rehearse_send_check_cl665_r2_out.txt | regex keys=\['max_tokens', 'messages', 'model'\] | exactly 1
C08 | output | T5\cl665_mtr_reproducibility_packet_r4\records\rehearse_send_check_cl665_r2_out.txt | regex reserve_usd=\(154456\+8192\)\*8e-06\+64000\*4e-05=3\.8612 cap_usd=4\.0 | exactly 1
C09 | line | T5\cl252_external_view_round14\response_fable52\run1_32k_max_tokens\META.json | 3 | contains ""stop_reason": "max_tokens""
C10 | line | T5\cl252_external_view_round14\response_fable52\run1_32k_max_tokens\META.json | 15 | contains ""thinking_tokens": 32000"
C11 | line | T5\cl252_external_view_round14\response_fable52\META.json | 13 | contains ""output_tokens": 39779"
C12 | line | T5\cl252_external_view_round14\response_fable52\META.json | 23 | contains ""max_tokens": 64000"
C13 | line | T5\cl638_feasibility_survey_fable\SEND_CL638_FABLE_r2.py | 22 | contains "MAX_TOKENS = "claude-fable-5-2", 64000"
```
