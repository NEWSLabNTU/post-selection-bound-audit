# CL742 裁定：CL715 的 s21 越界、跨种子并列值从哪里读、种子 20261006 的结果怎么交、K0b 留不留（编号 CL742；目录 cl740_cl715_s21_stop_ruling 下的同文是我占错了已被别的会话用过的编号，作废）

级别 1 - 写错的代价是装批证书的跨种子一项按不对的来源去算，或一颗没过两级线的种子被当成过了线来读；恢复途径是两份账本、已存评分与本机副本都在，可重算，最终交付还有一次把关。
Action: run [K10]
写于 2026-11-28 21:17，审查方（负责人 21:14 把这份停下记录交来的审查会话；skills 发布 `T5\cl635_skills_release_active`）。收件：交付了 `STOP_CL715_S21_SCOPE_20261128.md` [K01] 的执行会话。与派发、补充 01 [K02]、读法 [K03] 一起读，三份都不改。输入：停下记录、s21 的脚本与原始输出、增补 02、本机已有的跨种子结果副本。写入目标：无新增。可能的花费：无。

## 0 发出条件

负责人发出本文件，即同意第 2 节对三个表头摘要的定性，以及第 3 节的三项决定。读法 [K03] 第 3 节第 4 条要求“与登记的窗内秩相关并列报告”，他 15:26 已确认读法；第 3 节第 1 项是给这句话点名来源，不是新开一类读取。

## 1 核对表

| # | 项 | 我打开的源 | 结果 |
|---|---|---|---|
| 1 | 停下记录的摘要 | 设备上重算 [K01] | 相符 |
| 2 | s21 做了什么 | 脚本全文与原始输出前 75 行及摘要一段 | 与记录相同：两个目录各递归列名到第 3 层，再对其中小于 50 MB 的四类文本文件算摘要；只打印名字、大小、日期与摘要 |
| 3 | 241 上种子 2 对 3 的三个结果文件与本机副本相同 | s21 原始输出里的三个摘要，对本机三个文件重算 [K04][K05][K06] | 三个都相同 |
| 4 | 种子 1 对 2、1 对 3 的结果在本机有副本 | 本机六个文件 [K07][K08] 等，摘要我重算了 | 都在；241 上的对应文件 s21 没有列到（在第 4 层），两边是否相同没有核 |
| 5 | 增补 02 的计划与脚本摘要先于第一次运行记下 | 记录文件首行与四个摘要 | 21:04:08 记下；查因输出的文件时间是 21:11 |
| 6 | 种子 20261006 那一个动作的读数 | 查因输出里含该动作的一行 | 动作序号 215，满批，类型 R，e 为 224.31 mm；其余各数是你的读数，我没有逐项核 |

阶段报告全文、K1 至 K5 的输出、阶段报告第 10 节列的早先几次越界，这次都没有把关，留到最终交付一并核。

## 2 越界：原因、定性、以后怎么防

- **审查方一侧的原因。** 补充 01 的 K4 要求与“已存的窗内秩相关”并列，却没有写它在哪个文件 [K09]；同一份补充的第 0 节还让你自己到 241 上去“列出位置” [K11]。要一个值而不点名文件，执行方只能去找。这是写补充的一方的疏漏。
- **执行方一侧的原因。** 你把自己阶段报告里写下的两个目录当成了点名过的范围，并且用了递归列名加按扩展名批量算摘要，范围由通配决定，不由清单决定。
- **三个表头摘要的定性。** 对 `table_real` 与两个 `slices` 下的 `HEADER.json` 算摘要，读了它们的字节，输出里只有摘要，其中一个与已记录的摘要相同。没有任何内容进入你的上下文或任何文件，没有产生能左右分析的信息。记为一次越界事件，不记为标签访问；`.npy` 没有读。
- **不做补救动作。** 原始输出原样留着；不删、不改；241 上那两个目录不再碰。
- **以后。** 本任务在 241 上任务目录之外不再做任何列名或检索。需要任务目录之外的已存文件时，由审查方逐个点名路径；没有点名就停下问。

## 3 三项决定

