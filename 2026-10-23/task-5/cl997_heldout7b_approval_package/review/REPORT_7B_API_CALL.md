# 报告：7b 批准包跨家族终审的 OpenAI API 调用

写于 2026-12-06 22:4x（UTC+08:00），会话「7b终审API调用」。执行派发 `T5\cl997_heldout7b_approval_package\DISPATCH_CODEX_7B_FINAL_REVIEW.md`（sha256 `779f842bba460ad6d2226909a6faa50003bb2dc3d29cd26de4ac0f8d953f06f2`）。

**结果：** 调用一次，第 1 次即 HTTP 200，状态 `completed`，没有重试。回复原文已存，未改一字。本会话没有打开回复内容，评审意见留给「留出线7b」逐条判断。交付后停下。

## 1 第 0 步核对（全部相符）

| 项 | 期望 | 实测 | |
|---|---|---|---|
| 派发文件 | 779f842b…53f06f2（负责人给出） | 779f842bba460ad6d2226909a6faa50003bb2dc3d29cd26de4ac0f8d953f06f2 | 相符 |
| 回执 `CLAIMS_DISPATCH_CODEX_7B_FINAL_REVIEW_3.txt` | 末行 PASS，记录的摘要等于收到的字节 | 第 2 行 `draft sha256 after fill: 779f842b…53f06f2`，第 14 行 `RESULT: PASS`，C01–C07 全部 MATCH | 相符 |
| C01 `review_packet\build_packet_7b.py` | 602212cd…4418453a | 602212cdc8d8f2071eb2dd0ecd3eb42447237a8e795ca0f677f416ce4418453a | 相符 |
| C05 `review_packet\PACKET_7B_FINAL_REVIEW.md` | b35d3784…6a8259 | b35d37845d79f2eaf1f494d29d155c0e775944043a0057a36f8796f3a27a8259 | 相符 |
| C06 `review_packet\INSTRUCTIONS_7B_FINAL_REVIEW.md` | 77094bd7…8246b9e2 | 77094bd7005e7e418393078e45c16a7899d4caa0b7dfbb7d0aa7f0fc8246b9e2 | 相符 |

在本机重跑打包脚本一次（输出原样存于 `review\step0\build_packet_rerun_stdout.txt`，sha256 `1d007a5b181b9ec8c8f152a200d449603e2af07ee5e254fe2ac1dad3bcd18ece`）：

```
run at 2026-12-06T22:36:29+08:00
cmd: python -I -B D:\Codex\2026-10-23\task-5\cl997_heldout7b_approval_package\review_packet\build_packet_7b.py
rc 0
packet bytes 274742 sha256 b35d37845d79f2eaf1f494d29d155c0e775944043a0057a36f8796f3a27a8259 files 22
```

打印的包摘要等于 C05。重跑后再核：打包脚本、包、指令三者摘要都不变；送出后再核一次，包与指令仍是 C05、C06。两个文件都没有 BOM（前 3 字节分别是 `23 20 50`、`59 6f 75`），按严格 UTF-8 解码后原样送出。

## 2 调用脚本

