# 交付：做强方向的跨家族咨询，答复已收到

Tier 1 - 若有错，损失一轮咨询和它的接口用量；重发一次即可恢复 [N01]。
Action: none

写于 2026-12-25 22:28，执行方「跨家族咨询（三模型）」。对应派发 c20d2498… [C01]。

## 一　结果

- 答复 ANSWER.md [C02]，状态 completed，没有截断 [C03]。
- 回执 RECEIPT.json [C04]。用量：输入 142384、输出 41620（其中推理 26286）、合计 184004 [C05]。
- 创建请求在 22:10:43 记下并发出，答复在 22:26:39 收到 [C06][C04]。只创建了一次 [C07]。
- 接口没有因长度拒收，Material D 保留在包里 [C08][C07]。
- 答复分七节，与问题的七个部分一一对应，前有总评，末有对论文的建议 [C02]。我只看了标题、开头和结尾，没有评价内容 [N02]。答复是据含 DenseTNT 内部读数的包写的，保护级别同 A [N02]。

## 二　咨询包与占位替换

- 包 QUESTION.md [C08]，拼包记录 [C09]。标签行写作 `===== Material A =====` 的样式，不带路径 [N02]。
- 共替换 10 处 [C09]：

| 材料 | 原件行号 | 占位 | 替换前长度 | 替换后长度 |
|---|---|---|---|---|
| C | 272 | `<path>` | 28 | 6 |
| D | 97 | `<path>` | 46 | 6 |
| D | 280 | `<user>` | 5 | 6 |
| D | 281 | `<user>` | 5 | 6 |
| D | 282 | `<host>` | 11 | 6 |
| D | 346 | `<host>` | 18 | 6 |
| D | 347 | `<host>` | 11 | 6 |
| D | 348 | `<host>` | 18 | 6 |
| D | 350 | `<host>` | 11 | 6 |
| G | 171 | `<host>` | 11 | 6 |

- 替换前的扫描只报出地址、服务器路径、账号三类 [C10]；替换后 CLEAN [C11]。D 第 346、348 行的机器名扫描脚本不查，是我人工看到、按派发的“主机名”换掉的 [N02]。
- 扫描没有报、按“别的字不动”随包发出的：B 里的“施教授”，正文里 241 这类机器简称，以及 T5 下的相对路径 [N02]。

## 三　验收

- 验收计划 [C12]，摘要在第一次运行拼包、扫描和检查之前记下 [C13]。
- 发送前检查第一次有一项没过 [C14]：A1 的反例“删掉 C 的一行”报出了缺行，另多报一条“占位记录只用上 9 处”，我的期望值漏写了后一条 [N02]。包、请求和判断规则没有动 [N02]。写了计划补件 01 [C15]，摘要在重跑前记下 [C16]，另存检查脚本 02 只改这一个期望值 [C17]；第二次全部通过，每条的反例按预期被拒 [C18]。
- 收到后检查全部通过 [C03]。
- 发送脚本副本 [C19] 与原件只差第 31 行，但有两处改动：上限 120000；读包改为按字节读 [C18]。后一处是新的：问题、A、C、D 是 CRLF 换行，原写法会改掉换行、使自检不过 [N02]。

## 四　第 0 步与前提文件

- 派发旁的 CLAIMS 回执末行 PASS，摘要与收到的派发相同 [N02]。没有发现与派发理由矛盾的文件 [N02]。
- 前提：问题与七份原件，摘要逐件等于派发所列 [C18]（若不同，“咨询看到的是原文”不成立）；request.json [C20] 与 SENT.json [C06]（若不同，参数与字节的结论不成立）；RECEIPT.json [C04]（若不同，状态与用量不成立）；发送脚本副本 [C19]（若不同，“只差第 31 行”不成立） [N02]。
- 工具：拼包脚本 [C21]、检查脚本 01 与 02、组请求脚本、由上次脚本改写的 derive.py、扫描脚本 [N02]。背景：负责人原话、上一次的脚本 [N02]。
- 应有却不存在的文件：无 [N02]。没有连接服务器 [N02]。

## 五　破坏性命令扫描

