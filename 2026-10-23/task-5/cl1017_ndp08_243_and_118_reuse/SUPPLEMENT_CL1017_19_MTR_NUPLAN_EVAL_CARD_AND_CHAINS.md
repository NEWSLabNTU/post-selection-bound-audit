# 补充 CL1017-19：答复 18 第 2 节先暂停，由 b1 的实测决定；118 GPU1 上测一次 4090 的评估速度；MTR 08、07 的开训链放到 142 服务器上；b1 的确定性段提前 [C01]

Tier 2 - 判错的代价是评估前向在不合登记的卡型组合上跑，或 MIG、GPU1 训完后空等开训，或拿错的速度排 12/29 的链；恢复途径：本件只放行一次不超过 30 分钟、不读标签的测量，开训要等统筹把关后的放行件，卡型改动要负责人裁定 [N01]。
Action: run tools/mig_cert_r2.py [C03]

写于 2026-12-12 11:12，会话「科研（7）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：交付 `T5\cl829_mtr_formal_training_entry\exec\mig_cert_b1_20261212\DELIVERY_CL1017_18_MIG_B1_ARMED_20261212.md` 的会话（「MTR nuPlan 执行会话」）[C01]。
同时收到你的更正件 [C02]。
负责人已同意第 3 节那次 118 GPU1 上的测量 [C20]。

## 0 答复 18 第 2 节先暂停，由 b1 的实测决定

- 答复 18 第 2 节 [C06] 说评估前向可以同时用 GPU1 和 MIG。
- 现行条文 CL824 r2 有两条与它相抵：
  - A100 的 MIG 实例与整张 A100 算两种卡型 [C04]；
  - 三颗种子的评估前向要在同一卡型上做 [C05]。
  我答复前没读这份条文，是我的错。
- 把两者分开的这条规定是预防性的。GPU1 与 MIG 的评估输出从没有比过 [N01]。所以第 2 节先暂停，不作废，由 b1 的跨卡逐位比对来定 [N01]。
- b1 交回后：
  - 正式账本和证书的行全部逐位相同、top-1 没有变化：负责人确认后恢复第 2 节，两张卡一起做评估 [N01]；
  - 有差别：评估仍在 GPU1 上做，或按第 3 节的测量改到 4090 [N01]。
- 在这之前，评估的排程照现行规定按 GPU1 写 [C07]。

## 1 b1：确定性段排到 16 进程之前

- 现在的计划里，确定性段排在最后，标为可选 [C09]；16 进程段排在它前面，且不限时 [C08]。
- 要求：确定性段不可跳过，排在 16 进程之前；时间不够时跳过的是 16 进程 [N01]。
- 确定性段要量两样，各报速度，以及与不开时逐动作比的逐位相同数、最大绝对差、top-1 变化数 [N01]：
  - 正式账本一遍；
  - 8 进程证书至少 60 秒。
- 能在 WF07 训完前安全换上，就换；换不了，b1 照原样跑，在交付里写明 [N01]。

## 2 确定性怎么定（回答你的第二问）

- 默认打开 [N01]。依据：
  - 负责人 12-07 定 MTR 正式评估用 highest 时，引的是 Wayformer 计划第 318–319 行 [C10]；
  - 第 318 行写的是“评估 highest、确定性” [C19]。
- 只有一种情形可以不开：在真正做评估的那一卡型上，开与不开时，正式账本和证书的输出全部逐位相同。那时这个开关不改变任何数，取快的那个 [N01]。
- 打开后有算子报错跑不了：停下报告 [N01]。

## 3 放行：118 GPU1 上测一次 4090 的评估速度（不超过 30 分钟 GPU 时间）

**为什么测**
- 照现行同卡型规定，评估只能在 142 GPU1 上做。按你的链长，只用 GPU1 时：
  - 单进程证书，接标签在 01-03 至 01-07 [C18]；
  - 8 进程（推断），接标签在 12-27 至 12-31 [C18]。
  - 两者都不含留出证书。
- 若三颗种子的评估全部改在同一种 4090 上做，CL824 的同卡型条款照样满足 [C05]。是否改，由负责人在测量后定 [N01]。
- 参照：133、139 的 5090 上，MTR WOMD 07 证书的全量实测是 28.78 动作/秒 [C15]。

