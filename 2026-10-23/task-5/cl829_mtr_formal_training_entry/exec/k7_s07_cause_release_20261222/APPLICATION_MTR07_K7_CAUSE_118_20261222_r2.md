# 放行申请：MTR nuPlan 07 的 K7 查因，在 118 GPU1 上跑一次 [C01][N01]
Tier 2 - 判错会把批摆放的问题当成舍入误差放过去；补救是原失败和原账本都留着，可以重查。[C01][C02][N01]
Action: none
Kind: supplement

写于 2026-12-22 20:19，MTR nuPlan 执行会话。收件：负责人、主线、科研（11）。本件只是申请，不授权任何动作；118 上还没有部署任何东西。[N01]

## 一、要定的两件事

1. **请负责人定：准不准这一次在 118 GPU1 上跑。** 这张卡上有别人的任务，今天 17:17 空余 19,038 MiB。[C03] 本包只在空余不少于 14,336 MiB 时才发，不碰别人的进程。[C05] 上一张受托单 A01 在这张卡上也是按实余发、不等空卡。[C04]
2. **请主线给一个一次性编号，按摘要放行第三节的发令脚本。** 请同时写明：某一步中断后，可以用同一脚本再发，最多两次，只补没完成的步骤。[C05][N01]

## 二、为什么要跑

07 的 K7 比的是同一输入单独算和排在自然批首位算。2,915 个窗里有 11 个超过 0.1 毫米，其中 1 个超过 1 毫米，最大 5.836 毫米。[C02][C18][N02] 首选和保留的六路都没变。[C02]

登记正文写明：坐标这一项不过，要先查明原因才能进入科学判读；失败的比较留着，证书账本不升级，改批摆放由负责人定。[C01][C19] 所以原因没查明之前，07 的其余核对和正式账本都停着。[C02][C19]

## 三、放行对象

| 用途 | 文件（在本件同目录下） | 摘要 |
|---|---|---|
| 唯一要发的脚本 | `remote\launch_k7cause07_r4.sh` | 509916acde0622e3711fca359534670f056a2d3fca5b6a1482efb20fbd50cb4c [C05] |
| 只读查看 | `remote\read_k7cause07.sh` | 801dd62cc4569c75dced38d65ef2d833b124cdfee3df542555c7f61a35b9584c [C06] |

都经 `run118.py` 发送，客户端时限 300 秒。[C07] 发令脚本里带着三个新文件：已核过的 `cause07.py` 原字节 [C08]，把它接到真模型上的 `run_cause07.py` [C09]，按顺序跑三步的 `run.sh` [C10]。06 用过的三个工具从 118 上原样复制。[C05]

## 四、跑什么

受检窗是 11 个超线窗加 60 个固定窗，去掉重复后 60 到 71 个。每个窗都算两种摆放：单独一条，和自然批首位。[C08]

1. **主进程。** 先用原模型单精度复现存档，再把同一模型换成双精度算一遍。[C09]
2. **对照。** 双精度那一遍还换了两个注意力函数的写法。对照用新写法、单精度再算一遍，用来分开“精度”和“写法”。这一步必须有，汇总程序缺它不出结论。[C08][C09]
3. **汇总。** 只用 CPU，按 06 用过的五条判据出结论，判据没有改。[C09][C11]

06 同样的两遍、74 个窗，在这台机器上共用 225 秒。[C12] 这次有人同卡，还多一遍对照，估计十几分钟；各步时限合计 4 个半小时，已含两次最多各等 1 小时显存。[C10][N01] 这次每个进程用一个 CPU 线程，和 07 存档相同；06 查因当时用的是四个。[C09][C13][C20]

## 五、保护