- 路径：`T5\cl997_heldout7b_approval_package\review\call_review.py`
- sha256：`5bae58605181bdf9d0eabf9226631bbead88f71bb6a1c17062923673a359dee6`（11,431 字节；dry、mock、send 三次运行的都是这份字节）
- 做法：标准库 urllib，POST `https://api.openai.com/v1/responses`，非流式，超时 3600 s。请求体只有 4 个字段：`model` = `gpt-6.2-astra`，`instructions` = 指令文件全文，`input` = 包全文，`reasoning` = `{"effort": "high"}`。请求体 281,688 字节，sha256 `a9325b634dcafaf1e16f5ad7e72bc690a63199600ac9d7a254eae86387e6b0e3`。没有设 `max_output_tokens`。
- 送出前先核包与指令的摘要，不符即停。输出文件都用独占模式创建，已存在就停，不覆盖。
- 密钥：只从环境变量 `OPENAI_API_KEY` 读，不打印，不写入任何文件；读完调用后即丢弃。
- 送出前先运行 `--dry`（不送、不写），再运行 `--mock`，把三种情形（completed/incomplete 回复、HTTP 错误、无响应）的保存路径在会话 scratchpad 里试了一遍，`review\` 下没写任何东西。

## 3 回执内容

`review\GPT_RECEIPT_7B.json`，sha256 `4fdab0a57082665008b5bc3493aae4638496574c921e5c70fa1c4e7047e7e8eb`，原文如下：

```json
{
  "dispatch_sha256": "779f842bba460ad6d2226909a6faa50003bb2dc3d29cd26de4ac0f8d953f06f2",
  "script_sha256": "5bae58605181bdf9d0eabf9226631bbead88f71bb6a1c17062923673a359dee6",
  "endpoint": "https://api.openai.com/v1/responses",
  "model_requested": "gpt-6.2-astra",
  "reasoning_effort_requested": "high",
  "reasoning_effort_source": "owner in chat, 2026-12-06 ~22:37 UTC+08:00 (dispatch does not set reasoning effort)",
  "max_output_tokens_requested": null,
  "request_fields": [
    "model",
    "instructions",
    "input",
    "reasoning"
  ],
  "packet_file": "T5\\cl997_heldout7b_approval_package\\review_packet\\PACKET_7B_FINAL_REVIEW.md",
  "packet_sha256": "b35d37845d79f2eaf1f494d29d155c0e775944043a0057a36f8796f3a27a8259",
  "packet_bytes": 274742,
  "instructions_file": "T5\\cl997_heldout7b_approval_package\\review_packet\\INSTRUCTIONS_7B_FINAL_REVIEW.md",
  "instructions_sha256": "77094bd7005e7e418393078e45c16a7899d4caa0b7dfbb7d0aa7f0fc8246b9e2",
  "instructions_bytes": 3020,
  "request_body_sha256": "a9325b634dcafaf1e16f5ad7e72bc690a63199600ac9d7a254eae86387e6b0e3",
  "request_body_bytes": 281688,
  "attempts": [
    {
      "attempt": 1,
      "start": "2026-12-06T22:38:32+08:00",
      "end": "2026-12-06T22:39:58+08:00",
      "http_status": 200,
      "network_error": null
    }
  ],
  "local_time_request_start": "2026-12-06T22:38:32+08:00",
  "local_time_response_end": "2026-12-06T22:39:58+08:00",
  "elapsed_s": 86.9,
  "http_status": 200,
  "raw_response_file": "GPT_RAW_RESPONSE_7B.json",
  "raw_response_sha256": "2818d01c5b6daa110ddef6fde7fe63dbdb416b64947b2c9dc6eb4d954982d153",
  "raw_response_bytes": 36464,
  "model_returned": "gpt-6.2-astra",
  "response_id": "resp_0cdf0390076c5416006b15736a271887d0aadf47e0abab2a37",
  "status": "completed",
  "incomplete_details": null,
  "error": null,
  "reasoning_returned": {
    "context": "all_turns",
    "effort": "high",
    "mode": "standard",
    "summary": null
  },
  "max_output_tokens_returned": null,
  "usage": {
    "input_tokens": 94364,
    "input_tokens_details": {
      "cache_write_tokens": 93698,
      "cache_write_tokens_details": {
        "ttl_12h_tokens": 0,
        "ttl_30m_tokens": 93698
      },
      "cached_tokens": 0
    },
    "output_tokens": 3489,
    "output_tokens_details": {
      "reasoning_tokens": 1074
    },
    "total_tokens": 97853
  },
  "reply_file": "REVIEW_7B_APPROVAL_PACKAGE_GPT.md",
  "reply_sha256": "db2716467f85b8044467f03350dee4db87d0443fb1b4a29fa291cf4649f5108e",
  "reply_bytes": 7426,
  "reply_chars": 3388,
  "reply_message_items": 1,
  "reply_output_text_parts": 1,
  "reply_join_note": "output_text parts joined with no separator; message items (if more than one) joined with a blank line"
}
```

## 4 回复原文

- 路径：`T5\cl997_heldout7b_approval_package\review\REVIEW_7B_APPROVAL_PACKAGE_GPT.md`
- sha256：`db2716467f85b8044467f03350dee4db87d0443fb1b4a29fa291cf4649f5108e`（7,426 字节，3,388 字符；1 个 message、1 段 output_text，原样写出）
- HTTP 响应体原文另存 `review\GPT_RAW_RESPONSE_7B.json`，sha256 `2818d01c5b6daa110ddef6fde7fe63dbdb416b64947b2c9dc6eb4d954982d153`。

## 5 `review\` 下的全部文件

| sha256 | 字节 | 文件 |
|---|---|---|
| 5bae58605181bdf9d0eabf9226631bbead88f71bb6a1c17062923673a359dee6 | 11431 | call_review.py |
| fc344b173390456238fbf8e14840b17e40c15efb091a6d51553d83f4e32134bf | 1126 | call_send_stdout.txt（send 的终端输出与 rc 0） |
| 2818d01c5b6daa110ddef6fde7fe63dbdb416b64947b2c9dc6eb4d954982d153 | 36464 | GPT_RAW_RESPONSE_7B.json |
| 4fdab0a57082665008b5bc3493aae4638496574c921e5c70fa1c4e7047e7e8eb | 2744 | GPT_RECEIPT_7B.json |
| db2716467f85b8044467f03350dee4db87d0443fb1b4a29fa291cf4649f5108e | 7426 | REVIEW_7B_APPROVAL_PACKAGE_GPT.md |
| 1d007a5b181b9ec8c8f152a200d449603e2af07ee5e254fe2ac1dad3bcd18ece | 257 | step0\build_packet_rerun_stdout.txt |
| b35d37845d79f2eaf1f494d29d155c0e775944043a0057a36f8796f3a27a8259 | 274742 | step0\PACKET_7B_FINAL_REVIEW.before_rerun.md（重跑前的包备份） |

另有本报告。

## 6 需要说明的地方（逐条）

1. **派发外的参数。** 派发只写了模型、instructions 与 input，没写推理强度；C07 那份旧回执也没记。我在发送前问了负责人，负责人在对话里选了 `high`。请求里因此多了 `reasoning: {"effort": "high"}`，回执的 `reasoning_effort_source` 也记了这一点。`max_output_tokens` 没设，用的是模型上限。
2. **推理量偏少，只陈述事实。** effort 是 high，但只用了 1,074 个推理 token（输出共 3,489），输入 94,364 token，耗时 86.9 s。作为对照：CL897 用 high 时，3,029 token 的输入用了 5,897 个推理 token。评审的深浅留给「留出线7b」判断。
3. **重跑打包脚本时重写了 `review_packet\PACKET_7B_FINAL_REVIEW.md`。** 这是脚本本来的写法，派发的 RUN 行允许。字节完全相同（摘要仍是 C05），但修改时间从 22:19:51 变成了 22:36:30。为防万一，重跑前把原包复制到 `review\step0\` 留作备份（摘要相同）。
4. **打包脚本读的文件。** 这是被绑定的程序，按自身设计逐个读取下列文件并核摘要，我没有另外打开它们：本包 4 份；cl972 的 2 份；cl413 与 cl943 的登记 3 份；cl439 规格第 85–110 行；cl449 的 `seal.py`、`worker.py`、`receipt.py`、`pdiff.py`；cl984 的三张回执与把关记录；cl995 的推送报告与把关记录；cl996 的把关记录；CL165 报告第 80–96 行。其中路径含 `seal`（`cl995_push_blindfit_seals`、`seal.py`），不含 `sealed`。没有任何读取落在 FORBID 列的目录里。
5. **access 块 READ 行以外打开过的文件。** 我打开了 C07 指向的 `T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\final_review_v2\gpt_receipt.json`，它是派发 claims 点名的文件。目的是看旧调用有没有记推理强度（没记）。只读，没写。
6. **密钥检查。** 只查了 `OPENAI_API_KEY` 在进程环境和用户级环境变量里有没有（只输出 True/False）。调用用的是进程环境里的值。
7. **OpenAI 侧留存。** 请求没设 `store`，按 API 默认，响应会存在 OpenAI 一侧；用量显示输入写入了 30 分钟的提示缓存（93,698 token）。
8. **草稿编辑。** `call_review.py` 用 Write 建好后、第一次运行前改了两处（补捕获 `http.client.HTTPException`；HTTP 错误体读不出时按“有响应”处理，不重试）。此后没再动过，dry、mock、send 都是 `5bae5860…` 这份字节。
9. **review 外写的东西。** 只有 mock 测试的输出，写在会话 scratchpad `C:\Users\12254\AppData\Local\Temp\claude\s\137694567878\scratchpad\mock_7b\` 下。没有连任何服务器，没有改包、指令、打包脚本或任何研究文件。

交付到此为止，停下。
