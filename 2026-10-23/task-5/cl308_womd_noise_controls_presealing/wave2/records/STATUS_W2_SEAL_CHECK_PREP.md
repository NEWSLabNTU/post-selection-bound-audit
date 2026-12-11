# CL477 第二波：种子 08 封存与验收核对的准备

写前读钟：2026-11-23 08:24（+08:00）。本文件不批准任何启动；这些脚本只读，08 的读取在链结束之后。

## 1 冻结的文件

`SEAL_CHECK_PRE_RUN.sha256`（`e3331458ba24f49b45db5cbaf6b7cf1fb408165e5609099ef9fac2d8a4131636`），逐行：

```
454f1454fc865407b06f6d5619b8a172e82dbf3409d1178f7009b803cd8625b8 *resume01/s91_seal_accept_02.template.sh
09e8fe9afaf4a3561ae67efce21f40e90cf0be35d3f387c37e0e4aab14ba1c5e *resume01/fetch_seal_02.py
52c6647a5cd11f4db75880f8867c6086f2a0834b569dcc983f97c82e120e3431 *resume01/check_seal.py
b5bf69c1ed19c35decc92132728352937ce053cc0c9e5eb5f8a662934396ccb5 *resume01/check_seal_03.py
f672d9cec077ac4b248dac303cd427bdcfc13758cbe05f84d234b0dba799840f *resume01/run_check2.sh
dfab249dbce805711d1bddc3925cd9e47e22447cc42c5e42d2ae60898e809d83 *records/review_binding_now/RAW.txt
069cfdaa7b8816fc8148f997de627ba5044f442781edb8449717bf748dcd968e *records/manifest_w2.sha256
034c80588aa1608846393d0f7016ae79dca715e560524242d7ed9d4e693099bc *records/ARCHIVE_WAVE1.json
137e83277299a7f16192dc265b8d0ce06c7ff7856a11e6b716dc6d93c1448aab *records/review_w2a_close/CODE_PIN.json
5a34bbfd52b3366824dfc6127d79e306dea1482dd139fa92ed88f688ea7321c7 *records/review_w2a_close/GATE_V_20261008.json
cef43b2885fafcfc15f5f7a28316934663c1617a6b8cbc16d25cd0fd073a85dc *records/review_r_20261008/GATE_R_20261008.json
6918ead2ad4d660dbf98a088920711b938700fada36f1febb58abf168ff8eed7 *../wave2_plan/proposed/cl308_common.py
330e9ddaa3c097d578cd6f95fded5524f60650ebd2e9024a6b997c7be1440e25 *records/PARTITION_REVIEW_PRE_RUN.sha256
e807feddf17916989204c73e62c7c19442bd7f67c544992d6d7ab101446578ec *records/SHA256SUMS_CL308_W2_PARTITION_N1_0.txt
80f06454e097c95bed13fd7ba31e9a8ad6a113179a4c1f8b06c674e5166d0d40 *records/PARTITION_REVIEW_N1_0_CHECK_OUTPUT.txt
```

- 远端：`s91_seal_accept_02.template.sh`，只读；只回传摘要、大小、计数、无场景的日志行；两份回执只在其 `fail_samples` 为空时以 base64 回传；不读分片字节，不传清单行、分片名、场景号。
- 本机：`check_seal_03.py`（在 `check_seal.py` 上做 13 处替换，差异原样印在输出开头）。67 项核对；预期值全部从文件读出：`review_binding_now/RAW.txt` 的 D 行、本地 R/V/钉副本、第二波 common 的常量、`ARCHIVE_WAVE1.json`、十个分区核对的输出。

## 2 演练（种子 07 的存档封存，241 上只读）

| 读取 | SSH | 核对 | 结果 |
|---|---|---|---|
| `SEAL_REHEARSAL_20261007_FETCH_OUTPUT.txt`（`f0e3989c772ca1d3c449c91ee41454dedde996c696c4c104becf32d3222f975a`） | #2084 | `SEAL_REHEARSAL_20261007_CHECK_OUTPUT.txt`（`3fc9e749544c94bc11b670457871240247429d4b64eed9baa3d39abc67a4e68c`） | checks 67, different 1 |
| 同上 | 同上 | `SEAL_REHEARSAL_20261007_CHECK_02_OUTPUT.txt`（`564820f65ac8216dcb22cb78e20934ded0e0fe60c37fede0a19c2b20b68547fe`） | checks 67, different 0；self-test mutations 20, missed 0 [] |
| `SEAL_REHEARSAL_20261007_FETCH_02_OUTPUT.txt`（`442685d634f87c910361f0264211661a42b7ce4d357059677bea2cce70e585d7`） | #2091 | `SEAL_REHEARSAL_20261007_CHECK_03_OUTPUT.txt`（`6756c3cca324f0bd3768094de73b0a1226dbb3b63a06d871549486d27979d694`） | checks 67, different 0；self-test mutations 24, missed 0 [] |

## 3 按说明 02 第 2 版 B 节自行处理的两项（单列）

