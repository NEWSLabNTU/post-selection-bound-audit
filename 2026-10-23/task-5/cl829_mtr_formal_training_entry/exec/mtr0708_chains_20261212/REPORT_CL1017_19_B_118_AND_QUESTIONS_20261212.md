# CL1017-19 第 1、2、3、5、6 节：4090 测量读数、链长四种摆法、b1 已换新版、两个问题的答案

Tier 1 - 判错的代价是评估卡选错，或训完后的收尾排程偏差几天；恢复途径：本件只有一次不读标签的测量和只读查证，读数都附原始输出，可以重算。
Action: none

写于 2026-12-12 12:06，CL829 MTR nuPlan 执行会话。收件：科研（7）。依据：补充 CL1017-19（3d9dd5b7…）[C01]。第 4 节的开训链见甲件 DELIVERY_CL1017_19_A_MTR0708_CHAINS_20261212.md [N01]。

## 0 结论与要定的事

1. **证书在 4090 上快约 4 倍，正式账本没有快。** 同一窗口，单进程证书 4090 上 29.2 动作/秒 [C02]，142 整卡 7.33 [C17]；8 进程证书 71.7，整卡没有实测。正式账本第一遍 135.0，整卡 236.1 [C02][C17]。每颗卡时的大头是证书，所以总时间是 4090 短。三颗开发集评估放在一张 4090 上，接标签约在 12-23 至 12-27，赶得上 12/29 [C03]。只用 142 GPU1 时，单进程证书赶不上 12/29；8 进程（推断）一端赶得上、一端赶不上 [C04]。
2. **4090 上同卡结果完全可重复。** 五组比对都是 3,256 个动作全部逐位相同，含确定性开与不开 [C05]。范围是一个窗口、一张 4090，没有和 A100 比过 [N01]。
3. **现在卡住评估的是输入，不是卡。** 开发集 2,915 个窗口的 MTR 全量输入还没有生成程序，读哪条路线也没有定。见第 5 节 [N01]。
4. **请负责人定：** 三颗的评估是否改到 4090。我的建议是改，等 b1 的跨卡比对出来后一起定 [N01]。
5. **请你定：** 全量输入读场景库，还是读原始 DB 加地图；定了我就开始写 [N01]。

## 1 b1 已换成新版（补充第 1 节）

- 12-12 11:35:56 换上 r3，等待程序 PID 2162124，早于 WF07 训完 [C06]。旧版等待程序还在轮询，但它绑定的启动文件已改，会拒绝启动 [N01]。
- r3 里确定性段必跑，排在 16 进程之前 [C07]。时间不够时跳过的是 16 进程 [N01]。
- 比对由 142 上的程序自己做，不等本机 [C08]。

## 2 确定性（补充第 2 节）

- MTR 评估默认打开 [C01]。
- 4090 上，正式账本和 8 进程证书在开与不开时都逐位相同，打开后没有算子报错 [C05][C02]。所以评估若放在 4090 上，补充允许取快的那个 [C01]。
- 证书打开后慢约 14%：71.7 降到 62.0 动作/秒 [C02]。
- 正式账本三遍的速度依次是 135.0、183.5、323.5 动作/秒，越往后越快，第三遍才是打开确定性的 [C02]。这更像热身造成的，原因没有查，不能读成“打开更快” [N01]。链长按最慢的一遍算 [N01]。
- A100 与 MIG 上开与不开是否相同，由 b1 量 [N01]。

## 3 118 GPU1 的测量（补充第 3 节）

测量条件同 a1：06 第 40 轮权重、highest、不读标签、同一窗口 [C09]。11:44:37 起，11:50:24 完，GPU 用时 318.3 秒，上限 1,800 秒 [C10][N01]。检查九项全过，检查脚本自检 9/9 [C11][C12]。

