# 交接：新会话「最小读数与关键路径」（CL1002）

Tier 1 - 若错，我们失去的是负责人排优先级时依据的清单与排程；由统筹「科研（5）」逐条把关、本会话重出即可恢复。
Action: read-only
输入：第 3 节所列文件与文档（只读）。写入：只在 `T5\cl1002_min_readings_critical_path\` 下写新文件。[N03]下游：「科研（5）」把关后交负责人定优先级与取舍。花费：无训练、无推理、不连任何服务器。

## 0 你是谁，为什么开这个会话

- 你是新会话「最小读数与关键路径」，由统筹会话「科研（5）」写本交接 [N01]。
- 负责人 12-07 11:34 同意统筹的建议：现在就为五个模型、两个数据集定下每个模型必须产出的“承载主线”的最小读数，据此出关键路径表，判断 2027-01-22 前能否完成；他建议新开会话来做，因为要读很多文件，统筹会话上下文太长。原话逐字抄录在 [C01]。
- 你只读、只整理、只提建议。不连服务器，不给执行会话写派发，不改任何已有文件，不替负责人做决定。交付物交给「科研（5）」把关。

## 1 第一条命令之前：一定不能打开的东西

先完整读这三份交接的第 1 节，再执行任何列目录、grep、cat 或读取（这些都算“打开”）：[C03] 第 1 节、[C04] 第 1 节、[C05] 第 1 节 [N02]。要点照录如下，以三份原文为准：

```text
A. 名字里含下列任何一词的文件或文件夹，一律不打开、不列内容、不 grep：
   truth  真值  sealed  封存  DEV_TRUTH  confirmation  judgement
   以及 T5 顶层所有以小写 _s 结尾的文件夹，和编号后紧跟 s 的文件夹（形如 clNNNs_*）。
   把这样的路径和别的路径放进同一条 ls 命令，整条命令也会被拦下。
B. 两个访问日志及其任何副本不打开：
   T5\cl250_womd_eval_ledger_forward\WOMD_EVAL_TRUTH_ACCESS_LOG.md
   T5\cl149_seed2_usability_gate\DEV_TRUTH_ACCESS_LOG.md
D. 名字没命中 A、但内容是封存判断的文件夹，同样不打开：
   T5\cl840_cl417_coordinator_view
   T5\cl871_handoff_autobot_womd_access_review\reviewer_prior_01
其他：
   T5\cl992s_wayformer_womd_sealed_prior 不打开；cl928_autobot_independent_confirmation 不打开；
   不 ls 文件夹 cl413_rulings_1635_freeze_heldout；
   T5\cl995_push_blindfit_seals\verify 是公开仓库的完整克隆，里面不列目录、不 grep；
   留出数据、切分清单（含 confirmation_recordings.csv）和留出结果不读、不列；
   别的会话的 SSH 日志编号文件夹不打开。
F. 不在 T5 根目录或 cl8* 之类的通配范围做递归 find / grep / ls -R，也不在 T5 根用通配符找文件；
   只在点名的子文件夹里列，并加 timeout。找不到的文件，经负责人问「科研（5）」。
