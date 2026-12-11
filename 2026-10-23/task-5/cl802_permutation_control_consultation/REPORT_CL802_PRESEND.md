# CL802 报告：发送前审查与一次 Fable 调用

执行方：新开的 Claude Code 会话（Opus 5.5）。2026-11-30 13:55–14:1x（UTC+08:00）。
派发：`DISPATCH_CL802_PRESEND_REVIEW_AND_FABLE_CALL.md`，收到的摘要 `17787229240e03be7e2b4629dd50b7bb4a4c40d1c91c9ae5d527a0b5d1701a2f`。
本文件写成后，SHA 清单 `records\SHA256SUMS_CL802.txt` 覆盖全部交付和记录（本文件除外）。

## 结果

- **S1** 审查结论 `VERDICT: CLEAN`。审查文件 `PRE_SEND_REVIEW_CL802.md` 的 SHA-256 为 `6803d310058e49c23d83898126753cb1974fc2e6931df833a34f584c41be6e26`。
- **S2** 审查列了四条倾向，都不是决定性的：
  - B1 两个方案不对称：方案 1 有一条理由，外加撰写方写的缺口说明；方案 2 有三条理由，两条针对方案 1；
  - B2 F10c 原样重复 F8；
  - B3 问题 2 里的 “still”；
  - B4 方案 2 第一条理由以事实口吻写出。

  还列了五项事实缺漏，都能在 claims 块文件里读到：
  - A1 wayformer.py 中别的顺序相关项：地图位置嵌入已注释掉，时间嵌入共用，编码器是 Perceiver；
  - A2 正式运行中置换对照只覆盖测速名单，每个 L 层最多 25 窗；
  - A3 比较的量是全部模态、前 30 步的最大 xy 距离；
  - A4 方案文件第 497 行记有 AutoBot 的 slot-order check 先例；
  - A5 替换动作只在 31 槽全满时合法。

  另有三条准确性提示：C1 训练端排序在 claims 文件里无直接陈述；C2 F8 的种子号在所引文件中无法核实；C3 F6 译文有省略。
- **S3** 摘录核对：66 项中 63 项与源文件逐字相同，其余 3 项只差格式。F4/F5/F6 每段引文最后一行在标签后多一个“。”，去掉空白和“。”后与方案原行逐字相同（`records\compare_excerpts_cl802_run1.txt`）。审查文件引用的 17 处行号和引文，加上一处无引号的行号引用和结论行，共 19 项全部相符（`records\check_review_quotes_cl802_r2_run1.txt`）。
- **S4** check 运行一次：14:07:41–14:07:43，RC 0，输出 `packet_bytes=15306 reserve_usd=2.7480 cap_usd=4.0` 和 `CHECK_OK nothing sent`（`records\check_run1.txt`）。
- **S5** send 运行一次：14:07:55–14:09:51，RC 0（`records\send_run1.txt`）。`claude-fable-5-2`，`end_turn`，input 6,654 tokens，output 9,069 tokens（其中 thinking 6,960）。按 $8/$40 每百万 token 计约 $0.42，低于预留的 $2.748 和上限 $4.0。没有重发。
- **S6** 答复原样保存。`fable_response.md`（`cdfbdc8c…0430`，6,105 字节）等于 `fable_response.json`（`6a30b94d…06c2`）中 text 块的拼接（`records\verify_saved_cl802_real_run1.txt`）。块类型为 thinking 1 个（内容为空）、text 1 个。
- **S7** 答复约 981 个空白分隔词，问询包要求约 800 词。只记录，未重发。**我没有读答复正文**：核对脚本只打印摘要、字节数和词数。
- **S8** 发送前后，发送脚本摘要都是 `e169dc58…38de1`，与派发 C02 相同。问询包没有任何改动。

## 第 0 步

| 项 | 观察 | 预期 | 结果 |
|---|---|---|---|
| 派发旁回执存在 | `CLAIMS_DISPATCH_CL802_PRESEND_REVIEW_AND_FABLE_CALL.txt` 存在 | 存在 | 符 |
| 回执最后一行 | `RESULT: PASS` | `RESULT: PASS` | 符 |
| 回执记录的摘要 | `17787229…a2f`（第 2 行） | 我收到的派发摘要 `17787229…a2f`（本地 sha256sum 同值） | 符 |
| 问询包摘要（C01） | `de0a21f1…e0ae` | `de0a21f1…e0ae` | 符 |
| 问询包回执 C06 | `CLAIMS_PACKET_CL802_r4.txt` 第 3 行记录 `de0a21f1…e0ae`，22 条 claims 全部 MATCH，`RESULT: PASS` 恰 1 行 | 同左 | 符 |
| 发送脚本 C02，以及 C03、C04 | `e169dc58…38de1`；第 21 行含 `VERDICT: CLEAN`；第 14 行为 `CAP_USD = 4.0` | 同 | 符 |
| 核对纪律 C05 | `32c8f793…53cd` | 同 | 符 |

