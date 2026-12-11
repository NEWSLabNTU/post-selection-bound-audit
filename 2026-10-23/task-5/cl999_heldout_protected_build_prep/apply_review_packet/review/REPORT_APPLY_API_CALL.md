# 报告：留出集 7b 无标签套用正式运行的跨模型族终审（OpenAI API 调用）

写于 2026-12-08 12:3x（UTC+08:00），执行派发 `T5\cl999_heldout_protected_build_prep\apply_review_packet\DISPATCH_API_APPLY_FORMAL_REVIEW.md`（sha256 `aa100ea881a96ab08628e8f3c344188f375efa8757e5023a073e5f46ea919336`）。

**结果：** 调用一次，第 1 次即 HTTP 200，状态 `completed`，没有重试。回复原文已存，未改一字。本会话没有打开回复内容，评审意见留给「留出线7b」逐条判断。交付后停下。

## 0 收件会话

派发的收件写的是会话「套用终审API调用」；执行的是会话「7B终审API调用」（local_16fb5f77…）。按派发“别的会话收到本文件：不执行，回复负责人”，我先停下并回复了负责人。负责人在对话里答复：“没事的，它其实只是需要一个能调用API的Claude code会话，你来做就行，无需开新会话”。此后才执行。

## 1 第 0 步核对（全部相符）

| 项 | 期望 | 实测 | |
|---|---|---|---|
| 派发文件 | aa100ea8…ea919336（负责人给出） | aa100ea881a96ab08628e8f3c344188f375efa8757e5023a073e5f46ea919336 | 相符 |
| 回执 `CLAIMS_DISPATCH_API_APPLY_FORMAL_REVIEW.txt` | 末行 PASS，记录的摘要等于收到的字节 | 第 2 行 `draft sha256 after fill: aa100ea8…ea919336`，第 14 行 `RESULT: PASS`，C01–C07 全部 MATCH | 相符 |
| C01 `build_packet_apply.py` | 77f399e1…44ce9795 | 77f399e1b62c61e7a53b6837e011a270527170ba124ca5ebdef60bb344ce9795 | 相符 |
| C03 `PACKET_APPLY_FORMAL_REVIEW.md` | 20787ac3…0085ffc8b | 20787ac3611c52f64d1fe65eaa03ce4021b84df12c80df418db651a0085ffc8b | 相符 |
| C04 `INSTRUCTIONS_APPLY_FORMAL_REVIEW.md` | 5920a270…7b5c09cb | 5920a270cb1a541a25e53d46b62262aef79fdc75f41327b8042201467b5c09cb | 相符 |
| C05 `T5\cl997_heldout7b_approval_package\review\call_review.py`（模板） | 5bae5860…a359dee6 | 5bae58605181bdf9d0eabf9226631bbead88f71bb6a1c17062923673a359dee6 | 相符 |

在临时目录重跑打包脚本一次。本机的 `python3` 只是 Windows 应用商店的别名，所以改用 `python -I -B`（Python 3.9.13）；其余参数照派发。完整输出原样存于 `review\step0\build_packet_rerun_stdout.txt`（sha256 `9be561274ffd9eb7a478c658c567117005cbcada68f0bde77cff17360fb10851`），末尾几行：

```
run at 2026-12-08T12:24:43+08:00
cmd: python -I -B D:\Codex\2026-10-23\task-5\cl999_heldout_protected_build_prep\apply_review_packet\build_packet_apply.py D:\Codex\2026-10-23\task-5 C:\Users\12254\AppData\Local\Temp\claude\s\137694567878\scratchpad\apply_step0\P.md
rc 0
（19 行逐文件摘要，见该文件）
PACKET sha256 20787ac3611c52f64d1fe65eaa03ce4021b84df12c80df418db651a0085ffc8b bytes 195497
temp P.md sha256 20787ac3611c52f64d1fe65eaa03ce4021b84df12c80df418db651a0085ffc8b bytes 195497
packet in folder sha256 20787ac3611c52f64d1fe65eaa03ce4021b84df12c80df418db651a0085ffc8b
```

打印的包摘要等于 C03，临时目录里那份与包目录里那份字节相同。送出后再核：包、指令、打包脚本、派发、C05 模板五者摘要都不变。包与指令都没有 BOM（前 3 字节分别是 `0a 3d 3d`、`59 6f 75`），按严格 UTF-8 解码后原样送出。

## 2 调用脚本

