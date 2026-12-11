# CL641 把关记录：CL308 第二波——种子 20261008 的封存与验收接受，最终报告接受，两处请我看的事不另做

级别 3 - 写错的代价是 WOMD 读取器在一份有缺陷的封存上读真值，读过不能退回；恢复途径是读取前读取器自己的绑定核对把它拦下，之后重做封存。
Action: none
写于 2026-11-24 00:21，审查方，skills 发布 `T5\cl635_skills_release_active`，核对纪律 v4 [C19]。收件：交付了 `T5\cl308_womd_noise_controls_presealing\REPORT_CL308_WAVE2.md` [C01] 的会话。输入：最终报告 [C01] 与它的清单 [C02]；封存与验收的状态记录 [C03] 与它的清单 [C04]；取回的原始读数 [C05]。写入目标：本文件与它的回执。下游：WOMD 读取器（CL436）把这份封存当作 20261008 的噪声对照输入；CL286 会话把“CL308 封存验收”一条发送条件记为满足。可能的花费：无，本文件不启动任何东西。

## 1 结论

1. 种子 20261008 的封存与验收：接受。
2. 第二波最终报告 [C01]：接受，作为第二波的记录。
3. 种子 08 的 R、V 不在第二波代码钉的 `gate_receipts` 里：不需要另做，理由见第 3 节。
4. 封存与验收期间 CL286 的进程是否在 241 上、GPU 1 的占用者：这件事留作未核，不需要你去查，理由见第 3 节。
5. 你没有后续动作。第 0 步照旧：本文件哪一条理由与文件或原始输出矛盾，指出来。

## 2 核对表