**怎么测**
- 第一步只读核对，一起报：
  - 118 GPU1 空着，没有别人的进程；有别人在用就停下报告；
  - 118 上有 MTR 的软件环境；
  - 06 第 40 轮权重（d9e20727…）[C14] 与 a1 那个窗口的输入，经 NAS 或别的服务器间路线放到 118；
  - 118 两个盘的可用空间。
- 条件同 a1：真实权重，highest，不读标签，同一窗口 [N01]。
- 用服务器端程序（tmux 或 setsid）跑，带 timeout 硬上限，不靠本机 [N01]。
- 依次测：
  1. 正式账本两遍，两遍逐位比对，量重复前向的一致性；
  2. 8 进程证书跑完整个窗口；
  3. 确定性段，量法同第 1 节；
  4. 单进程证书，限 120 秒；
  5. 16 进程证书，时间够才测。
- 存储：a1 的证书每 3,256 个动作写 58,112,774 B [C16]。照此推算整颗开发集的账本体量，与 118 本地空间和 lab drive 的实测写速对比，写一行结论：账本该放哪 [N01]。

**交回**
- 各段读数及出处文件；
- 换上读数后的链长，分四种：
  - 142 GPU1 只用一张；
  - 118 一张 4090；
  - 118 两张 4090；
  - 留出证书单列一行。

## 4 MTR 08、07 的开训链：今天由你做，放到 142 服务器上

你在交付里写，MTR 08 接续还没接上 [C11]。这正是 12/29 的关键路径：MIG 若空等，08 晚训完；GPU1 若空等，07 晚训完 [N01]。

- **08（MIG）：** 链为：
  1. b1 写出 CHAIN_DONE；
  2. MIG 确定性验收 [C12]；
  3. 验收通过且有放行时，起 08 训练。
- **07（GPU1）：** 链为：
  1. WF WOMD 08 写出结束记录；
  2. GPU1 空出；
  3. 有放行时，起 07 训练 [C13]。
- **放行：** 负责人已预先签字 [C20]：两颗的开训包经统筹按开训前的规矩把关、出了放行件之后，验收通过就自动开训，不再逐次问负责人。放行件出来之前，链停在开训前等，并记一行 [N01]。
- **交我把关的东西：**
  - 开训包：入口、配置、运行身份；
  - 验收脚本；
  - 等待程序；
  - 绑定文件的路径与摘要；
  - 验收计划。
  我按开训前的规矩把关，通过后出放行件 [N01]。
- 两条链都在 142 上用 tmux 或 setsid 跑，SSH 断开、本机离线都不影响 [N01]。

## 5 明天的回读

- b1 自己在 142 上做比对、写结果 [C01]，所以不用另挂读取。
- 要求是：下游任何一步都不等本机。本机会话内的定时只用来取回结果，丢了也不误事 [N01]。

## 6 顺带查两件事，各给文件与行号

1. **留出无标签输入的构建（第 17 项 [C17]）能否早于 MTR 的 7b 放行开始？** 哪些输入依赖开发集的结果，哪些不依赖？这一项估 11.65 到 29.81 小时 [C17]。
2. **第 12 到 15 项里，哪些现在就能用替身数据把脚本写好、演练好？** 目的是训完后这段按最短时间走 [N01]。

```access
READ   | pc  | T5\cl829_mtr_formal_training_entry\exec
WRITE  | pc  | T5\cl829_mtr_formal_training_entry\exec\*
READ   | pc  | T5\cl824_mtr_4090_determinism_and_hardware
READ   | pc  | T5\cl443_wayformer_plan_v0_3
READ   | pc  | T5\cl1017_ndp08_243_and_118_reuse
READ   | pc  | T5\cl635_skills_release_active
```