**案例 5（核对脚本的解析）。** 第一次输出 `SEAL_REHEARSAL_20261007_CHECK_OUTPUT.txt`（`3fc9e749544c94bc11b670457871240247429d4b64eed9baa3d39abc67a4e68c`） 只有一项不符：`S4 manifest kinds`。诊断 `SEAL_REHEARSAL_20261007_DIAG_KINDS_OUTPUT.txt`（`0e847587d7f216d6016c6b8c1209e9060fd88518b5237dcac84555d16f212e6f`） 只印原始值：远端 awk 把整段 `"kind":"HEADER.json"` 印出，解析按裸名 `HEADER.json` 取。计数本身（4×10、51492）正是预期。修正另存 `check_seal_02.py`，只改这一行，预期值不动，不再向服务器发送，在已存输出上只再跑一次：`SEAL_REHEARSAL_20261007_CHECK_02_OUTPUT.txt`（`564820f65ac8216dcb22cb78e20934ded0e0fe60c37fede0a19c2b20b68547fe`）。差异见该输出开头。

**案例 6（代理调用扫描）。** `AGENT_SCAN_SEALPREP_wf_bbcdb194-5fd_OUTPUT.txt`（`0fde28aa851c013626a6cf8103a7a80dc672577c25ba84f9bdfc0ea2fa5550ea`） 报一处 OUTSIDE：综述代理的 `SubagentHandback`，即代理交回最终文字的通道，与 `StructuredOutput` 同一角色，不读文件、不检索。修正另存 `scan_agent_calls_04.py`，只把它与 `StructuredOutput` 同等看待；每次 Read、Grep 仍按同一份点名清单比较。再跑一次：`AGENT_SCAN_SEALPREP_wf_bbcdb194-5fd_04_OUTPUT.txt`（`f6c438982678724ff47390218bc5226ac6348421f703d5bf2c6f83bd2db0c6d8`）。这一处是否算越界，请审查方裁定。

另一工作流的扫描：`AGENT_SCAN_SEALPREP_wf_cd2f1bed-268_OUTPUT.txt`（`c4d2b60ebd3a05d443ca4a5a820cb2b82cefd02c3f58c08bc3c3115f6e7c9ff4`）。

## 4 只读审查工作流（4 个视角 + 各 1 个反驳者）

原始结果：`SEAL_CHECK_ATTACK_WORKFLOW_RESULT.json`（`6c60e0f58a9840b793626bd4725d3a810667e5b5a90dcc54857ed93189ab29fd`）；映射工作流：`SEAL_ACCEPT_MAP_WORKFLOW_RESULT.json`（`3779bf42241b5e80b1e70ab7370dbd7439a62b67e67aacea778a25db688d59e8`）。

| 视角 | 编号 | 类别 | 反驳者 | 处理 |
|---|---|---|---|---|
| false-fail-08 | F1 | false_fail | 成立 | 程序：08 只在看门脚本报 chain_ended 之后读取（写进 `fetch_seal_02.py` 文首） |
| false-fail-08 | F2 | false_fail | 驳回 | 不改 |
| false-fail-08 | F3 | false_fail | 驳回 | 不改 |
| false-pass-08 | F1 | false_pass | 成立 | `check_seal_03.py` 改动 d |
| false-pass-08 | F2 | false_pass | 驳回 | 不改 |
| false-pass-08 | F3 | false_pass | 驳回 | 不改 |
| false-pass-08 | F4 | coverage_gap | 驳回 | 不改 |
| false-pass-08 | F5 | coverage_gap | 成立 | `check_seal_03.py` 改动 e |
| false-pass-08 | F6 | false_fail | 驳回 | 驳回；已核启动器 `now()` 带 `+0800`，可解析 |
| remote-script | F1 | rule_breach | 驳回 | 虽被驳回，仍改：模板 _02 只传守卫刻、未查事件只计数（改动 c） |
| robustness | F1 | crash | 成立 | `check_seal_03.py` 改动 b、f |
| robustness | F2 | crash | 成立 | `check_seal_03.py` 改动 b |
| robustness | F3 | false_pass | 驳回 | 不改 |
| robustness | F4 | false_fail | 驳回 | 不改 |

## 5 种子 08 的读取程序

1. 等看门脚本的读数出现 `chain_ended`（`CHAIN_ENDED.json` 已在）。只见验收 rc 不读：启动器在链退出后至多一个 30 秒间隔才写这份记录。
2. 先核 `SEAL_CHECK_PRE_RUN.sha256`；再 `fetch_seal_02.py 20261008` 一次，不重发（退 4、7 或断线算状态不明，只读确认）。
3. `check_seal_03.py 20261008 <目录> --self-test`。任何 DIFFERENT：照第 1 条存下第一次输出、停下报告，不改脚本、不换比较法。
4. 封存或验收失败时，远端脚本不传回执，只传计数、摘要与日志行（CL539 第 5 条）。

## 6 演练没走到、只在 08 上才走的分支

- A2 的回执文件时间上下界；A4 与十个分区核对的比对；V2；S7“钉绑定本种子”；G2 从封存开始到验收结束的守卫区间；`CHAIN_W2B` 为 `1 1 0`；`CHAIN_ENDED` 的解析。审查工作流专门看了这些分支（第 4 节）。

## 7 未核

- 分片字节与内容（约 35 GB；封存与验收各自重算过）；身份映射的行；CL250 账本三个文件与检查点（封存只抄常量；验收自己算了账本摘要）；封存时刻的代码字节（只有读取时）；读数之间的 STOP / YIELD。
- 仍在用的分区读取模板 s89 照旧传 `"event": "guard` 开头的整行；未查事件至今 0 次（各分区核对）。若出现，其报错文本可能带别的进程的命令行；s89 不改，记在这里。