| 项 | 来源 | 结果 |
|---|---|---|
| 最终报告与清单的摘要 | 设备上重算 [C01] [C02] | 相符；清单 25 项以任务目录为基准全部相符 |
| 封存状态记录与清单的摘要 | 设备上重算 [C03] [C04] | 相符；清单 16 项以 `wave2\` 为基准全部相符 |
| 核对的判据先于封存固定 | 两份冻结清单（15 项与 7 项），设备上重算 | 22 项现在全部相符；两份清单的文件时刻早于封存开始 |
| 取回是模板的原样实例，只读 | 我用模板代入种子与目录后与 `REQUEST.sh` 按字节比较；逐行找写入类命令 | 相同；写入类命令 0 行 |
| 核对结果 | 核对输出 [C06] [C07]；逐项值比较 [C08] | 67 项、不符 0；自检 24 个变异全部被抓住；逐项值与核对输出逐行相同 |
| 我自己重跑冻结的核对脚本 | 设备上运行 `check_seal_03.py 20261008 <取回目录>`，输出不写入任务目录 | rc 0；PASS 67 行；与保存的正式部分逐行相同（68 行对 68 行） |
| 封存回执的字段 | 我从 [C05] 解出两份回执后逐项读 | 种子相符；passed 为真；stub 与 truth_read 为假；十个分区、每个分区失败 0；分片 51492 加元数据 40 等于 51532 |
| 传回的回执就是 241 上的文件 | 解出的字节重算摘要，对 `REC` 行 | 封存回执与验收回执都相符 |
| 封存绑定的八份门回执 | 封存回执的 `gate_receipts_sha256` 对 `REC` 行 | 八份逐份相符，其中 R、V 是种子 08 的两份 [C17] [C18] |
| 清单、代码钉、身份映射 | 封存回执对 `REC` 行，清单摘要再对验收回执 | 都相符；代码钉是本机审过的那份 [C16] |
| 验收回执 | 逐项读 | passed 为真，失败 0，files_listed 51532；两个 N2 分区三类行数相加等于总行数 |
| 元数据 40 项对十个分区的核对 | 我另写脚本，从 [C05] 的 `MAN_CTL` 行与十份分区核对输出各取 40 项比较 | 40 项逐项相同。自检的 24 个变异没有覆盖这一比较，所以这一行是它的独立证据 |
| 守卫 | 我解开 [C05] 里的守卫记录自己数 | 封存开始到验收结束之间 102 次，全部干净，最大间隔 31 秒 |
| 阶段、链、空间 | [C05] 的相应行 | 两个阶段 rc 0；`CHAIN_W2B 1 1 0`；`CHAIN_ENDED` rc 0、stops 为空；H5 计数 50 行全为 0；/home 可用约 4.46 TB |
| 十个分区的核对输出 | 十份文件各自的汇总行与结束行 | 每份 59 项、不符 0、rc 0 |
| N2_0、N2_1 两个分区的状态记录与补充（此前我没有把过关） | 四份文件全文；两份清单设备上核对 | 清单 19 项与 20 项全部相符；记录与核对输出一致；20:23 的看门事件处理与 12:02 的先例相同，接受 |
| 最终报告里“路径（摘要）”形式的引用 | 脚本取出 133 对，逐个在设备上重算 | 133 对全部相符，没有找不到的文件 |
| 最终报告全文 | 486 行全读 | 第 1 节的结论与上面各行一致；第 10 节的更正、第 11 节的偏离与违规、第 13 节的未核各项记下，没有新的需要裁定的事 |

## 3 两处请我看的事

**种子 08 的 R、V 不在代码钉的 `gate_receipts` 里。** 决定：不另做，不重新钉。

- 原因在代码：钉住命令要求并写入的门回执名单是写死的，其中的 R、V 是 06 与 07 的 [C09]；计划当时已写明这一点 [C15]。
- 读取器不从钉里取 R、V。它用钉的 `gate_receipts` 核 ROSTER 与 P、T、U [C11]；本颗种子的 R、V 由封存回执的 `gate_receipts_sha256` 绑定 [C10]。我读的是 dev33 的 `receipts.py` [C12]，它与 `code\` 下那份摘要相同。
- 封存回执里 08 的 R、V 摘要等于 241 上的文件、绑定记录与本机副本（第 2 节）。CL539 里我要的那一项“封存绑定的是种子 08 的 R 与 V 回执”成立。
- 没选的做法：把 08 的 R、V 补进钉里重新钉。它会换掉代码钉的摘要，而封存回执已经绑定了现在这份钉，封存就得重做；读取器又不读这一栏。代价大，没有收益。
- 会改变这个决定的事：dev33 冻结前 `receipts.py` 若改成从钉里核 R、V，这一项重看。

**CL286 的进程与 GPU 1 的占用者。** 决定：留作未核，不去查。

- 涉及 CL286 的规则是准入程序对同一张卡的规则 [C13]，管的是用 GPU 的阶段；十个分区各有一行准入核对为 PASS。封存与验收两个阶段都在 CPU 上跑 [C14] [C20]，不经准入。
- 封存的内容不靠“当时没有别的进程”来保证：验收独立重算后得到同一份清单摘要，三份封存文件在读取前后摘要相同（第 2 节）。
- 这件事从本机的文件核不了，也不进入上面任何一项判断，所以不为它再读一次服务器。

## 4 读了什么

- 全文读过：封存状态记录 [C03]；`check_seal.py`、`check_seal_02.py`、`check_seal_03.py`、`seal_branch_values.py`、`fetch_seal_02.py`、`compare_check_lines.py`、`run_check2.sh`、`make_seal_status_08.py`；取回模板（此前读过，这次按字节比了实例）；取回输出与逐项值比较输出；核对输出的正式部分 68 行与 24 条自检结果行；N2_0、N2_1 的状态记录与补充；最终报告 486 行；`make_report_w2_04.py`；读取器 `receipts.py` 的 `bind_noise_gates` 整个函数（第 394 至 506 行）；`cl308_gpu.py` 的钉住命令（第 417 至 429 行）。
- 用脚本读过、没有逐行看：取回的原始读数 [C05]（按字段解析）；逐项值输出 358 行（它与核对输出的一致由 [C08] 与我的重跑给出）；交叉核对工作流的原始结果（数了发现条数，不符 1、疑点 2、备注 13，与状态记录的表相同；48 条“无法核”逐条看过，其中凡是本机能核的，第 2 节都核了）。
- 没读，属于报告的生成工具与被取代的草稿，按 tier 0-1 的读取规则不在前提行里：`make_report_w2.py`、`make_report_w2_02.py`、`make_report_w2_03.py`；两份报告草稿；报告用的定位与交叉核对工作流的原始文件；报告期间的六份命令扫描输出（看了最后一窗的汇总行，标出 0 行发往服务器的内容）。报告本身的内容我是对着来源核的（第 2 节末两行），不是靠生成脚本。
- 按固定规则抽开的一份上下文文件（清单里摘要最小的未读项）：`REPORT_W2_02_MAKE_OUTPUT.txt`。它是第一版草稿的生成输出，rc 0，内容与报告第 9 节第 9 例的说明一致。

## 5 没核的

- 分片的字节与内容（约 35 GB，在 241 上）：由封存与验收各自重算，本机不核。
- 身份映射的行、CL250 账本文件、检查点：核对脚本只比了摘要或抄下的常量。
- 封存当时 241 上的代码字节：只有取回那一刻的读数。
- 两次读数之间是否出现过 STOP 或 YIELD 文件。
- 读取器对这份封存的整套绑定核对要等 CL436 用两波的真实配置跑过才有结果；我在这里核的是它读哪些字段，以及这些字段现在的值。
- 服务器上的一切状态都是执行方的读数，我没有连服务器。

```claims
C01 | sha  | T5\cl308_womd_noise_controls_presealing\REPORT_CL308_WAVE2.md | ff5e03c03c1843c5eee03e46501cb6f0466597238713fb66d8ce896d241859e6
C02 | sha  | T5\cl308_womd_noise_controls_presealing\SHA256SUMS_CL308_WAVE2.txt | bdc90126ab05548d00f91569e93efd706da17dc535247189d0d07d3809f9a61d
C03 | sha  | T5\cl308_womd_noise_controls_presealing\wave2\records\STATUS_W2_SEAL_20261008.md | e6d68dc6d759904ab79b2a08afaafd57aef4ef9a826bae1ed4e44d93d45acb67
C04 | sha  | T5\cl308_womd_noise_controls_presealing\wave2\records\SHA256SUMS_CL308_W2_SEAL_20261008.txt | fc55a6c32772ba3b41258313089df8e588ee770bc20707302b5b7b0f8a019e71
C05 | sha  | T5\cl308_womd_noise_controls_presealing\wave2\records\review_seal_20261008_20261123_230034\RAW.txt | 9e844a159ee89408c5273d3f25cdd8ac165139fe3efd7952642f284d08f79ce4
C06 | output | T5\cl308_womd_noise_controls_presealing\wave2\records\SEAL_20261008_CHECK_03_OUTPUT.txt | regex ^checks 67, different 0 | exactly 1
C07 | output | T5\cl308_womd_noise_controls_presealing\wave2\records\SEAL_20261008_CHECK_03_OUTPUT.txt | regex ^self-test mutations 24, missed 0 | exactly 1
C08 | output | T5\cl308_womd_noise_controls_presealing\wave2\records\SEAL_20261008_VALUES_COMPARE_OUTPUT.txt | regex ^SAME | exactly 1
C09 | line | T5\cl308_womd_noise_controls_presealing\wave1\code\cl308_gpu.py | 418 | contains "'R_20261006', 'R_20261007', 'V_20261006', 'V_20261007'"
C10 | line | T5\cl436_womd_reader_implementation\s12\stage\dev33\womdr\receipts.py | 494 | contains "seed seal gate digests differ from the bound receipts"
C11 | line | T5\cl436_womd_reader_implementation\s12\stage\dev33\womdr\receipts.py | 447 | contains "wave 1 pin does not list the bound"
C12 | sha  | T5\cl436_womd_reader_implementation\s12\stage\dev33\womdr\receipts.py | 458b06fa1ab63321b2df452a2af9a51f667c79f14226aa6df0fae993b9fa36d0
C13 | line | T5\cl308_womd_noise_controls_presealing\wave1\code\admission.py | 92 | contains "CL286B on this card"
C14 | line | T5\cl308_womd_noise_controls_presealing\wave2\records\review_seal_20261008_20261123_230034\RAW.txt | 8 | contains "seal_20261008 start mode=cpu"
C15 | line | T5\cl308_womd_noise_controls_presealing\wave2_plan\WAVE2_RUN_PLAN.md | 95 | contains "写死"
C16 | sha  | T5\cl308_womd_noise_controls_presealing\wave2\records\review_w2a_close\CODE_PIN.json | 137e83277299a7f16192dc265b8d0ce06c7ff7856a11e6b716dc6d93c1448aab
C17 | sha  | T5\cl308_womd_noise_controls_presealing\wave2\records\review_r_20261008\GATE_R_20261008.json | cef43b2885fafcfc15f5f7a28316934663c1617a6b8cbc16d25cd0fd073a85dc
C18 | sha  | T5\cl308_womd_noise_controls_presealing\wave2\records\review_w2a_close\GATE_V_20261008.json | 5a34bbfd52b3366824dfc6127d79e306dea1482dd139fa92ed88f688ea7321c7
C19 | sha  | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C20 | line | T5\cl308_womd_noise_controls_presealing\wave2\records\review_seal_20261008_20261123_230034\RAW.txt | 14 | contains "accept_20261008 start mode=cpu"
```