G. 文件夹权限只申请 D:\Codex\2026-10-23\task-5。设备端不能删除文件。已交付或已发出的文件不改。
```

## 2 主线句与你要交的东西

工作主线（负责人 12-07 11:34 同意，写在写作备忘第 8.21 节；他说不保证后续结果仍成立，后面的实验都要先去验证这句话）[C01]：

> 对一个冻结的预测器，事后选择输入得到的空间，主要来自用实现的未来做挑选；决策时能兑现的部分，基本等于同等信息下对输出的修正。

负责人同日还说：五个模型、两个数据集的门槛不变；到时候可以做取舍，先做最优先级的，避免头重脚轻、避免跑偏；排优先级才是关键；minADE6 和 FDE 的次要指标版本要补 [C01]。

请交四份文件，都放在 `T5\cl1002_min_readings_critical_path\` 下 [N03]：

1. `MIN_READINGS_20261207.md`：五个模型（AutoBot、Wayformer、MTR、NDPNet、DenseTNT）× 两个数据集（nuPlan、WOMD）每一格一组行。[N03]每行写：读数名称；它检验主线的哪一半（前半：真值安慰剂供体比值、投影—符号关系里的 L；后半：一次前向修正相对评估折修正的收益、选择相对该修正的增量；或标“支撑，非主线”）；优先级 P0（承载主线）、P1、P2；现状（来源文件:行或台账条目时刻，加观测时刻）；还差哪些计算步骤、在哪台机器、所需时长及其依据；依赖关系。某一格在现有计划里根本没有安排的，照实写出，不要假设它有。
2. `CRITICAL_PATH_20261207.md`：按机器和卡排到 2027-01-14（摘要）与 2027-01-22（全文），写依赖、最早完成时刻及依据、离两个截止日的余量、共享卡上的冲突。[N03]写论文本身需要的时间请作为一个明确假设列出，由负责人定。最后给每个模型一个判断：按现有安排能否在截止日前拿到全部 P0 读数。
3. `TRADEOFFS_20261207.md`：只在判断为来不及时写。按先后列出可以推迟或拿掉的项，每项写论文因此失去什么。这些是建议，不是决定；负责人要在看到任何噪声输出之前定 [C01]。
4. `SECONDARY_METRICS_20261207.md`：minADE6 与 FDE 版本要补哪些读数、现有代码在哪里已经能算（写作备忘 8.10、8.11 有 AutoBot 的先例）、各需多少计算。

交付物要满足的性质（交付时附一张自查表，逐条写满足与否及证据位置）：

- P1：每一句关于某条线现状的话，都写出来源文件:行或台账条目时刻，以及观测时刻；查不到的写“未知，问某会话”，不写成已知。应失败的例子：一行写“已完成”却没有来源。
- P2：每一个时长或预计完成时刻，都写依据（实测计时的文件、单位、工作量），或标“估计”并写假设；把一台机器的速度用到另一台，要标出来。应失败的例子：一个完成日期没有依据。
- P3：每一行读数都对应主线的一半，或标“支撑，非主线”；不服务主线的读数单列为附录候选。
- P4：没有打开第 1 节的任何受保护路径。另交 `READING_CL1002.txt`，列出你打开过的每个文件（路径、读了哪些行）。[N03]
- P5：负责人的原话只从 [C01] 或台账快照 [C06]、[C07] 引用并写时刻；你自己的建议标“建议”，不与负责人的话混在一起。
- P6：如果你在读的过程中发现某个已有读数与主线句的任一半相抵触，在回复的第一段先说，并给出来源。

## 3 从哪里读

- 台账（Google Doc `10Gp9ISPRjDkLHQgAeH4K-lFnHNSqGpf4rc4UEgaKFKU`）：12-06 17:43–23:15 的条目在快照 [C07]，12-06 23:15 至 12-07 11:38 的条目在快照 [C06]，之后的在文档末尾 [N04]。
- 写作备忘（Claude Doc `https://claude.ai/artifact/Af3Saeu6RKAd7zqG6XbQJV`）：8.21（主线与贡献方向）、8.20（AutoBot WOMD 读数）、8.4（范围与跨模型）、8.10 与 8.11（次要指标）[N04]。
- 记忆文件 `/areas/research-lines-status-1204.md`、`/areas/research-lines-status-1207.md`、`/areas/paper-writing-notes.md`、`/areas/lab-servers.md` [N04]。
- [C03] 第 3、4 节：12-06 晚间的会话名册与各线状况，作为起点，要用台账更新到今天 [N04]。
- 各线文件夹（只是从哪里找的指引，不是现状陈述；每个文件夹里先找最新的交付和把关记录）[N05]：
  - Wayformer nuPlan：`cl807_wayformer_noise_production`、`cl788_wayformer_ledger_stage_b`、`cl1001_wayformer_s07_s08_f3_scoring_prep`、`cl443_wayformer_plan_v0_3\out`
  - Wayformer WOMD：`cl992_wayformer_womd_training_package`
  - MTR：`cl829_mtr_formal_training_entry\exec`、`cl829_auto_resume_prelaunch`
  - NDPNet 与 DenseTNT：`cl993_ndpnet_densetnt_seed08_ledger_criticalpath`、`cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep`
  - AutoBot nuPlan 留出：`cl997_heldout7b_approval_package`、`cl999_heldout_protected_build_prep`（只读其中的计划、派发与报告文本）