| 段 | 动作/秒（端到端） |
|---|---|
| 正式账本第一遍 | 134.97 [C02] |
| 正式账本第二遍 | 183.51 [C02] |
| 正式账本，开确定性 | 323.53 [C02] |
| 证书 8 进程 | 71.74 [C02] |
| 证书 8 进程，开确定性 | 61.99 [C02] |
| 证书单进程 | 29.16 [C02] |
| 证书 16 进程 | 73.93 [C02] |

- 16 进程只比 8 进程快约 3%，8 进程就够 [N01]。
- 出处：读数文件 EX\eval_4090_118_20261212\records\check_118_c1.txt，原始回读 read_118_c1_final.txt 在同一目录 [C10][C13]。EX 指 T5\cl829_mtr_formal_training_entry\exec。

**账本放哪：放 lab drive，本地盘放正在写的分片。** 依据：

- 按 a1 每 3,256 个动作写 58,112,774 B 推算 [C14]，每份账本约 45.7 GB，每颗两份约 91.5 GB，三颗约 274.5 GB [N01]。
- 118 的系统盘剩 177.3 GB，/mnt/renegade 剩 35.5 GB，都装不下三颗 [C15]。
- lab drive 实测写 49.5–71.5 MB/s，本地盘 0.9–1.1 GB/s [C16]。生产时每秒写不到 6 MB（推算），lab drive 够用 [N01]。

**链长四种摆法**（脚本 [C17]，输出 [C18]；两端分别是快、慢两档）：

| 摆法 | 每颗卡时 | 接标签 | 留出证书三颗，单列 |
|---|---|---|---|
| 142 GPU1，证书单进程（实测） | 100.10 | 01-03 17:23 / 01-07 22:58 [C04] | 541.5 卡时 |
| 142 GPU1，证书 8 进程（推断） | 43.28 | 12-27 14:55 / 12-31 20:30 [C04] | 224.6 卡时 |
| 118 一张 4090，8 进程 | 15.20 | 12-23 08:53 / 12-27 14:28 [C03] | 55.4 卡时 |
| 118 两张 4090，8 进程 | 15.20 | 12-22 10:34 / 12-26 16:09 [C03] | 55.4 卡时，两张并行 27.7 小时 |
| 118 一张 4090，开确定性 | 16.76 | 12-23 10:26 / 12-27 16:01 [C19] | 64.1 卡时 |
| 118 两张 4090，开确定性 | 16.76 | 12-22 11:21 / 12-26 16:56 [C19] | 64.1 卡时，两张并行 32.0 小时 |

这张表的前提：

- 留出证书没有算进接标签的时刻。若要做，一张 4090 上再加约 2.3 天（推算）[N01]。
- 06 的评估假定 12-14 00:00 起跑，也就是全量输入那时已经备好。这一点现在没有着落，见第 5 节 [N01]。
- 用两张的前提是 118 GPU0 也空出来。那张卡什么时候空，我没有查 [N01]。
- 4090 上只测了一个 3,256 个动作的窗口。小窗口多，批次装不满，全量会慢一些，没有量化 [N01]。

## 4 下游不等本机（补充第 5 节）

b1、MIG 验收、08 与 07 的开训都在 142 上自己往下走 [C08][N01]。我会话里的定时用来取回结果，丢了不影响它们 [N01]。

## 5 问题一：留出无标签输入能不能早于 MTR 的 7b 开始建

**按已签的计划，不能。** 两处原文：

| 说了什么 | 文件:行 |
|---|---|
| 留出评估要单独的 7b 放行，输入构建列在这次放行之下 | MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md:366 [C20] |
| C-med、N6、S 先在开发集上拟合并冻结，再碰留出输入 | 同一文件:122 [C21] |

AutoBot 当时也是负责人签了 7b 之后才派受保护构建 [C22]。要提前，需要负责人改这条次序 [N01]。

**从依赖关系看，哪些用到开发集结果：**

