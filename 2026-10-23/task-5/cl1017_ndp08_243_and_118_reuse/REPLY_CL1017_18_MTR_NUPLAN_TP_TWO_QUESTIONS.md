# 答复 CL1017-18：nuPlan 吞吐实测的两问——放行 MIG 上一次不超过 15 分钟的测量；评估前向用 GPU1 和 MIG [C01]

Tier 2 - 判错的代价是 MTR 08 在 MIG 上晚起约 20 分钟，或者一颗种子的正式账本与证书落在两张卡上、卡间数值差混进打包差；恢复途径：测量有硬上限、不读标签；同一颗种子的两份账本留在同一张卡上，除非第 1 节第 2 项的逐位比对全部相同 [N01]。
Action: run derived_r4/launch_tp_a1.sh [C02]

写于 2026-12-12 10:20，会话「科研（7）」（统筹，接替科研（6）），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：交付 `T5\cl829_mtr_formal_training_entry\exec\label_free_throughput_20261206\nuplan\REPORT_TP_NUPLAN_A1_20261212.md` 的会话（「MTR nuPlan 执行会话」）[C01]。
发送本件，即负责人放行第 1 节那次测量 [N01]。

## 1 第一问：放行 MIG 上的一次测量

**时间与上限**
- 在 MIG 上做：WF WOMD 07 训完之后、MTR 08 的 MIG 验收之前 [N01]。
- GPU 总时长不超过 15 分钟，用 timeout 硬限 [N01]。

**条件，同 a1**
- 06 第 40 轮真实权重，highest 精度，不读标签 [N01]。
- 用 a1 的同一个窗口（298784bf…）[C04][C05]。

**怎么起**
- 在 142 上用服务器端程序（tmux 或 setsid），接在 WF07 的 run_end 之后自动起跑 [N01]。
- 跑完自动交给 MTR 08 的验收与起跑，不靠本机 [N01]。
- 写法照 a1 的启动脚本 [C02]，由你派生新版本。

**要回答的三件事，按先后：**
1. **8 进程单动作证书的端到端速度。** 报告里 17.7 动作/秒是按 CL722 的比例推出来的，没在 highest 下测过 [C07][C06]。
   - 时间够，再测一次 16 进程，看并发还能不能再加速。
   - 根据：a1 单进程证书只分配了 376,393,728 B 显存 [C11]，16 个进程装得下。
2. **卡间逐位比对。** 把 MIG 上同一窗口算出的行，与 a1 在 GPU1 上存下的行逐动作比较：
   - 正式账本（批 128）的行，对 a1 的 formal_r0000（摘要 d527b1ae…）[C05]；
   - 证书（批 1）的行，对 a1 的 certificate_r0000（摘要 2459b29c…）[C04]；8 进程那段跑完整个窗口时，就用它的行。
   - 每项报三个数：逐位相同的动作数、最大绝对差、top-1 模式翻转数。
   - 若 142 上 a1 的这两个文件已不在，这一项不做，在交付里写明 [N01]。
3. **MIG 单进程证书速度。** 跑几分钟即可，用来检验报告里“MIG 与 GPU1 同速”的假设 [C08]。
   - 这块 MIG 是 7g.40gb 实例 [C03]，SM 数比 GPU1 整卡少，速度不一定相同 [N01]。

**交回：**
- 上面各项读数，以及每个读数出自哪个文件；
- 换上实测值后重算的链长，与报告第 3 节的表同格式 [C09]。

## 2 第二问：评估前向可以同时用 GPU1 和 MIG

- **默认：同一颗种子的正式账本和证书在同一张卡上算** [N01]。
  - 理由：证书读出的是同一动作在两种打包下的配对差。两份账本若来自不同的卡，卡间数值差会混进打包差里 [N01]。
  - 先例：118 上 DenseTNT 跨卡比对，逐位相同的行数是 0 [C12]，个别行差到 10.76 m [C13]。
- **放宽条件：** 第 1 节第 2 项的两类行全部逐位相同、没有翻转，同一颗种子也可以拆到两张卡上，按卡空出的先后分配 [N01]。
- **先后：** MIG 训完 MTR 08 先空出，先算已经训完的种子；GPU1 训完 MTR 07 后再加入。具体怎么分，由你按重算后的链长定 [N01]。

