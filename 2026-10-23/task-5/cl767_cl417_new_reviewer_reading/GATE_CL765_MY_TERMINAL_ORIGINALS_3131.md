# CL765 把关记录：M_Y 终态原件取回（SSH 3131）交付 [C01]，接受

级别 1 - 写错的代价是带着一份没有真正核过的 M_Y 终态去准备暴露对的评估；恢复途径是原件由运行长期保存，可随时重取重核，在任何打分之前都来得及。
Action: none
写于 2026-11-29 10:04，CL417 新审查会话，skills 发布 `T5\cl635_skills_release_active`，核对纪律 v4 [C02]。输入：交付报告 [C01] 及其回执 [C03]、SSH 3131 的原始输出与回执 [C04][C05][C06]、三份原件与清单 [C07][C08][C09][C10]、取回脚本 [C11]、复核脚本 [C12] 与两份输出 [C13][C14]、验收计划 [C15]、范围记录 [C16][C17]、P2 原记录 [C18]、派发 [C19]。写入目标：本文件与回执。下游：暴露对 (v3, M_Y) 评估讨论的准备。可能的花费：无。本文件不放行任何 dev 打分或受保护标签的读取。

## 1 结论：接受

M_Y 训练在原件里是成功终态，运行身份唯一且未续训，第 1 到 100 轮检查点记录齐全、每轮 4,111 步，末轮摘要与终态文件一致 [C07][C09][C25]。下表除注明“执行方读数”外，都是我在本机用自己的脚本对原始字节重算的结果；服务器上文件的当前状态我没有连服务器看，取回的字节是 09:55:10–09:55:12 那一刻的。

## 2 核对表

| 项 | 来源 | 结果 |
|---|---|---|
| 报告摘要与回执 | 报告 [C01]；回执 [C03] 第 2 行 `draft sha256 after fill` 与末行 | 本机摘要 3daf455d… 等于回执记录值；28 条 claims 全 MATCH，`RESULT: PASS` |
| 只连了一次 | `ssh_log\index.jsonl` 末三行 | 3129（04:13）、3130（09:40）、3131（09:55）；3130 之后只有 3131 |
| 发出的就是取回脚本 | 回执 [C06] `request_sha256`；脚本 [C11] | 1b466f50…；本机脚本摘要相同；ssh_log 里的 request.txt 去回车后与脚本逐字节相同 |
| 取回脚本只读 | 脚本 [C11] 第 1–53 行全文 | 先 `nvidia-smi`，断言主机与账户；三件逐级以 O_NOFOLLOW 打开、校验普通文件与属主、按上限读、前后 mtime 不变才输出；无写入、无进程操作 |
| 传输完整 | 原始输出 [C04] 第 2–4 行；原件 [C07][C08][C09] | 我解码三件：长度与摘要等于服务器打印值，且与本机原件逐字节相同（822 / 52,445 / 65,129 字节） |
| 终态一致 | 原件 [C07] `state`、`result.terminal_state`；3130 采样 | `completed_finished`、`finished`，与 3130 相同 |
| 身份一致、未续训 | 原件 [C09] 第 1 行；原件 [C08] | lineage 共 101 行：1 条 run_start（run_id 7c6db4d3…，root_id 为 M_Y 身份，`resume_origin` 为空）与 100 条检查点记录；run_record 的 `run_identity` 为 M_Y 身份，其 `binding_config_sha256` 等于 run_start 的同名栏（06195d07…）；run_record 的路径含同一 run_id |
| 检查点记录完整 | 原件 [C09] | 轮次恰为 1–100 各一条；每条全局步 = 轮次 × 4,111；每条摘要为 64 位十六进制 |
| 末轮摘要一致 | 原件 [C09] 第 101 行；原件 [C07] `last_complete_checkpoint` | 两处摘要 c1a4580d…、路径、轮次 100、步 411,100 相同 |
| lineage 末尾完整 | 原件 [C09] | 以换行结束，全部行可解析 |
| 训练的就是 P2 名单 | P2 原记录 [C18] 的 M_Y `frozen_manifest_sha256`；M_Y 正式启动脚本 [C20] | 27d145bb…，等于该脚本第 131 行要求的清单摘要（不符即 STOP）；r3 预查已在启动前核过它（执行方读数，11-27） |
| P2/T1 两个比值 | P2 原记录 [C18] `t1`；设计 [C21] | 我用分数重算：r_samples = 3,292 ÷ 527,852 = 823/131963 ≈ 0.0062，r_steps = 2,600 ÷ 412,400 = 13/2062 ≈ 0.0063，均 < 0.10；两臂删除车日／录制 22/69、23/81 与设计相符 |
| 计划步数 = 实际步数 | P2 原记录 [C18]；本件原件；M_X v3 终态把关 [C22] | M_Y 计划 411,100 = 实际末轮全局步；ceil(526,206 ÷ 128) = 4,111、ceil(529,498 ÷ 128) = 4,137，与两臂每轮实际步数一致 |
| 甲（日志验收） | 报告 [C01] 第 19 行；3040 判定输出 [C23] | 成立：已登记工具只验收了 M_Y 前 73 行的步与暴露记录（ALL_HOLD）；没有全程验收记录 |
| 乙（disturbed 两栏） | 原件 [C07] | 原样：`disturbed` 为 true；`affected_epochs` 为第 1 轮两个、轮间或轮外三个其他进程号；策略 `continue_disclose` |
| 验收计划先于首次运行 | 范围记录 [C17] 第 11–14 条工具调用 | 次序：写复核脚本（9）→ 算其摘要（10）→ 写验收计划（11）→ 替身运行（12）→ SSH（13，先断言脚本与包装器摘要、索引里无此请求）→ 实件复核（14，先断言复核脚本摘要 bfd2916a…）；现摘要仍为 bfd2916a… |
| 复核脚本的检查能失败 | 复核脚本 [C12] 第 126–192 行；替身输出 [C14] | 12 个单项反例都由预期的那条检查拒绝；读过各检查的判据，全部在不成立时抛出 |
| 破坏性命令 | 范围记录 [C16][C17] 全部 15 条 | 三次写入都是本任务目录的新文件；无删除、无训练控制、无远端写入 |