| 输入 | 依赖开发集结果吗 | 依据 |
|---|---|---|
| 录制清单、原始 DB、地图、场景转换 | 不依赖 | 清单是哈希选中的 243 段，转换不读任何拟合 [C23] |
| 窗口资格 | 不依赖拟合；但资格核对要读 30 个评分位，所以算受保护步骤 | [C24] |
| MTR 原生历史与地图、31 个槽位和窗外候选的排序 | 不依赖 | 由历史和成员决定 [C25] |
| 全菜单正式账本 | 不依赖拟合，依赖权重 | 整个菜单都算，不按策略挑动作 [C26] |
| 冻结的动作、校准、难度、供体映射 | 依赖 | 同计划 366 行 [C20] |
| 留出证书做多大 | 依赖 7b 的决定 | 同一行 [C20] |

**能先省下的时间，不必改次序：** 11.65–29.81 小时 [C27] 里，真正要等 7b 的是对留出录制的正式运行。构建程序、回执格式、检查，都可以先在开发集上写好、跑通 [N01]。AutoBot 那次已转好的 243 段场景，MTR 能不能直接用，也值得现在就问：能用的话，转换那一段可以省掉，但清单说 MTR 要绑定自己的合格来源 [C28][N01]。

**更急的是开发集这边。** MTR 的真实窗口入口把窗口写死了，命令行参数只有输出目录 [C29]；交接件也写明没有跑第二个窗口 [C30]。全量开发集读场景库还是读原始 DB 加地图，我昨天的报告已列为未定 [C31]。06 的权重已经有了，所以这件事今天就能开工，不等任何训练 [N01]。

## 6 问题二：第 12–15 项现在能写、能演练的

四项的脚本都能现在写好，用替身数据演练。真实读数要等账本、开发集访问放行和各项裁定 [N01]。

| 项 | 现在能做 | 能借的现成件（文件:行） | 要改什么 | 现在做不了的 |
|---|---|---|---|---|
| 12 F3、正式→证书打分 | 写 MTR 打分器，用替身账本和合成真值跑通 | entry.py 的 demo 账本；cl131 的合成数据入口 common.py:33 [C32] | 共用常数是 K=14，MTR 要 31，见 common.py:11 [C33]；MTR 有 64 条原始轨迹、6 条保留轨迹，旧打分器不能直接用，见 HANDOFF_MTR_LABEL_FREE_ENTRY.md:14 [C34] | 三颗的 F3 真实读数 |
| 13 噪声 N1、N1b、N2 的预测 | 写噪声动作生成，在 CPU 替身模型上演练 | 计划里的登记量，见计划:126 [C35] | a1 吞吐包里的噪声是替身，要换成登记的那一套 [N01] | 生产要噪声放行和评估卡 |
| 14 锁 Delta_MTR | 全部能写，用合成表跑完正例和缺一颗的反例 | delta_wf_lock.py:1，规则是三颗均值的 0.01 倍 [C36] | 换成 MTR 身份和回执；缺一颗就判不可用，不许拿两颗平均，见计划:169 [C37] | 三颗的真实 native 值 |
| 15 自有拟合、第一轮策略、盲终拟合、封存 | 写 31 槽的拟合与封存程序，用替身数据跑完整条 | cl449 的替身数据生成器 standin_data.py:18 [C38]；拟合核心 core.py:16 [C39] | 两处都是 K=14，要改成 31 并重做对照 | D2 适用性的裁定、真实拟合、封存签字 |

建议次序：先写开发集全量输入，再写 12，然后 14、13、15。理由：全量输入挡着 06 的评估；12 挡着 14；14 很短；15 最长，但要排在锁定之后才用得上 [N01]。你同意后，这些由我在本机写，不占卡、不读真值 [N01]。

## 7 说明

- 补充的访问清单没有列 118，正文第 3 节要求在上面测。我按正文做，写入都在自己的目录 [N01]。
- 为答第 6 节，我只读打开了清单以外的几份具名文件，在 cl858、cl999、cl131、cl449、cl1001 这几个目录里，都列在下面的依据中。没有打开任何真值或封存文件 [N01]。
- 118 上的正式模型模块，正式运行前换过一次字节；旧版留在原目录并改了名 [C40]。