审查方理由与证据矛盾的检查：派发第 0 节写道“16 次全部超出 1e-3 m 线”，又说“原因已经查明：模型带按槽号的位置参数”。`model_check.json` 的 16 个 `passed:false`、wayformer.py 第 64–67、130–131 行、`i2.json` 中同步置换后 16/16 通过，都支持这两句。没有发现矛盾。
作废稿 `PACKET_CL802.md`、`_r2`、`_r3` 只在目录列表中见到文件名，没有打开。

## 验收计划与结果

计划 `records\ACCEPTANCE_PLAN_CL802.md` 在首次运行前写定。其摘要 `9da51da515870ca36940c61b3869b7f694b6203582aa4f3427225fca3a3e8815` 存于 `records\PLAN_DIGEST_BEFORE_FIRST_RUN.txt`。
演练脚本 `records\rehearse_send_cl802.py`（`714573f1…98f0`）在 `records\rehearsal_01\` 下的副本上运行，结果 33/33 通过（`records\rehearse_send_cl802_run1.txt`）。三个脚本运行前后摘要不变。

| 性质 | 必须通过的用例 | 必须失败的用例 | 演练 | 真实运行 |
|---|---|---|---|---|
| P1 发送的字节就是审查过的包 | R0 check 返回 0；R4 截获的 content 的 SHA 等于钉住值 | R1 包末字节翻转，报 `packet digest differs` | 通过 / 按预期拒绝 | check 与 send 都通过了第 18 行的断言 |
| P2 结论为 CLEAN 才发送 | R0 | R2a 审查文件缺失、R2b 结论 REVISE、R2c 两行结论 | 三个反例都按预期拒绝 | 真实审查文件恰有一行 `VERDICT: CLEAN`（r2 核对） |
| P3 调用不多于一次 | R0 | R3a 预置 reserved、R3b 预置 md、R4b 二次发送且输出不变 | 三个反例都按预期拒绝 | 只发送了一次；三个输出文件此后都存在，再运行脚本会被拒绝（没有再运行） |
| P4 答复原样保存 | R4 模拟答复核对通过 | R5 md 改一字符，核对返回 1 | 通过 / 按预期失败 | `verify_saved_cl802.py` 输出 PASS |
| 未列 P5 请求参数 | R4：model、max_tokens 64000、effort high；不带 tools/system/thinking；一条 user 消息 | — | 通过 | 响应 model 字段为 `claude-fable-5-2` |
| 未列 P6 密钥不进记录 | R4 的输出不含假密钥 | — | 通过 | `records\send_run1.txt` 只含 model、stop_reason、usage |

## 自己工具的问题（核对纪律 E 节，单列）

1. `records\check_review_quotes_cl802.py`（`a79015ea…dad5`）第一次运行只核了 15 处引文。审查文件里有两处续引写在全角冒号后（“共用：:70”、“：:134”），正则的后顾只接受空白。第一次输出 `check_review_quotes_cl802_run1.txt` 已保留：15 处全部 PASS，加上额外项和结论行共 17 项，那两处没有被核。修正另存为 `check_review_quotes_cl802_r2.py`（`b2cdb75e…99af`），只把后顾放宽为也接受“：”，比较项一项不减，预期值不动。diff 写在 r2 文件头的注释里，也就是 r2 第 14–16 行替换原第 14 行。r2 只跑了一次，19/19 通过。
2. `compare_excerpts_cl802.py` 中“去掉空白后完全相同”这一档本来就是为显示逐字差异而设，三处 FAIL 记录的正是 S3 所说的句号差异，脚本本身没有问题，也没有改。
3. 环境探测用了一次内联 `python -I -c "import numpy; print(numpy.__version__)"`（输出 `2.0.2`）。它不进任何核对，但按纪律 B 的精神如实列出。
4. 派发写的命令是 `python send_packet_cl802.py check|send`，我照原样运行，没有加 `-I -B`。我自己的脚本都用 `python -I -B` 运行。

## 前提文件

底单由 `T5\cl637_reviewer_tools_v4\scan_session.py`（`9b46d340…ec03`）从本会话记录生成：`records\scan_session_cl802_run1.txt`（`b6313255…7c64`）。范围是记录第 1–431 行，从标记起 82 次工具调用，无子代理。

| 文件 | 标记 | 支撑哪条陈述 |
|---|---|---|
| `DISPATCH_CL802_…md`、`CLAIMS_DISPATCH_…txt` | 前提 | 第 0 步；摘要不同则不得开工 |
| `PACKET_CL802_r4.md`、`CLAIMS_PACKET_CL802_r4.txt` | 前提 | S1–S3、S8；包不同则审查对象不同 |
| `send_packet_cl802.py` | 前提 | S4、S5、S8 与 P1–P3 |
| `cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md` | 背景 | 本报告的格式 |
| `cl649…\wayformer.py` | 前提 | S2 的 A1、S3 的 F1；行不同则 A1 不成立 |
| `cl649…\base_dataset.py`（由核对脚本读取） | 前提 | S3 的 F2 |
| `cl471…\ssh142_log\0176_10.2.15.142\stdout.txt` | 前提 | S3 的 F1 换行归一摘要、F2 服务器第 623–624 行；为已存记录，观察时间 2026-11-30 11:38:21（记录第 4 行），本会话没有连接服务器 |
| `cl443…\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md`（逐行读取第 71、72、318 行和第 470–503 行，另在该文件内做过一次检索） | 前提 | S3 的 F4–F6、S2 的 A4 |
| `cl471…\wfledger\history.py`、`preflight.py` | 前提 | S2 的 A3、A5，F7 |
| `cl788…\code\diagnostic_i2_r5.py`、`prechecks_r2.py`、`project_r2.py` | 前提 | S2 的 A2，F3、F10a 顺序、F2 的“32” |
| `cl788…\records\I3_R5_RAW.txt`、`model_check.json`、`i2.json` | 前提 | S3 的 F8、F10a、F10b |
| `records\*.py` 与各 `*_run1.txt` | 工具 | S3–S6 与验收 |
| `cl637_reviewer_tools_v4\README.md`、`scan_session.py` | 工具 | 本节与下节 |
| 本人记忆目录中的若干 `*.md`（Fable 调用与发送前审查的旧经验） | 背景 | 没有用作任何陈述的依据 |
| claude-api 技能说明 | 背景 | 确认 `output_config.effort` 是 Fable 5.2 的有效参数 |

应有却不存在的文件：没有。三个输出文件在 send 之后由 `ls -la` 查到确实存在（见记录）。
扫描底单没有列入、在此手工补齐：
- `base_dataset.py` 由核对脚本读取（已列在上表）；
- 方案文件的 `sed -n '470,503p'` 和 `grep -n "NC3:91"`；
- `ls` 列过 `cl637_reviewer_tools_v4\`、`cl635_skills_release_active\` 和记忆目录（非递归，只列名）。

禁读清单（两份云端文档、`cl802s_…`、`cl788` 下的 `GATE_AND_SUPPLEMENT_*`、`cl803_…`）一份都没有打开或列出。

## 破坏性命令扫描

来源是同一份扫描输出的“destructive-command scan”节（底单第 9–93 行）。结果：没有任何 `rm`、`rmdir`、`mv`、`del`、`Remove-Item`、`kill`、`Stop-Process`、`taskkill`。
被标出的条目只有两类：一类是 Write/Edit，对象是我新建的审查文件和 `records\` 下的脚本、计划；另一类是 shell 重定向 `>`，写入 `records\` 下的新输出文件和 `rehearsal_01\` 副本目录。两类都在本任务目录里，都是我新建的文件，没有覆盖任何已有文件。
审查文件在首次核对之前做过两处 Edit（第 4 行时间、末段一句），当时属于我自己尚未交付的草稿；它的摘要从 r2 核对起就固定为 `6803d310…6e26`。
扫描之后才发生、扫描没有覆盖的命令：写本报告、生成 SHA 清单，以及对清单的一次回读核对。这些命令都只写本任务目录里的新文件。

## 交付后

已停下。接下来由负责人把同一份问询包转给 Codex，再由审查方并列对照两份答复。