## 3 两处与核对纪律的出入（不影响接受）

1. 第 4 条工具调用在 `cl417_exposure_retraining` 下递归列文件名，以找 P2 记录。核对纪律 D 节只许在派发点名的路径里检索，而派发第 2 节第 4 项要求“若已在本机，给出本机路径”，却没写去哪里找。起因在派发（旧主审查会话写的）。执行方排除了 truth、sealed、confirmation 与 dev，没有列出受保护路径。今后派发若要执行方在本机找一份文件，写明目录（TALLY +1，属“派发未点名检索范围”）。
2. 复核输出写在任务目录根下而非 `records\`。属工程格式，不改任何结论。

## 4 对评估讨论的含义（审查方意见，不是裁定）

- 终态、身份、检查点链这三项设计 §5.3、P4 要求的无标签前提，在 M_Y 上已由原件核过。评估之前仍须做 P4 的管线自检（T1–T5、置换与批次翻转）和 P5 的入口与授权。
- 原件说明训练读的是 P2 名单，但没有一份记录逐样本核过 M_Y 实际见过的样本都在名单内（只核了前 73 行与 smoke 相同）[C23]。设计 P1 要求“核加载器仅从过滤名单取样”[C26]。写评估走查时我先查 P1 当时的证据；若没有，补一次无标签核对：M_Y 的暴露记录对照名单 27d145bb…。这正是暴露检验所干预的东西，代价是一次只读。
- `disturbed=true` 两臂都有，按 `continue_disclose` 在论文里披露。M_X v3 在同样有他人进程的情况下与 v2 逐位相同，这说明与他人共卡没有改变 M_X 的训练数值；M_Y 没有孪生运行，同一判断对它只是推断。

## 5 我读了什么

全文：报告、验收计划、取回脚本、复核脚本、两份复核输出、三份原件（以脚本解析）、清单、3131 回执与原始输出（以脚本解码）、范围记录与投影记录（15 条工具调用逐条打印）、P2 原记录的 `t1`、`arms`、`summary` 三节、核对纪律 v4 [C02]（按固定规则开的一行背景，第 1–58 行）。部分：共享扫描输出前 3,000 字符；run_record 只读了 `run_identity`、`binding_config_sha256`、`launch_record`、`startup`、`reservation`、`status` 几栏。未读：P2 原记录的逐车日与逐录制明细（共约 60 KB，本把关只依赖它的三节汇总）。

```claims
C01 | sha | T5\cl765_cl417_my_terminal_and_handoff\REPORT_CL417_MY_TERMINAL_ORIGINALS_3131.md | 3daf455d6940c10dbef2c626ed1546f92f0bb03a69bbe9815f2f8b6bcf6ff571
C02 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C03 | output | T5\cl765_cl417_my_terminal_and_handoff\CLAIMS_REPORT_CL417_MY_TERMINAL_ORIGINALS_3131.txt | regex draft sha256 after fill: 3daf455d6940c10dbef2c626ed1546f92f0bb03a69bbe9815f2f8b6bcf6ff571 | exactly 1
C04 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\3131_10.4.42.241\stdout.txt | 03e4ac93218f9342f3870fc6354b978a0631a07a4eb73d356e113de465d58ea4
C05 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\3131_10.4.42.241\stderr.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C06 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\3131_10.4.42.241\meta.json | regex 1b466f50757d19e0c3ad3dd19383c0321118ce5fe68c5d23a0b6ab0a6e659062 | exactly 1
C07 | sha | T5\cl765_cl417_my_terminal_and_handoff\originals_3131\terminal.json | f127abe6d512ffb6fff3db580389e2f04349dc697654d17bb0114a17805a61ae
C08 | sha | T5\cl765_cl417_my_terminal_and_handoff\originals_3131\run_record.json | 13ebe8d65664a25d30fea01a75c70d24b6175bdafa90ab8820d4852e31cfd03b
C09 | sha | T5\cl765_cl417_my_terminal_and_handoff\originals_3131\RUN_LINEAGE.jsonl | c641300e5f3cb133f7aeb1c01a688977ca75e525e8dff95ef66bd1f75b8e2da3
C10 | sha | T5\cl765_cl417_my_terminal_and_handoff\originals_3131\SHA256_MANIFEST.json | d396444b8000873c46163ddc5ee17b26aef3be32d186bd22a706910ba04bbff8
C11 | sha | T5\cl765_cl417_my_terminal_and_handoff\read_241_my_terminal_originals_once.sh | 1b466f50757d19e0c3ad3dd19383c0321118ce5fe68c5d23a0b6ab0a6e659062
C12 | sha | T5\cl765_cl417_my_terminal_and_handoff\verify_my_terminal_originals.py | bfd2916af7790f40f923b7d621f0b0cbe6543a402645ec609bdaea931163429d
C13 | sha | T5\cl765_cl417_my_terminal_and_handoff\verify_my_terminal_3131_first.txt | d0f27e5a012ff402af3f00da069eb3a4c0605bdd857aa06f6fdc6ba8024b8bef
C14 | sha | T5\cl765_cl417_my_terminal_and_handoff\verify_my_terminal_fixture.txt | 4282ba5d119981afe08ff38bcc1e2fa282a13060fb4aff0a809d40275415c95c
C15 | sha | T5\cl765_cl417_my_terminal_and_handoff\ACCEPTANCE_PLAN_CL765.md | 35d453044deb815dbf68de4edc1c17d9735321815a8004b35c2d900873a77493
C16 | sha | T5\cl765_cl417_my_terminal_and_handoff\scope_codex_3131.txt | 3db66ae94bc4b2404219ced2e97beb8f882efeca40ac9be660933764a68ae843
C17 | sha | T5\cl765_cl417_my_terminal_and_handoff\scope_codex_projected_3131.jsonl | c30a94eb74588244b9e8581c7a1dd8688aa746f1db234f145fb3c6f04e8e6b8e
C18 | sha | T5\cl417_exposure_retraining\lists\P1_P2_RESULT.json | 3012b9d0b12479edce7cc24c6979d44719cb14564dc1169c60038ee531fb467d
C19 | sha | T5\cl765_cl417_my_terminal_and_handoff\DISPATCH_CL765_CL417_MY_TERMINAL_ORIGINALS.md | 8a3ef613f6109f0b1c17d6a90aa9f5fa87d8cb29d1a97d53c82f8c56f0d24eeb
C20 | line | T5\cl613_cl417_cl612_gate\codex_repair_20261124\package_final\scripts\00000000_04_00.0\cl417-my-s20261007-v3\start_241.sh | 131 | contains "27d145bb73e1d8cb1f1535c0e0ca630185752654f62a7c0ad1fd71293bb7c4f9"
C21 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 112 | contains "23／81／1,184"
C22 | line | T5\cl645_cl417_mx_v3_terminal\GATE_CL417_MX_V3_TERMINAL_AND_S1_FINAL_r2.md | 12 | contains "每行的步数等于轮数乘 4,137"
C23 | sha | T5\cl650_cl417_my_launched\comparison_r4_smoke_3040\judge_stdout.txt | 0e3bc6ce1d31fe2cf8b8036a943e1aa2af9d616f664eb9a847929f5ae250e4d2
C24 | output | T5\cl417_exposure_retraining\lists\P1_P2_RESULT.json | regex "27d145bb73e1d8cb1f1535c0e0ca630185752654f62a7c0ad1fd71293bb7c4f9" | exactly 1
C26 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 249 | contains "核加载器仅从过滤名单取样"
C25 | output | T5\cl765_cl417_my_terminal_and_handoff\originals_3131\RUN_LINEAGE.jsonl | regex "resume_origin":null | exactly 101
```