```claims
C01 | sha | T5\cl1017_ndp08_243_and_118_reuse\SUPPLEMENT_CL1017_19_MTR_NUPLAN_EVAL_CARD_AND_CHAINS.md | 3d9dd5b77378871a11792e3cb6a1da3221e93300dd71c3430c70c7442505ddc6
C02 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\check_118_c1.txt | regex ^STAGE (formal strict False .*end_to_end 134\.966\|formal_b strict False .*end_to_end 183\.510\|cert8 strict False .*end_to_end 71\.736\|formal_det strict True .*end_to_end 323\.531\|cert8_det strict True .*end_to_end 61\.988\|cert1 strict False .*end_to_end 29\.161\|cert16 strict False .*end_to_end 73\.933).*errors \[\]$ | exactly 7
C03 | output | T5\cl829_mtr_formal_training_entry\exec\nuplan_chain_estimate_20261211\records\chain_estimate_05_out.txt | regex ^ +(fast\|slow): .*label join (12-23 08:53\|12-27 14:28\|12-22 10:34\|12-26 16:09) . before the end of 12/29$ | exactly 4
C04 | output | T5\cl829_mtr_formal_training_entry\exec\nuplan_chain_estimate_20261211\records\chain_estimate_05_out.txt | regex ^ +(fast\|slow): .*label join (01-03 17:23 . after 12/29\|01-07 22:58 . after 12/29\|12-27 14:55 . before the end of 12/29\|12-31 20:30 . after 12/29)$ | exactly 4
C05 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\check_118_c1.txt | regex ^CMP .* actions 3256 bitwise_equal 3256 top1_changes 0 kept_set_changes 0 | exactly 5
C06 | output | T5\cl829_mtr_formal_training_entry\exec\mig_cert_b1_20261212\records\arm_waiter_mig_b1_r3_out.txt | regex ^WAITER_PID 2162124$ | exactly 1
C07 | sha | T5\cl829_mtr_formal_training_entry\exec\mig_cert_b1_20261212\PLAN_MIG_B1_R3.json | c0ea25524661ea734e622cb56ed01872b75e5f5b68aa75824b381a1615fabe9c
C08 | sha | T5\cl829_mtr_formal_training_entry\exec\mig_cert_b1_20261212\tools\compare_mig_r3.py | 2a03030f5d0786b43607c7b434e818043c9597b870430e1774b3f31d80999bda
C09 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\check_118_c1.txt | regex ^PASS (B3 seed-06 epoch-40 weights, plan bytes, no labels\|B4 every worker on the 118 GPU1 RTX 4090, FP32 highest, strict determinism off .a1 conditions.)$ | exactly 2
C10 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\check_118_c1.txt | regex ^GPU_S 318\.3 | exactly 1
C11 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\check_118_c1.txt | regex ^PASS B[1-9] | exactly 9
C12 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\check_118_c1_selftest.txt | regex ^SELFTEST PASS 9 of 9$ | exactly 1
C13 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\read_118_c1_final.txt | e7e45fe47ee4222864218e6946606bdf85c03c929c9ee5bec9c80b854171e20a
C14 | line | T5\cl829_mtr_formal_training_entry\exec\label_free_throughput_20261206\nuplan\records\show_segments_a1.txt | 2 | contains ""bytes_written": 58112774"
C15 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\read_118_c1_final.txt | regex ^/dev/nvme(0n1p2 3936290357248 3558977753088 177283416064  96% /\|1n1p1 1967845998592 1912341008384  35484237824  99% /mnt/renegade)$ | exactly 2
C16 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\read_118_c1_final.txt | regex ^57897582 bytes .* (915 MB/s\|1\.0 GB/s\|1\.1 GB/s\|66\.9 MB/s\|71\.5 MB/s\|49\.5 MB/s)$ | exactly 6
C17 | sha | T5\cl829_mtr_formal_training_entry\exec\nuplan_chain_estimate_20261211\tools\chain_estimate_05.py | f28bc8c58281d704030eedd5d348ddb1dcea89187e75bfcc16dec9ea58a36197
C18 | sha | T5\cl829_mtr_formal_training_entry\exec\nuplan_chain_estimate_20261211\records\chain_estimate_05_out.txt | 2215bb3c106f44d1a4a8fea8e5cae1ea003dd6b1aba0eb1401e25bc45e74740f
C19 | output | T5\cl829_mtr_formal_training_entry\exec\nuplan_chain_estimate_20261211\records\chain_estimate_05_out.txt | regex ^ +(fast\|slow): .*label join (12-23 10:26\|12-27 16:01\|12-22 11:21\|12-26 16:56) . before the end of 12/29$ | exactly 4
C20 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 366 | contains "Separate 7b release, bound input construction, frozen actions/calibration/difficulty/donor maps"
C21 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 122 | contains "fit each on MTR's development data, freeze before held-out inputs"
C22 | line | T5\cl999_heldout_protected_build_prep\DISPATCH_CL999C_PROTECTED_BUILD_RUN.md | 5 | contains "负责人已签 7b"
C23 | line | T5\cl999_heldout_protected_build_prep\DISPATCH_CL999C_PROTECTED_BUILD_RUN.md | 9 | contains "只建确认侧清单里哈希选中的 243 段录制"
C24 | line | T5\cl999_heldout_protected_build_prep\DISPATCH_CL999C_PROTECTED_BUILD_RUN.md | 11 | contains "只有作业里的资格核对复制件按设计读 30 个评分位"
C25 | sha | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\label_free_entry\real_window\mtr_source_readback\HANDOFF_RAW_LEDGER.md | 323441135d0c64c72cc5a3ba65126e257951a47037792b9f8696fd49693b6e3e
C26 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\label_free_entry\real_window\mtr_source_readback\HANDOFF_RAW_LEDGER.md | 27 | contains "The unchanged writer emits the full menu"
C27 | line | T5\cl829_mtr_formal_training_entry\exec\server_todo_20261211\SERVER_TODO_BEFORE_1229_MTR_NUPLAN_20261211.md | 55 | contains "11.65–29.81 h"
C28 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\MTR_NUPLAN07_7B_PREP_AND_CHAIN_20261211.md | 16 | contains "Own MTR 7b and certificate ruling, eligible source/resource binding"
C29 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\label_free_entry\real_window\mtr_source_readback\run_raw_window.py | 206 | contains "p.add_argument('--out', required=True)"
C30 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\label_free_entry\real_window\mtr_source_readback\HANDOFF_RAW_LEDGER.md | 27 | contains "No additional window"
C31 | line | T5\cl829_mtr_formal_training_entry\exec\eval_card_survey_20261211\REPORT_EVAL_CARD_SURVEY_AND_07_7B_INVENTORY_20261211.md | 34 | contains "还没有定"
C32 | line | T5\cl131_post_seed2_tools\tools\cl131\common.py | 33 | contains "SPLITS_OPEN = ('synthetic', 'train')"
C33 | line | T5\cl131_post_seed2_tools\tools\cl131\common.py | 11 | contains "K = 14"
C34 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\label_free_entry\work\HANDOFF_MTR_LABEL_FREE_ENTRY.md | 14 | contains "intentionally not the unchanged AutoBot score_window"
C35 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 126 | contains "Substitute 31L searches and 992 U32 prefix"
C36 | line | T5\cl1001_wayformer_s07_s08_f3_scoring_prep\exec\delta_wf_lock.py | 1 | contains "0.01 x arithmetic mean of the three registered Wayformer seeds"
C37 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 169 | contains "Do not replace it with the mean of two passing seeds"
C38 | line | T5\cl449_heldout_blind_fit_entry\code\tests\standin_data.py | 18 | contains "K = 14"
C39 | line | T5\cl449_heldout_blind_fit_entry\code\frozen\cl162v12\cl162\core.py | 16 | contains "K = 14"
C40 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\tools\formal_model_118.py | 643911881d12fe6d7840a05fc8044d4d9af6f3f42edd86802ddf1d3910093192
N01 | nocode | 推算、建议、范围说明与未查项
```
