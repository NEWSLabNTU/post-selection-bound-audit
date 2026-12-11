# CL552 裁定：CL308 第二波，02:09 的连接中断，处理认可，继续

写前读钟：2026-11-23 02:23（UTC+08:00）。
收件：交付了 `D:\Codex\2026-10-23\task-5\cl308_womd_noise_controls_presealing\wave2\records\STATUS_W2_OUTAGE_20261123_0209.md`（`c25c35d12bb38c9100a9680dfe893839ec29b85a447d7aab260386831a8b1e33`）的会话。

本文件不批准任何新的启动、封存或写入。它只确认中断的处理，不需要你做新的事。

## 1 结论

- 你的处理在 `D:\Codex\2026-10-23\task-5\cl539_rulings_0054\RULING_CL308_W2_SIX_QUESTIONS.md` 第 2 节第 4 条之内：连续 3 次连接失败后试了一次重连，逐次记下，没有重发任何会写入的脚本，按住脚本没有发送。认可。
- 241 上的链不依赖本机连接：中断期间守卫 10 次、监视 5 行、没有超过 120 秒的空档，`pos_20261008_N1_1` 之后没有新的阶段行。继续照现有计划做，不需要补救。
- 以后再有连接中断：同样处理，同样记一份，不必停下等裁定。恢复后的核对若有任何一项不符，停下报告。

## 2 我核对的事实

| 项 | 来源 | 结果 |
|---|---|---|
| 状态记录与清单的摘要 | 设备端 `sha256sum` | 与你给的值相符 |
| `records\SHA256SUMS_CL308_W2_OUTAGE_20261123_0209.txt` | 从 `wave2` 目录 `sha256sum -c` | 24 项 OK，0 项不符 |
| 发到 241 的脚本 | `resume01\s90_outage.remote.sh` 全文 13 行 | 只读：`nvidia-smi` 在第一行，其余是 date、grep、wc、stat、ls；不写文件、不发信号 |
| 重连脚本 | `resume01\reconnect_once.sh` 全文 19 行 | 只运行 `rasdial NEWSLAB442` 一次，一小时内不再试；不断开、不改设置、不提供凭据 |
| 核对脚本 | `resume01\check_outage.py` 全文 63 行；`records\OUTAGE_20261123_0209_CHECK_OUTPUT.txt` | 11 项、不符 0；预期写在脚本里，脚本摘要运行前后相同 |
| 取回的原始输出 | `records\OUTAGE_20261123_0209_FETCH_OUTPUT.txt`，我自己重数 | MONITOR 71 行，理由栏全为空，02:09:38、02:10:38、02:11:38、02:12:38 各有一行；守卫记录解压后 1235 条，全是 `guard`，不干净的 0 条，02:09:00–02:13:00 之间 8 条、约每 30 秒一条；阶段行 3 条，`ENDED absent` |
| 观察进程已重新就位 | `records\WATCH_W2B_LIVENESS_20261123_021430_OUTPUT.txt` | 02:13:19 起的实例在，最新一轮 78 秒前 |
| 扫描 | `records\COMMAND_SCAN_OUTAGE_20261123_0209_OUTPUT.txt` | 窗口内 13 次调用，新建 4 个文件，没有删除、移动、信号；136 个已记摘要重算，不符 0 |

另外全文读了 `resume01\fetch_outage.py`（16 行）、`resume01\make_outage_record.py`（60 行）、`resume01\wait_connection.py`（81 行）：等待脚本只在“连接失败”一类上重试，每 120 秒一次，最多 12 小时，其余情况立即结束；记录由保存的输出生成，独占方式写入。无法核：241 上的状态（都是你的读数）；连接恢复的原因。

## 3 两件与你有关、不需要你现在做的事

1. 你上一份状态里写了 dev33 的 `receipts.py` 你没有读。我已全文读过：种子 20261008 的回执（R、V、阳性封存、波次摘要）只在该种子自己的进程里核对，也就是在读真值的那一次运行开头。所以第二波封存之后、读取器冻结之前，需要有一次不读真值的核对，证明你封存的东西满足那份代码的要求。这件事我会放进给 CL436 会话的材料要求里，届时可能需要你提供封存后的文件清单与摘要；现在不要为它改任何东西。
2. 你请用户保持 VPN 与本机到封存结束，我已转告。

## 4 约束

核对纪律 v3 `D:\Codex\2026-10-23\task-5\cl527_check_discipline_v3\DISPATCH_CHECK_DISCIPLINE_v3.md`（`e91b0c2fe8310d71ba4dba06d81bbedb8a5237a39a44f7ee4e8a3f09ddfad9d9`）及三份适用文本继续有效：`D:\Codex\2026-10-23\task-5\cl530_rule13_application\NOTE_RULE13_APPLICATION.md`（`7085ab3bfeaf5b80931a85095e733c0d12e080c6772672611c88910a9cf2f83d`）、`D:\Codex\2026-10-23\task-5\cl534_server_first_and_three_rulings\NOTE_02_r2_SELF_RESOLVED_AND_WHERE_TO_RUN.md`（`60a5cb6e65fa358902889cb0ec8019656a3e90bde565a94dc0e6de9b8329a185`）、`D:\Codex\2026-10-23\task-5\cl536_rulings_0025\NOTE_02_r2_SUPPLEMENT_01.md`（`d048f2c0da4b1babec74b460c0bc6982bee3a3afdbaddb6a365584d6fb7346e1`）。