- 路径：`T5\cl999_heldout_protected_build_prep\apply_review_packet\review\call_review.py`
- sha256：`c28c3092b120dbb6a46fe6b0cf807329d62d4a1d47b1e43440c61d14ed7bcfaf`（11,566 字节；dry、mock、send 运行的都是这份字节）
- 由 C05 复制后修改，与 C05 的完整差异在 `review\step0\DIFF_call_review_7b_to_apply.txt`（sha256 `5aa3c6f3b0d682b810425768bb4eb16ef4f822d963b6c39d506c6336ed8d3dc2`）。改了这几类：
  - 包与指令：路径（`PACKET_APPLY_FORMAL_REVIEW.md`、`INSTRUCTIONS_APPLY_FORMAL_REVIEW.md`，位于脚本上一级目录）和期望摘要（C03、C04）；
  - 输出文件名：`REVIEW_APPLY_FORMAL_GPT.md`、`GPT_RECEIPT_APPLY_FORMAL.json`、`GPT_RAW_RESPONSE_APPLY_FORMAL.json`；
  - 回执里指向它们的出处字段：`DISPATCH_SHA` 改为本派发，`EFFORT_SOURCE` 改为“dispatch aa100ea8 C07”，`packet_file`/`instructions_file` 改为新路径；文档字符串相应改写。

  这几处出处字段不在派发“只改包、指令和输出文件名”的字面范围里。不改的话，回执会记成上一份派发、上一次的推理强度来源，所以一并改了。调用逻辑、请求字段、重试规则、保存方式一行没动。