- 会话扫描原样在 records\scan_session_run01.txt，从本派发的第一个工具调用起，共 22 次调用 [C22]。会话记录把部分调用重复写了一遍（时间为 None 的行） [N02]。
- 列在 ssh 下的一行是扫描命令自己，命令里有 ssh 字样，并没有连接 [N02]。
- 删除只有检查脚本自建自删的替身目录 [N02]。T5 内只写了 exec；另在我自己的记忆目录里加了一个文件和索引里的一行 [N02]。
- `neg\` 里有两份没有发出的本机文件：替换前的包，和加了假地址的反例；两份都含 A 的内部读数，保护级别同 A [N02]。

SUPERSEDED-OK ACCEPTANCE_PLAN_CONSULT_STRENGTHEN_20261225.md 补件 01 只更正一个反例的期望值并换用检查脚本 02，不替代主计划 [C12][C15]

```claims
C01 | sha | T5\cl_mainline_consult_strengthen_20261225\DISPATCH_CONSULT_STRENGTHEN_20261225.md | c20d2498493bfed2e6a163ee487641c0eaf8b4d3b736251818009e544e75bf77
C02 | sha | T5\cl_mainline_consult_strengthen_20261225\exec\ANSWER.md | 2c6b653ebb0b2ef56c814a2cfb4e13d64968358491aa386a7f031d01ebfe80e8
C03 | sha | T5\cl_mainline_consult_strengthen_20261225\exec\records\check_post_run01.txt | 4b628a1eb22a34a80aacdbf9530f6d2b7ffef8670c74c7ab724bb263d15e9534
C04 | sha | T5\cl_mainline_consult_strengthen_20261225\exec\RECEIPT.json | 9dc6774ec0a3b5d40517661feaa93bb5dba81f9a1c9387ab659de47e7a0eaa71
C05 | line | T5\cl_mainline_consult_strengthen_20261225\exec\RECEIPT.json | 22 | contains "184004"
C06 | sha | T5\cl_mainline_consult_strengthen_20261225\exec\SENT.json | 33e16b55df123168b1e735d5f7be09547fb04b4e4c9332b2cafa2f8ad975b8c7
C07 | sha | T5\cl_mainline_consult_strengthen_20261225\exec\ACK.json | 6681236ffd5491dc6fbbc6ff7be1620e4356ac458a600af2d4fe1be095887210
C08 | sha | T5\cl_mainline_consult_strengthen_20261225\exec\QUESTION.md | fe7119c87509b8aa169e450a23c17b7abfb7cab305d77c9a66ac12cd59914f0c
C09 | sha | T5\cl_mainline_consult_strengthen_20261225\exec\records\BUILD_RECORD.json | 8bdab6183398e371e3fa1dc22726618d2ae3bda14f3349200b62a4655891355d
C10 | sha | T5\cl_mainline_consult_strengthen_20261225\exec\records\scan_before_run01.txt | 671838e6d24ca3e7e98985a8dc5c26ec81e11fa564f85dabf5423d94c89a9d7f
C11 | sha | T5\cl_mainline_consult_strengthen_20261225\exec\records\scan_after_run01.txt | 731e38c78d196427a2779761defec5627f8b3177b48b2d026bf2531a85631b6a
C12 | sha | T5\cl_mainline_consult_strengthen_20261225\exec\ACCEPTANCE_PLAN_CONSULT_STRENGTHEN_20261225.md | a8ec47a6186e423062bbd5a658a92f852c0ab80bcee2ef6f4cba083aa80ebac1
C13 | sha | T5\cl_mainline_consult_strengthen_20261225\exec\records\plan_sha_before_first_run.txt | 49e842b9087c22850b360ecb3d0293a984863d95ee08fe914cac708c53835f26
C14 | sha | T5\cl_mainline_consult_strengthen_20261225\exec\records\check_pre_run01.txt | b644c5695009e508b1a4776301f5649a626d2e13af572748ea670505b271e822
C15 | sha | T5\cl_mainline_consult_strengthen_20261225\exec\ACCEPTANCE_PLAN_CONSULT_STRENGTHEN_20261225_supp01.md | 27946bbb5c2d23ad07be2435d3f1d890ff0892de0edb8ebfbba730e21e15b6e7
C16 | sha | T5\cl_mainline_consult_strengthen_20261225\exec\records\plan_supp01_sha_before_run02.txt | d85816ceb22ab09b80eef78a388eea104756163e88d6b60d7bfc933dc35a5033
C17 | line | T5\cl_mainline_consult_strengthen_20261225\exec\tools\check_consult_02.py | 89 | contains "log entries used 9 of 10"
C18 | sha | T5\cl_mainline_consult_strengthen_20261225\exec\records\check_pre_run02.txt | b1a564dbc6032ba4312430686055b32fdbd91628a404d2464aa95e03314e86a5
C19 | sha | T5\cl_mainline_consult_strengthen_20261225\exec\consult.py | a8226728adfb2f263da04a9dd3536a3da3590ff592199aff1edc85d91763d36d
C20 | sha | T5\cl_mainline_consult_strengthen_20261225\exec\request.json | be69d851f225c5c8e18d5906e5d8d4b002025ad9136a16b3955b804b1d7d89c6
C21 | sha | T5\cl_mainline_consult_strengthen_20261225\exec\tools\build_package.py | a3ec860624ff027ff71b270ca1bcd3653444b58c7fb863914127cfbea2cf9573
C22 | sha | T5\cl_mainline_consult_strengthen_20261225\exec\records\scan_session_run01.txt | 6a637493b19d40d9515080c202d73da45d7d9334e7c474f24b2169cbaa311e8a
N01 | nocode | 分级说明
N02 | nocode | 执行方对本次所做和所见的陈述
```