## 3 不在本件定的

- **留出集证书的范围：** 报告第 3 节写的 224.6 到 541.5 卡时 [C10]，按报告的估计 12/29 前做不完 [C14]。
  - 由负责人在 12-13 的实测之后定。
  - 你在重算时把它单独列一行即可 [N01]。

```access
READ   | pc  | T5\cl829_mtr_formal_training_entry\exec
WRITE  | pc  | T5\cl829_mtr_formal_training_entry\exec\*
READ   | pc  | T5\cl722_mtr_trial_dispatch
READ   | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath
READ   | pc  | T5\cl1017_ndp08_243_and_118_reuse
READ   | pc  | T5\cl635_skills_release_active
```

```claims
C01 | sha | T5\cl829_mtr_formal_training_entry\exec\label_free_throughput_20261206\nuplan\REPORT_TP_NUPLAN_A1_20261212.md | e1812e3684d6ab0c1077f883886e040b8be689dc63429e29831908e334159b5d
C02 | exec | T5\cl829_mtr_formal_training_entry\exec\label_free_throughput_20261206\nuplan\derived_r4\launch_tp_a1.sh | 26faf56347bfd4242d0cb643c0f32ad2d9aac0d4dfe52bad8fd512f7483bc5ff
C03 | line | T5\cl722_mtr_trial_dispatch\records\supp04_20261129\relay142_terminal.txt | 3 | contains "MIG 7g.40gb"
C04 | line | T5\cl829_mtr_formal_training_entry\exec\label_free_throughput_20261206\nuplan\fetched_a1\run_a1\certificate\LEDGER.jsonl | 1 | contains ""sha256":"2459b29c9474be2671eb25bff1ad0eb33b4cfb1297d99b013bb1af2aacb0811b","window_id":"298784bfb6b5a050c0b127107902a38ff2ffe2903c09db4e63932dc2cc01aaac""
C05 | line | T5\cl829_mtr_formal_training_entry\exec\label_free_throughput_20261206\nuplan\fetched_a1\run_a1\formal\LEDGER.jsonl | 1 | contains ""sha256":"d527b1aeb9a6d852e1fdb0e6d02b7ea2e9294e52302de6b4f3cb9e2e3e2a2e71","window_id":"298784bfb6b5a050c0b127107902a38ff2ffe2903c09db4e63932dc2cc01aaac""
C06 | line | T5\cl722_mtr_trial_dispatch\DELIVERY_CL722_PHASE_C_20261129.md | 52 | contains "25.92"
C07 | line | T5\cl829_mtr_formal_training_entry\exec\label_free_throughput_20261206\nuplan\REPORT_TP_NUPLAN_A1_20261212.md | 61 | contains "没有在 highest 下测过"
C08 | line | T5\cl829_mtr_formal_training_entry\exec\label_free_throughput_20261206\nuplan\REPORT_TP_NUPLAN_A1_20261212.md | 62 | contains "MIG 上的速度也假定与 GPU1 相同"
C09 | line | T5\cl829_mtr_formal_training_entry\exec\label_free_throughput_20261206\nuplan\REPORT_TP_NUPLAN_A1_20261212.md | 54 | contains "开发集前向用的卡"
C10 | line | T5\cl829_mtr_formal_training_entry\exec\label_free_throughput_20261206\nuplan\REPORT_TP_NUPLAN_A1_20261212.md | 63 | contains "224.6 卡时"
C11 | line | T5\cl829_mtr_formal_training_entry\exec\label_free_throughput_20261206\nuplan\records\show_segments_a1.txt | 2 | contains ""max_memory_allocated": 376393728"
C12 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\DELIVERY_CL1017_06_DENSE_X118_MEASURE_20261211.md | 13 | contains "逐位相同：三臂都是 0 行"
C13 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\DELIVERY_CL1017_06_DENSE_X118_MEASURE_20261211.md | 25 | contains "最大 10.76 m"
C14 | line | T5\cl829_mtr_formal_training_entry\exec\label_free_throughput_20261206\nuplan\REPORT_TP_NUPLAN_A1_20261212.md | 63 | contains "12/29 前做不完"
N01 | nocode | 统筹对 MIG 测量的放行条件与评估前向用卡的安排
```