- 主机、用户、卡号、驱动、14 个现场文件、存档表头、显存、磁盘，任一不符就打印 `NOT_ISSUED`，不建目录、不起进程。[C05]
- 显存按 14,336 MiB 签。06 查因时在这张卡上读到过 12,428 MiB 的占用。[C14] 程序再给自己设 13,312 MiB 的上限，装模型前再读一次显存，不够就等，最多 1 小时。[C09]
- 读：07 已存的 K7 账本、受检窗的开发集输入、07 第 40 轮权重。写：只有新目录 `prod_r1/diag_64k7_s07_a01`。不读标签，不动旧文件，不删任何东西。[C05][C09]
- 窗名、逐窗结果和轨迹留在 118，传回的只有汇总数。[C09]
- 发送超时或断线时，不当作没起跑：隔几分钟再用只读脚本看，不急着重发。[C05][C06][N01]
- 目录残缺，或程序改过一个字节，这个目录就不能再用，要换新目录、重新申请。[C05]

## 六、结果怎么读

| 结果 | 可以写的话 | 之后 |
|---|---|---|
| 五条全过 | “原因查明：单精度舍入，被折线选择放大”，并照抄紧跟其后的对照那一行 | 交主线判 K7；要不要改批摆放由负责人定 |
| 任一条不过 | “原因未查明” | 07 继续停，中间结果全留，另提方案 |
| 某一步没跑完 | 没有结论，不算不过 | 同一脚本再发；已跑完的步骤仍然有效 |

对照那一行事先写死了三种说法，都不改五条的结论。[C09]

- **支持是精度：** 11 个超线窗换写法后单精度仍全部超线，折线选择没变。[C09] 这也不证明是唯一原因。[C09]
- **不能排除是写法：** 只有一部分窗仍超线，或折线选择变了。[C09] 新写法的加法次序不同，舍入也不同，所以**原因真是舍入时，也可能落在这一档**，不能当反证。[C09] 引用时要连同复现了几个窗一起写。[N01]
- **分不开：** 一个都不再超线。[C09]

某一步写出完成记录，就表示其中每个窗的输入、张量摘要和批长都与存档核对相符，有一处不符就会停。[C08][C09]
无论哪种结果，A01 都保持停止；07 的其余核对、留出和正式账本要另下指令。[C02][N01]

## 七、验收与审查

- 本机验收 14 行全过，其中 20 个发令用例；有意造错的例子都被拒，或判为不成立。[C15][C16]
- 三轮独立审查，共 13 名审查代理。前两轮的意见逐条核实后，都已改掉或写进本件。[C17][C21] 第三轮只剩三条小问题，都是措辞和测试，已在这一版改掉，然后重跑了整套验收；这最后几处没有再送审。[C16][C22][N01]
- 第三轮的审查代理有一条命令读得过宽：读了本会话全部后台任务的输出。它自述没有看到真值、封存或访问日志的内容，之后只开点名的文件。[C22]
- 写死的 cuDNN 等软件版本、两个存档摘要，都在今天 118 传回的记录里有原值。[C23][C24][C25]

## 八、本机验不到的

真卡上的显存和用时、原来的注意力算子、场景编码器、真权重，以及同卡任务会不会中途多占显存，只有真跑才知道。[C15][N01]