- 研究日志（Google Doc `13OvjsBpRcafXCryYniaprs05XfaFgGQOw8pL8etjHjk`）最后几节，必要时再读 [N04]。

## 4 做事的规矩

- 服务器上的状态一律写“执行方读数”，并写读数时刻 [N02]。
- 任何摘要打印完整 64 位，只从完整输出里抄；计算摘要的命令不和使用它的步骤放在同一批 [N02]。
- 数字计算放在 Claude Science 里做，并保存脚本 [N02]。
- 拿不准的地方停下来问（经负责人转给「科研（5）」），不要猜 [N02]。
- 完成后在回复里列出四份文件和 READING 文件的路径与完整 SHA-256，路径和摘要放在同一个代码块里 [N02]。

## 5 你的第一步

1. 核对本文件旁的 CLAIMS 回执：末行为 RESULT: PASS，且记录的摘要等于你收到的字节；否则停下。
2. 调用 skill research-core。
3. 申请 T5 文件夹权限（只申请 `D:\Codex\2026-10-23\task-5`）。
4. 读 [C03]、[C04]、[C05] 的第 1 节；再按第 3 节读输入；再出第 2 节的四份文件与 READING 文件；然后回负责人。

```claims
C01 | sha | T5\cl1002_min_readings_critical_path\OWNER_MESSAGE_20261207_1134.txt | 80fc1c94815dcd2161ceada389f004fad11ed7f74096b696dd01b1f84974997b
C03 | sha | T5\cl1000_handoff_keyan_5\HANDOFF_CL1000_KEYAN_5.md | 3ad367cf666928c1a5c48b24f468e9f40b86c5d7307e6fbfbd04fb792c9a1eb1
C04 | sha | T5\cl994_handoff_keyan_4\HANDOFF_CL994_KEYAN_4.md | 709cb247be9832aeab7e06dba02e6b14c9ad02bfd25fbb2ec4dae3c68608f9f2
C05 | sha | T5\cl969_handoff_keyan_3\HANDOFF_CL969_KEYAN_3.md | 115f54cd931da0492e6c43ad42a2d6eb30687a863ce924de5c3820dee1f04757
C06 | sha | T5\cl1002_min_readings_critical_path\LEDGER_SNAPSHOT_20261206_2315_20261207_1138.txt | e71dd97faea148af1feb85d9540755bbb1c4e7d9395a4a3cbb49287b159e6725
C07 | sha | T5\cl1000_handoff_keyan_5\LEDGER_SNAPSHOT_20261206_1743_2315.txt | ab9e5787adaaa84dd45d19692e41fad7ea587837bc2310c250408d996f962a9a
N01 | nocode | session name and role set by the coordinator 科研（5） on 2026-12-07 after the owner's message of 11:34 recorded in C01; no statement about code
N02 | nocode | access constraints and working rules copied from section 1 of C03, C04 and C05 and from the owner's saved standing rules; no statement about code
N03 | nocode | deliverable list and acceptance properties written by the coordinator as properties, not expected outputs; no statement about code
N04 | nocode | locations of the ledger, memo sections, memory files and journal as used by the coordinator on 2026-12-07; memo section 8.21 written by the coordinator on 2026-12-07 before this handoff; no statement about code
N05 | nocode | folder names are reading pointers taken from the T5 top-level listing made on 2026-12-07 before this handoff and from C03; they state no line status
```
