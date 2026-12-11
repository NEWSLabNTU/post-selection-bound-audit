# CL645 把关记录（r2，取代同目录被拒收的未带 r2 的草稿）：CL417 M_X v3 训练终态与 S1（v3 对 v2）最终比对的读数

级别 1 - 写错的代价是在一条没有真正通过比对的 M_X 上开始准备 M_Y 的放行；恢复途径是 M_Y 放行前按本文件第 3 节取回原件重核，届时任何不符都还来得及拦下。
Action: read-only
写于 2026-11-27 10:18，审查方，skills 发布 `T5\cl635_skills_release_active`，核对纪律 v4 [C12]。收件：交付了 SSH 3029 号只读读数 [C01] 的会话。输入：该读数的原始输出 [C01] 与回执 [C02]；本机的判定器副本 [C03]；11-24 的放行稿 [C04]。写入目标：本文件与它的回执。下游：M_Y 单独放行的讨论。可能的花费：无；第 3 节请求的是一次只读取回，不启动、不停止、不改动任何进程或文件。

## 1 结论

以下全部是执行方读数（我没有连服务器），我核的是原始输出里的字段，并用自己的脚本重算。

- M_X v3 训练在这份读数里是成功终态：`terminal` 为 `completed_finished`，结果 `finished` [C05]；最后一步是第 100 轮、全局步 413,700；两次间隔 4 秒的快照里步日志的修改时间相同（2026-11-27 08:11:03，由我换算）；作业与训练入口两个进程已不在 [C06][C07]，watcher 仍在 [C08]，无 hold、无告警。
- 100 个检查点都已发布：我用脚本核了 100 行，每行的步数等于轮数乘 4,137，文件与摘要两栏全为真，`partial_tail` 为假 [C09]。
- S1 最终回执（08:11:15 至 08:12:50）是一份累计比对：E1 至 E4 通过，E5 覆盖的轮次经我的脚本核对恰为 1 到 100，判定 `ALL_HOLD` [C10]；观察器阶段为 `COMPLETE` [C11]，锁已释放。服务器上钉住的判定器摘要与本机副本 [C03] 相同（f7f0c372…，逐字符比对由脚本完成）。
- 按本机判定器的说明，E3 是逐步记录全部相同且覆盖每个被比轮次，E4 对暴露记录做同样的事。所以交接里说的“暴露尾部对账”已含在这份累计比对里，不需要另做。

## 2 对照 11-24 放行稿的 M_Y 门槛 [C13]

| 条件 | 现状 | 依据 |
|---|---|---|
| v3 成功终态 | 满足（执行方读数） | [C05] |
| 1 至 100 轮检查点完整，步与暴露日志验收 | 满足（执行方读数） | [C09][C10] |
| 无禁止差异 | 满足（执行方读数）：`ALL_HOLD` | [C10] |
| M_Y 的原位缺口关闭（smoke 真实入口优先停止、超峰值、超时的处置证据） | 未关闭 | [C13] |

负责人 11-23 的条件“v3 与 v2 的 100 个检查点无标签逐位比对通过之前不做 dev 打分”：比对一项按读数已通过。打分本身仍需 M_Y 训完并且是另一项决定，本文件不放行任何打分。

## 3 请执行会话做的一次只读取回（负责人同意后再发）

目的：让审查方能在本机核对原件，而不是核对读数里的摘录。范围限于下列文件的只读复制，连同各自的 SHA-256 清单：

1. `/home/thsxw/cl417_exposure/s1_v3v2_live_20261125_3022/records/after_099/` 下的 `stdout.txt`、`judge_stdout.txt`、`receipt.json`（读数里已给出三者摘要，取回后应一致）。
2. 该 `records/` 目录的文件名列表（不取内容），用来确认回执链从 `after_023` 到 `after_099` 没有缺号。
3. v3 的 `job/terminal.json` 与 `run_record.json`。
4. 一句话回答：放行稿所列 M_Y 原位缺口三项（优先停止、超峰值、超时），各自已有哪份同字节记录或无标签排演可作证据，路径与摘要；没有的写“没有”。

不要做的事：不启动 M_Y，不动 watcher，不删任何文件，不读任何 dev、确认集或封存的标签与分数。遇到与本文件第 1 节不符的原件，停下并报告，不自行解释。

## 4 我没有核的

- 服务器上的一切状态都是执行方读数。
- `after_099` 的比对原件与判定器原始输出还在服务器上，我读到的是读数里的摘要行；这就是第 3 节要取回的原因。
- 读数展示了首末两份回执；中间各份我没有看到，累计比对已覆盖 1 到 100 轮，所以不影响第 1 节的结论。

```claims
C01 | sha  | T5\cl131_post_seed2_tools\phase_b\ssh_log\3029_10.4.42.241\stdout.txt | ef5d7933825db17a9f711d3a9cf94273a69b563e09184d81130e2a4c56e0a91f
C02 | sha  | T5\cl131_post_seed2_tools\phase_b\ssh_log\3029_10.4.42.241\meta.json | 29b7a394c22debb2c9d30488618683d1d01ee97513b322d9a16e4dff62556cc0
C03 | sha  | T5\cl417_exposure_retraining\checks\20261123_cl612\compare\judge_v3v2_cl612_r2.py | f7f0c372f88d63c74b432bfdaec25d38f17852ad1bdbc0c5e481318a7d747196
C04 | sha  | T5\cl613_cl417_cl612_gate\RELEASE_DRAFT_CL417_v3_MY_20261124.md | f2783af06c31d3240bdb5f2c380f97df469a054eda97808e2e49d0bc5b1a2be9
C05 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\3029_10.4.42.241\stdout.txt | regex "terminal": "completed_finished", "terminal_result": "finished" | exactly 1
C06 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\3029_10.4.42.241\stdout.txt | 4 | contains "identity 4027908 False"
C07 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\3029_10.4.42.241\stdout.txt | 5 | contains "identity 4028019 False"
C08 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\3029_10.4.42.241\stdout.txt | 6 | contains "identity 3927280 True"
C09 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\3029_10.4.42.241\stdout.txt | 11 | contains "[100, 413700, true, true]], "partial_tail": false"
C10 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\3029_10.4.42.241\stdout.txt | 15 | contains ""status": "ALL_HOLD", "verified_epoch": 100"
C11 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\3029_10.4.42.241\stdout.txt | regex "phase": "COMPLETE" | exactly 1
C12 | sha  | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C13 | line | T5\cl613_cl417_cl612_gate\RELEASE_DRAFT_CL417_v3_MY_20261124.md | 27 | contains "独立的 M_Y 门槛"
```
