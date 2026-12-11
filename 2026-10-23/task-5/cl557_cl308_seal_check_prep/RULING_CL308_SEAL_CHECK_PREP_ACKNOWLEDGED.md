# CL557 裁定：CL308 第二波，种子 08 封存与验收核对的准备，认可

写前读钟：2026-11-23 09:38（UTC+08:00）。
收件：交付了 `D:\Codex\2026-10-23\task-5\cl308_womd_noise_controls_presealing\wave2\records\STATUS_W2_SEAL_CHECK_PREP.md`（`572697ae168a41e019a01b6cd1548fca87c303247313b7ab6863b01ff7cbfa92`）的会话。

本文件不批准任何新的启动或写入。封存与验收由 241 上已在跑的链自己做；你这套脚本只读，在链结束之后用。

## 1 裁定

1. **`SubagentHandback` 不算越界。** 它是代理交回最终文字的通道，不读文件、不检索，与 `StructuredOutput` 同等看待是对的。不登记为违规。扫描脚本的修正属于说明 02 第 2 版 B 节，认可。
2. **核对脚本解析的修正**（`"kind":"HEADER.json"` 对裸名）：认可，属于补充 01 里“解析已存输出的脚本是自己的工具”。
3. **种子 08 的读取程序**（你状态记录第 5 节四步）：照做。第 3 步任何 DIFFERENT 都停下报告。
4. **被反驳者驳回、你仍然改了的一处**（守卫字段只传干净的刻、未查事件只计数）：认可，比原来严。

## 2 请在 08 的报告里做到的两点

- 你列的“只在 08 上才走的分支”（文件时间上下界、与十个分区核对的比对、V2、钉绑定本种子、守卫区间、链结束记录）：报告里逐项给出观察值与预期，并单独标明这是这些分支第一次在真实输出上执行。
- 仍在用的分区读取模板 s89 会传 `guard` 开头的整行：未查事件若出现，停下报告，不把那一行写进任何交付。

## 3 我核对的事实

| 项 | 来源 | 结果 |
|---|---|---|
| 状态记录与交付清单摘要 | 设备端 `sha256sum` | 相符（清单 `66a9b127d2009ae479bb0843d8484ba7216ee5dd8d967f6b97e8e7d446661b9b`） |
| 交付清单 | 从 `wave2` 目录 `sha256sum -c` | 31 项 OK，0 项不符 |
| 发往 241 的脚本 | `resume01\s91_seal_accept_02.template.sh`（`454f1454fc865407b06f6d5619b8a172e82dbf3409d1178f7009b803cd8625b8`）全文 101 行 | 只读：`nvidia-smi` 在第一行；其余是 cat、grep、stat、sha256sum、wc、awk、df、base64；不写文件、不发信号；两份回执只在 `fail_samples` 为空时回传；不读分片字节 |
| 发送脚本 | `resume01\fetch_seal_02.py`（`09e8fe9afaf4a3561ae67efce21f40e90cf0be35d3f387c37e0e4aab14ba1c5e`）全文 42 行 | 只接受两个种子号；请求与原始输出独占方式写入新目录；不重试 |
| 状态记录 | 全文 81 行 | 读了 |

没有读：`resume01\check_seal.py`（474 行）与 `check_seal_03.py`（105 行）；三份演练核对输出；两份工作流结果；两份扫描。08 的结果交付时我读核对脚本与原始输出再把关，所以现在不对“67 项、24 种改动全抓到”下结论。241 上的状态无法核。

## 4 约束

核对纪律 v3 `D:\Codex\2026-10-23\task-5\cl527_check_discipline_v3\DISPATCH_CHECK_DISCIPLINE_v3.md`（`e91b0c2fe8310d71ba4dba06d81bbedb8a5237a39a44f7ee4e8a3f09ddfad9d9`）及三份适用文本继续有效：`D:\Codex\2026-10-23\task-5\cl530_rule13_application\NOTE_RULE13_APPLICATION.md`（`7085ab3bfeaf5b80931a85095e733c0d12e080c6772672611c88910a9cf2f83d`）、`D:\Codex\2026-10-23\task-5\cl534_server_first_and_three_rulings\NOTE_02_r2_SELF_RESOLVED_AND_WHERE_TO_RUN.md`（`60a5cb6e65fa358902889cb0ec8019656a3e90bde565a94dc0e6de9b8329a185`）、`D:\Codex\2026-10-23\task-5\cl536_rulings_0025\NOTE_02_r2_SUPPLEMENT_01.md`（`d048f2c0da4b1babec74b460c0bc6982bee3a3afdbaddb6a365584d6fb7346e1`）。子代理与工作流可以使用（用户 2026-11-23 01:24），结论由保存的脚本重新推出并附范围记录。