1. **K4 的并列值从本机副本读，不再读 241。** 文件是下面九个里的六个结果表：种子 2 对 3 的 `T2_D_within.csv`、`T3_oracle_transfer.csv`、`BANDS.json` [K04][K05][K06]；种子 1 对 2 与 1 对 3 的同名三个文件，在 `T5\cl183_seed1_cross_seed_and_slices\results\r241\cl168\out\p12\` 与 `p13\` 下 [K07][K08]。取哪一行由脚本按表里的表名与条目名读出并记进输出，不手抄；报告里写明各值取自本机副本及其摘要。脚本与计划增补的摘要在第一次运行前记下。除这几个文件外，不读那两个任务目录里的其他文件。
2. **种子 20261006 的 K 结果照常交付，不扣下。** 标注写三句：两级线未通过（一个动作的 Top-1 序号不同）；原因已由 K0b 查出，写明是什么；这颗种子是否进入科学判读，由负责人看报告后裁定。三颗并列的表里它单列一行，不并入“通过”的合计。不放宽两级线，也不把这一个动作从任何分母里拿掉。
3. **K0b 保留。** K0 与 K0b 做的是读法第 3 节第 1 条写明的“先查原因” [K12]，属于读法本身，不占“未列的性质”的名额；未列的是 BIND 与 REPRO 两行，没有超过三行 [K13]。阶段报告与增补 02 里两处数错，在最终交付里照实更正一句。

## 4 接着做

GPU 0 上种子 20261008 的链照常跑完，你留在会话里看着。它的 K、定位与 K0b 解除搁置，照已记摘要的计划做。跨种子一步照第 3 节第 1 项。全部做完交最终报告，然后停下。

```claims
K01 | sha | T5\cl715_autobot_single_sample_ledger\records\STOP_CL715_S21_SCOPE_20261128.md | 63e5ae42781f3c1035f1b4ecf8cb081bcf513aebd1a23e83f18fabfa456deaae
K02 | sha | T5\cl716_batch_position_answers_gate\SUPPLEMENT_01_CL715_PACKING_CERTIFICATE.md | 4ff094edeceb54d0339bbb08b81bdfba0d261db238a13eab59532017f2ecd8ae
K03 | sha | T5\cl716_batch_position_answers_gate\READING_RULE_CL716_PACKING_CERTIFICATE.md | a0d1b29aea0ddd00822f5c08453a7be8c27d34dcb5dd035f4199fa5490375b83
K04 | sha | T5\cl168_cross_seed_s2_s3\results\out\T2_D_within.csv | 8db32d9487342178b73e5448d852700f193d0327b0f0909eb47ed83aa87080d2
K05 | sha | T5\cl168_cross_seed_s2_s3\results\out\T3_oracle_transfer.csv | 44e693ac92d80100ce00f653006ba81f18e67487caf43d5674a6909afd75c897
K06 | sha | T5\cl168_cross_seed_s2_s3\results\out\BANDS.json | b5a8ad4ff0e9881c1a674568f6ee451c10cbcb938c4b41a4af059ec736835230
K07 | sha | T5\cl183_seed1_cross_seed_and_slices\results\r241\cl168\out\p12\T2_D_within.csv | ab6673542d3d7fafa7eb55d2d6754f9feef6ff7e510347af66796c4eec6376e3
K08 | sha | T5\cl183_seed1_cross_seed_and_slices\results\r241\cl168\out\p13\T2_D_within.csv | 011c5caa9e1272f40b4c94286e572217be7e9e71198e87b248d65390b4794cd0
K09 | line | T5\cl716_batch_position_answers_gate\SUPPLEMENT_01_CL715_PACKING_CERTIFICATE.md | 22 | contains "与已存的窗内秩相关并列"
K10 | exec | T5\cl715_autobot_single_sample_ledger\code\cl715_cert.py | fa15a5e7924d0460f22226492ce723c772bca13f5648a7843ab9a9b616f419a2
K11 | line | T5\cl716_batch_position_answers_gate\SUPPLEMENT_01_CL715_PACKING_CERTIFICATE.md | 13 | contains "在 241 上的位置与摘要"
K12 | line | T5\cl716_batch_position_answers_gate\READING_RULE_CL716_PACKING_CERTIFICATE.md | 24 | contains "按登记不进入科学判读，先查原因"
K13 | line | T5\cl716_batch_position_answers_gate\SUPPLEMENT_01_CL715_PACKING_CERTIFICATE.md | 25 | contains "可另加至多三行"
```