```claims
C01 | sha | T5\cl783_mtr_design_r10\DESIGN_MTR_THIRD_MODEL_20261130_r10_r7.md | e14decb1144a8547196afdfe2f729b92a7e9120b3f6436adfd2a820e1c2de24a
C02 | sha | T5\cl_mainline_operations_20261222\MTR07_K7_OBSERVED_20261222_r3.md | f1382317a88a9b1e8102e720e914e282d7bb2a3146b4266a9c550b88fdade5f5
C03 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\k7cause07_preflight_01.txt | 6 | contains "615.71.09, 19038 MiB"
C04 | line | T5\cl_mainline_operations_20261222\MTR07_DEV_CHECK_A01_r2.md | 19 | contains "不等空卡"
C05 | sha | T5\cl829_mtr_formal_training_entry\exec\k7_s07_cause_release_20261222\remote\launch_k7cause07_r4.sh | 509916acde0622e3711fca359534670f056a2d3fca5b6a1482efb20fbd50cb4c
C06 | sha | T5\cl829_mtr_formal_training_entry\exec\k7_s07_cause_release_20261222\remote\read_k7cause07.sh | 801dd62cc4569c75dced38d65ef2d833b124cdfee3df542555c7f61a35b9584c
C07 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\tools\run118.py | 93539e52c6ca30c27ad929c420a6a795622567e7ae5ccc0c633a513a4d710bf6
C08 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\k7_cause_impl_pc01\cause07.py | 8927ef2b4eacdbeff8549f5e945507fe3a838fe56ed86b9d2831e27b76cb8bf9
C09 | sha | T5\cl829_mtr_formal_training_entry\exec\k7_s07_cause_release_20261222\tools\run_cause07.py | ff83b53fd1c6e3becab3b24f45ef863a06bcfcc1ffd66c37123388edb929c226
C10 | sha | T5\cl829_mtr_formal_training_entry\exec\k7_s07_cause_release_20261222\tools\run.sh | 765935b6d81d9fe4dc619fd94e6d6473fb0c16e8f1cfccd103c60430a0bc3753
C11 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\tools\judge_float64_r2.py | 85876d5573cf3e6c072c2eaa2804c71422ad450a34b1bbe7be461b380e02302f
C12 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\prod_diag64_k7_read_07_out.txt | 97 | contains ""precision": 64, "elapsed_s": 225"
C13 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\tools\diag_float64_originals.py | 38 | contains "torch.set_num_threads(4)"
C14 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\prod_diag64_k7_read_05_out.txt | 6 | contains "1, 12428 MiB"
C15 | sha | T5\cl829_mtr_formal_training_entry\exec\k7_s07_cause_release_20261222\tests\ACCEPTANCE_K7CAUSE07_PC.md | b7b4d1604ffbd7e2ca277aef11250293a65e88532e61ac7cfe5f8ad430bf174f
C16 | output | T5\cl829_mtr_formal_training_entry\exec\k7_s07_cause_release_20261222\records\ACCEPTANCE_RESULT_r4.txt | regex ^ACCEPTANCE PASS 14 of 14$ | exactly 1
C17 | sha | T5\cl829_mtr_formal_training_entry\exec\k7_s07_cause_release_20261222\records\review1\review1_result.json | ad6d50d6b082004948f762304435406cd4f53d973e618ef19f2a6992bbd5e8c9
C18 | value | T5\cl_mainline_operations_20261222\records\audit_k7_diag01.txt | 3 | max_mm (\d+\.\d+) | 5.836 | point | single
C19 | line | T5\cl783_mtr_design_r10\DESIGN_MTR_THIRD_MODEL_20261130_r10_r7.md | 298 | contains "any change of the formal packing is the owner's ruling"
C20 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\resource07\ledger_4090_s07_pc.py | 235 | contains "torch.set_num_threads(1)"
C21 | sha | T5\cl829_mtr_formal_training_entry\exec\k7_s07_cause_release_20261222\records\review2\review2_result.json | 7dfc8d9cf67374b5f7ecfbc107f139985b16ed0c4f5c2ef487d7e1b961308f19
C22 | sha | T5\cl829_mtr_formal_training_entry\exec\k7_s07_cause_release_20261222\records\review3\review3_result.json | db7efa9370ea1de65a2f929ae69cf9d4aa802decd705ff7fe7d6b063312e0ecc
C23 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\mt07_MT07NU118_20261222_A01_S000.txt | 5 | contains ""3.10.12","2.11.0+cu128","12.8",91900"
C24 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\mt07_MT07NU118_20261222_A01_DIAG_K7_01.txt | 5 | contains "a11dae0534312760ef0865e6c1039c93419697653b3307621d289b119591463d"
C25 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\mt07_MT07NU118_20261222_A01_S004.txt | 5 | contains "684f7a48b6f7d9c6c82f12ce1a9e7dc5b82c07c2fd3253f8d5f77dc57f9fe10e"
N01 | nocode | 执行会话自己的陈述：申请范围、估时、请求和限度，不授权任何动作
N02 | nonvalue | 0.1 | 原比较程序的查因线，单位毫米，见 C02 的表头
```