```claims
C01 | sha | T5\cl829_mtr_formal_training_entry\exec\mig_cert_b1_20261212\DELIVERY_CL1017_18_MIG_B1_ARMED_20261212.md | 473e540bb32757824b857481e379ffbcba8de4b791b01ea33c9251600c6b07f6
C02 | sha | T5\cl829_mtr_formal_training_entry\exec\label_free_throughput_20261206\nuplan\CORRECTION_01_REPORT_TP_NUPLAN_A1_20261212.md | 745c76ad2660a98869245b56230de1234b77199a6d7e5229a5b4d40390be0d2e
C03 | exec | T5\cl829_mtr_formal_training_entry\exec\mig_cert_b1_20261212\tools\mig_cert_r2.py | eaa9060324b8cf85b34008edc30f7bade06f36fb9ae3a7a5db7c67ceedb5ce37
C04 | line | T5\cl824_mtr_4090_determinism_and_hardware\DECISION_CL824_MTR_HARDWARE_DETERMINISM_SCHEDULE_r2.md | 29 | contains "A100 的 MIG 实例与整张 A100 算作两种卡型"
C05 | line | T5\cl824_mtr_4090_determinism_and_hardware\DECISION_CL824_MTR_HARDWARE_DETERMINISM_SCHEDULE_r2.md | 45 | contains "同一数据集三颗种子在同一卡型、同一软件栈上做"
C06 | line | T5\cl1017_ndp08_243_and_118_reuse\REPLY_CL1017_18_MTR_NUPLAN_TP_TWO_QUESTIONS.md | 41 | contains "评估前向可以同时用 GPU1 和 MIG"
C07 | line | T5\cl829_mtr_formal_training_entry\exec\server_todo_20261211\SERVER_TODO_BEFORE_1229_MTR_NUPLAN_20261211.md | 47 | contains "现行同卡型规定"
C08 | line | T5\cl829_mtr_formal_training_entry\exec\mig_cert_b1_20261212\PLAN_MIG_B1.json | 19 | contains ""name": "cert16""
C09 | line | T5\cl829_mtr_formal_training_entry\exec\mig_cert_b1_20261212\PLAN_MIG_B1.json | 20 | contains ""optional": true"
C19 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 318 | contains "评估 highest、确定性"
C10 | line | T5\cl829_mtr_formal_training_entry\exec\label_free_throughput_20261206\nuplan\records\OWNER_RULING_20261207_R3.txt | 3 | contains "依据 Wayformer 计划第 318–319 行"
C11 | line | T5\cl829_mtr_formal_training_entry\exec\mig_cert_b1_20261212\DELIVERY_CL1017_18_MIG_B1_ARMED_20261212.md | 59 | contains "MTR 08 接续还没有接上"
C12 | line | T5\cl829_mtr_formal_training_entry\exec\server_todo_20261211\SERVER_TODO_BEFORE_1229_MTR_NUPLAN_20261211.md | 41 | contains "MTR 08 的 MIG 确定性验收"
C13 | line | T5\cl829_mtr_formal_training_entry\exec\server_todo_20261211\SERVER_TODO_BEFORE_1229_MTR_NUPLAN_20261211.md | 44 | contains "MTR 07 训练 40 轮"
C14 | line | T5\cl829_mtr_formal_training_entry\exec\mig_cert_b1_20261212\records\deploy_b1_r2_01_out.txt | 77 | contains "d9e2072724b38cfa60d8e09f66b83d848a566330365f6f08d28764d5880338bb"
C15 | line | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\SUPP13_CORUN_RECORD_20261211.md | 36 | contains "合 28.78 动作/s"
C16 | line | T5\cl829_mtr_formal_training_entry\exec\label_free_throughput_20261206\nuplan\records\show_segments_a1.txt | 2 | contains ""bytes_written": 58112774"
C17 | line | T5\cl829_mtr_formal_training_entry\exec\server_todo_20261211\SERVER_TODO_BEFORE_1229_MTR_NUPLAN_20261211.md | 55 | contains "11.65–29.81 h"
C18 | output | T5\cl829_mtr_formal_training_entry\exec\nuplan_chain_estimate_20261211\records\chain_estimate_03_out.txt | regex GPU1 only . dev forwards end .* label join (01-03 17:33\|01-07 23:08\|12-27 15:00\|12-31 20:35) | exactly 4
C20 | ruling | T5\cl1017_ndp08_243_and_118_reuse\USER_INSTRUCTION_20261212_1105_118_AND_PRESIGN.md | 3 | contains "这样才能无缝衔接"
N01 | nocode | 统筹对卡型、确定性、测量与开训链的安排
```