- 请求：POST `https://api.openai.com/v1/responses`，非流式，超时 3600 s。请求体只有 4 个字段：`model` = `gpt-6.2-astra`（C06），`instructions` = 指令全文，`input` = 包全文，`reasoning` = `{"effort": "high"}`（C07）。请求体 203,241 字节，sha256 `0d8e243b802ff65b2b72e53e2cc775eb2f35e89f34831c2954b0d323ca12f523`。没有设 `max_output_tokens`。
- 密钥：只从环境变量 `OPENAI_API_KEY` 读，不打印，不写入任何文件。
- 送出前先运行 `--dry`（不送、不写），再运行 `--mock`，在会话 scratchpad 的 `mock_apply\` 里把三种情形（completed/incomplete 回复、HTTP 错误、无响应）的保存路径试了一遍，`review\` 下没写东西。

## 3 回执内容

`review\GPT_RECEIPT_APPLY_FORMAL.json`，sha256 `8cd5e370b25d52c5c3349586df8ad173ed89c33b803e5ac9c4e65214527da231`，原文如下：

```json
{
  "dispatch_sha256": "aa100ea881a96ab08628e8f3c344188f375efa8757e5023a073e5f46ea919336",
  "script_sha256": "c28c3092b120dbb6a46fe6b0cf807329d62d4a1d47b1e43440c61d14ed7bcfaf",
  "endpoint": "https://api.openai.com/v1/responses",
  "model_requested": "gpt-6.2-astra",
  "reasoning_effort_requested": "high",
  "reasoning_effort_source": "dispatch aa100ea8 C07 (same as the 7b call, GPT_RECEIPT_7B.json)",
  "max_output_tokens_requested": null,
  "request_fields": [
    "model",
    "instructions",
    "input",
    "reasoning"
  ],
  "packet_file": "T5\\cl999_heldout_protected_build_prep\\apply_review_packet\\PACKET_APPLY_FORMAL_REVIEW.md",
  "packet_sha256": "20787ac3611c52f64d1fe65eaa03ce4021b84df12c80df418db651a0085ffc8b",
  "packet_bytes": 195497,
  "instructions_file": "T5\\cl999_heldout_protected_build_prep\\apply_review_packet\\INSTRUCTIONS_APPLY_FORMAL_REVIEW.md",
  "instructions_sha256": "5920a270cb1a541a25e53d46b62262aef79fdc75f41327b8042201467b5c09cb",
  "instructions_bytes": 3637,
  "request_body_sha256": "0d8e243b802ff65b2b72e53e2cc775eb2f35e89f34831c2954b0d323ca12f523",
  "request_body_bytes": 203241,
  "attempts": [
    {
      "attempt": 1,
      "start": "2026-12-08T12:25:41+08:00",
      "end": "2026-12-08T12:29:26+08:00",
      "http_status": 200,
      "network_error": null
    }
  ],
  "local_time_request_start": "2026-12-08T12:25:41+08:00",
  "local_time_response_end": "2026-12-08T12:29:26+08:00",
  "elapsed_s": 224.7,
  "http_status": 200,
  "raw_response_file": "GPT_RAW_RESPONSE_APPLY_FORMAL.json",
  "raw_response_sha256": "6ff04b9ad19bc15dadd10ca935c9ec49ec656258073b5b24bdd043ea3b02c03a",
  "raw_response_bytes": 117751,
  "model_returned": "gpt-6.2-astra",
  "response_id": "resp_0fb851d5b1e9165b006b1786c7350487d0aaf153491e5161b4",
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
    "input_tokens": 66132,
    "input_tokens_details": {
      "cache_write_tokens": 65346,
      "cache_write_tokens_details": {
        "ttl_12h_tokens": 0,
        "ttl_30m_tokens": 65346
      },
      "cached_tokens": 0
    },
    "output_tokens": 7581,
    "output_tokens_details": {
      "reasoning_tokens": 5258
    },
    "total_tokens": 73713
  },
  "reply_file": "REVIEW_APPLY_FORMAL_GPT.md",
  "reply_sha256": "caf016e902a6a80a58cffa20fa0c76b4f1e5b5939ae76f10b55b2f7167954275",
  "reply_bytes": 9691,
  "reply_chars": 9483,
  "reply_message_items": 1,
  "reply_output_text_parts": 1,
  "reply_join_note": "output_text parts joined with no separator; message items (if more than one) joined with a blank line"
}
```

## 4 回复原文

- 路径：`T5\cl999_heldout_protected_build_prep\apply_review_packet\review\REVIEW_APPLY_FORMAL_GPT.md`
- sha256：`caf016e902a6a80a58cffa20fa0c76b4f1e5b5939ae76f10b55b2f7167954275`（9,691 字节，9,483 字符；1 个 message、1 段 output_text，原样写出）
- HTTP 响应体原文另存 `review\GPT_RAW_RESPONSE_APPLY_FORMAL.json`，sha256 `6ff04b9ad19bc15dadd10ca935c9ec49ec656258073b5b24bdd043ea3b02c03a`。

## 5 `review\` 下的全部文件

| sha256 | 字节 | 文件 |
|---|---|---|
| c28c3092b120dbb6a46fe6b0cf807329d62d4a1d47b1e43440c61d14ed7bcfaf | 11566 | call_review.py |
| 9ef23d7b785ccf515796ed770cca8f2a1ea0fa8387948411eecdb22109ec4f9f | 1126 | call_send_stdout.txt（send 的终端输出与 rc 0） |
| 6ff04b9ad19bc15dadd10ca935c9ec49ec656258073b5b24bdd043ea3b02c03a | 117751 | GPT_RAW_RESPONSE_APPLY_FORMAL.json |
| 8cd5e370b25d52c5c3349586df8ad173ed89c33b803e5ac9c4e65214527da231 | 2754 | GPT_RECEIPT_APPLY_FORMAL.json |
| caf016e902a6a80a58cffa20fa0c76b4f1e5b5939ae76f10b55b2f7167954275 | 9691 | REVIEW_APPLY_FORMAL_GPT.md |
| 9be561274ffd9eb7a478c658c567117005cbcada68f0bde77cff17360fb10851 | 3356 | step0\build_packet_rerun_stdout.txt |
| 5aa3c6f3b0d682b810425768bb4eb16ef4f822d963b6c39d506c6336ed8d3dc2 | 4920 | step0\DIFF_call_review_7b_to_apply.txt |

另有本报告。

## 6 需要说明的地方（逐条）

1. **收件会话不符，经负责人允许后执行**，见第 0 节。
2. **`python3` 换成 `python -I -B`**：本机 `python3` 解析到 `WindowsApps\python3.exe` 这个商店别名，`python` 是 3.9.13。重跑输出的临时包写在会话 scratchpad 的 `apply_step0\P.md`，不在任务目录里。
3. **调用脚本的修改范围比派发字面多出出处字段**，见第 2 节，完整差异在 DIFF 文件里。
4. **打包脚本读的文件**：被绑定的程序按自身设计读取它列出的 19 个文件，逐个文件的摘要见 step0 输出。路径都在 access 块的 READ 行内；没有任何读取落在含 truth、真值、sealed、封存、DEV_TRUTH、confirmation、judgement 的路径上。
5. **我自己打开的文件**：派发、CLAIMS 回执、打包脚本、C05 模板（本会话写的，复制用）。送出后又打开了指令文件，只为确认它对回复语言和篇幅有没有要求（没有），没有打开回复。
6. **密钥检查**：只查了进程环境里 `OPENAI_API_KEY` 有没有（只输出 True/False）。
7. **OpenAI 侧留存**：请求没设 `store`，按 API 默认，响应会存在 OpenAI 一侧；输入写入了 30 分钟的提示缓存（65,346 token）。
8. **`git diff --no-index` 的提示**：生成 DIFF 时 git 打印了 LF→CRLF 的提示，只是提示，两份脚本都没被改（送出后 C05 摘要仍是 5bae5860）。
9. **review 外写的东西**：只有 scratchpad 里的 `apply_step0\P.md` 和 `mock_apply\`。没有连任何服务器，没有改包、指令、打包脚本或任何研究文件。

交付到此为止，停下。
