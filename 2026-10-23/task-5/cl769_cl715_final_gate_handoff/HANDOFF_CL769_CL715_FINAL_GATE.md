# CL769 交接：CL715（AutoBot 开发集装批检查）最终交付的把关，交给新审查会话

级别 1 - 写错的代价是两颗没过两级线的种子被当成过了线来读，或者一颗本可进入判读的种子被丢掉，论文里“读数不受装批影响”一句写错；恢复途径是两份账本、已存评分与本机副本都在，可重算，负责人裁定之前没有任何东西冻结。
Action: none
写于 2026-11-29 10:14，旧主审查会话，skills 发布 `T5\cl635_skills_release_active`。收件：负责人新开的审查会话。本文件不批准任何运行。

## 1 你接的是什么

1. 把关 CL715 的最终报告 [C01]（及其 SHA 清单 [C02]），写把关记录。
2. 就报告留给负责人的三件事写出你的决定与方法，交负责人裁定：种子 20261006 与 20261008 是否进入科学判读；20261008 是否照 20261006 的写法标注；20261008 最大差所在窗口建于共卡期间这一条怎么处理。
3. 他裁定之后写裁定记录，发给交付了 [C01] 的执行会话。

每一轮先调用 research-core。开工先读台账（Google Doc `10Gp9ISPRjDkLHQgAeH4K-lFnHNSqGpf4rc4UEgaKFKU`）里 11-28 15:19 以来与 CL715、CL716、CL742 相关的条目。取文件夹编号前先列一遍现有的 `cl7xx_*`：今天 cl767、cl768 都被两个会话各用了一次。

## 2 要通读的原件

- 派发 [C03]、补充 01 [C04]、读法 [C05]（第 3 节第 1 条与第 4 节结果表是这次的关键）、负责人 15:26 的裁定原话 [C06]、CL716 把关记录 [C07]。
- CL742 裁定 [C08]（第 3 节第 2 项只点名了 20261006）。
- 两份停下记录 [C09][C10]。
- 阶段报告 [C11] 与最终报告 [C01] 全文，报告里点名的本机 records 与 code 文件。
- Wayformer 次要复现计划里签字的两级线条款，以及 MTR 设计页 r9 [C12] 里引用它的地方（第 4 节的建议要用）。

## 3 旧主会话 10:10 的初步意见（参考，你须独立判断，可以推翻）

- 原件的摘要与清单都相符。读法只写了“先查原因、不进入科学判读”，原因查明之后怎么办事先没有写，所以需要负责人裁。
- K0b 的表显示，正式账本本身就有前两名概率精确相等的动作（三颗种子各 0、1、2 个），20261008 翻转的那个动作在正式账本里就是精确并列。翻转来自 argmax 遇到并列时的不稳，不是装批改变了预测；两个动作各自的轨迹只动了约 0.01 mm。
- 倾向：两颗都进入科学判读，标为偏离登记并披露（看到结果之后才定登记线的去向，必须照实写）；20261008 照 20261006 的三句标注；共卡一条用测量代替推断：在没有别人进程的卡上单独重建 0.862 mm 那一窗，与已存分片逐位比对；在 Wayformer 与 MTR 的账本建好之前，先登记一条并列条款（正式账本前两名差距不超过两倍概率最大差的动作翻转时单列并计入界，不自动判不通过），由管那两条线设计页的会话写。
- 旧主会话没有读：报告第 7 节 K2、第 8 至 15 节的正文；阶段报告；241 上的原始输出；执行方脚本。K1–K5 的结果文件在 241，本机只有报告里的表，旧主会话只抽查了 K3 放宽后各条带的加减法。

## 4 你要特别核的

- K3 的“读法不变”是否对九个登记读数、三颗种子都成立，用报告点名的已存文件能重算的部分重算。
- 读法第 3 节第 4 条与 CL742 第 3 节第 1 项：跨种子读数的已存值只能取自裁定点名的九个本机文件。
- 报告第 11 节的两处更正与 s21 越界事件的定性是否与 CL742 第 2 节一致。
- 241 上本任务留下 8.30 GB 文件、无进程：这是执行方读数。

```claims
C01 | sha | T5\cl715_autobot_single_sample_ledger\REPORT_CL715_FINAL_20261129.md | 42ce58e5d1bb6f46fe9582f1bd6aa41b0767ecb71cda67a2e7cfbc5193c293f9
C02 | sha | T5\cl715_autobot_single_sample_ledger\records\SHA256SUMS_CL715_FINAL.txt | cfd88d5e868bd6e700f07f04b087b7a05a50f92c95d70eea30c524055ac90f7d
C03 | sha | T5\cl715_autobot_single_sample_ledger\DISPATCH_CL715_AUTOBOT_BATCH_SHAPE_CHECKS_241.md | 9975bdc96748115ecab24d6d1ce9d5ecc8e56e38d8c22e9520ecc1b60d9aa39c
C04 | sha | T5\cl716_batch_position_answers_gate\SUPPLEMENT_01_CL715_PACKING_CERTIFICATE.md | 4ff094edeceb54d0339bbb08b81bdfba0d261db238a13eab59532017f2ecd8ae
C05 | sha | T5\cl716_batch_position_answers_gate\READING_RULE_CL716_PACKING_CERTIFICATE.md | a0d1b29aea0ddd00822f5c08453a7be8c27d34dcb5dd035f4199fa5490375b83
C06 | sha | T5\cl716_batch_position_answers_gate\RULINGS_2026-11-28_1526_packing_certificate.md | c8c433fc22a2a1cc16d30fc51866e55675abbc38a1824c1800ce7f0d5441478f
C07 | sha | T5\cl716_batch_position_answers_gate\GATE_CL716_BATCH_POSITION_ANSWERS.md | 4b06e6827de310b385e57ebfa1d5dd5b53f23259e2ee4e518ee4f8c830ee6baa
C08 | sha | T5\cl742_cl715_s21_stop_ruling\RULING_CL742_CL715_S21_SCOPE_AND_THREE_ITEMS.md | 9c3920a6973e5f0488ac5aed06b2ac7cdce8018498c6e0be2af5ab9c6a087141
C09 | sha | T5\cl715_autobot_single_sample_ledger\records\STOP_CL715_S21_SCOPE_20261128.md | 63e5ae42781f3c1035f1b4ecf8cb081bcf513aebd1a23e83f18fabfa456deaae
C10 | sha | T5\cl715_autobot_single_sample_ledger\records\STOP_CL715_GPU0_SHARED_20261128.md | a903b32303da61033bcb566517776af205cff93a41f13d44e421af39a63525ff
C11 | sha | T5\cl715_autobot_single_sample_ledger\REPORT_CL715_STAGE_20261128.md | 55905d7dac98d35d0912579bfe66479ce1ff78af45e20043ec01f10d7d20a1d8
C12 | sha | T5\cl695_design_r9\DESIGN_MTR_THIRD_MODEL_DRAFT_20261128_r9.md | 7ecc25579ef1714a4875600e0e6588500196a2f8cb59a83a0978b0eef0269fd1
C13 | line | T5\cl716_batch_position_answers_gate\READING_RULE_CL716_PACKING_CERTIFICATE.md | 24 | contains "按登记不进入科学判读，先查原因"
```
