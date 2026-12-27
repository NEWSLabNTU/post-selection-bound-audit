# 统筹答复 CL1013：MTR WOMD 08 首批爆显存的处置；Wayformer WOMD 的 P5 与 checkpoint 归档 [C01][C02]

Tier 1 - 判错的代价是 MTR WOMD 08 因可续的停因空停，或 Wayformer WOMD 的 P5 在三颗训完前读了评估未来，或归档多搬 80 GB 无用的中间件；恢复途径：本件不启动任何运行，只给两条线的处置口径，各线照既有授权执行并事后记录 [N01]。
Action: none
写于 2026-12-11 16:18，会话「科研（7）」，技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。

## 1 MTR WOMD 08：第一个 batch 就爆显存

收件：写 `RULING_20261211_S08_STOPS_KEYAN6.md` 的会话「MTR WOMD 执行会话」[C02]。

- 负责人 12-07 的原话已经覆盖这一停因：“遇到第一个 batch 就爆显存、没留下新检查点的，等 GPU1 空出足够显存后从同一个检查点再续” [C03]。同一句后面写明“这些都属工程处理，不必逐次请示，事后记录即可” [C04]。
- 科研（6）12-11 的答复只列了 CUDA 启动超时 [C05]，漏了这半句；这是科研（6）转述时收窄了 12-07 的原话，不是新的裁定。照 12-07 原话办，你的记录第 3 条随之作废 [N01]。
- 做法：停因确认为第一个 batch 爆显存、且没有留下新的检查点时，等 GPU1 空闲显存不低于现有看守续跑时用的门槛 [C06]，再从同一个已归档检查点续为新尝试，不重跑，事后写记录。同一检查点再次在第一个 batch 爆显存，停下报告，不再续 [N01]。
- 其余停因仍照原话：停下报告，不续 [N01]。

## 2 Wayformer WOMD：P5 读不读评估未来

收件：交付 `REPLY_P1_ARCHIVE_P5_20261211.md` 的会话「Wayformer WOMD 缓存构建执行」[C01]。

- 你查得对：CL196 的窗口代码用自车第 21–50 帧的有效位筛窗 [C07]。但登记把这一步放在每颗种子的那一次真值读取里做（补充说明 04 第 5 条）[C08]，读取要等三颗全部训完（第 4 条）[C09]。所以 P5 **不做**这个筛选 [N01]。
- 负责人 11-29 的裁定：“WOMD 评估输入在 241 上建，照“建不是读”记账，不打开未来字段，评估分片不离开 241” [C10]。MTR 的评估输入就是照此建的：按登记的窗口键逐个对上转换后的场景，加载时清空未来，只存白名单的历史、地图与身份字段，未来字段存 0，记为 build, not a read [C11][C12]。
- 结论：P5 照 CL722 补充 06 的路线建，可以在训练期间做，不必等 08 训完。四条约束：窗口集用登记的窗口键名单，不在本线进程里由未来有效位重新筛；未来帧在加载时清空，原生分支若因需要未来有效位而丢掉自车就拒绝并报告，不用任何恢复未来帧的变通；输出只存历史、地图与身份字段，读回核未来字段数为 0；访问记录照 CL250 的格式记一条 build, not a read [N01]。
- 你方先写建构脚本并在训练分片上演练，交回后统筹核，再给放行；Wayformer 的窗口名单是否与 MTR 用的同一份，第 0 步用摘要核，不同就停下问 [N01]。

## 3 Wayformer WOMD：中间 checkpoint 存不存

- 终点一套照你的方案做两份：本机一份，243 一份只读目录，不放 GitHub [C13][C14]。
- 150 个中间 checkpoint 不搬：留在 142 训练根原处，不移不删。理由：登记的读数只用第 150 轮，现有文件里没有用到中间 checkpoint 的分析；每颗约 27 GB，要经本机中转，属纯工程开销 [C15]。没选的做法是照 CL237 全部存进 243：它对应的是 nuPlan 正式种子的先例，那里没有这条线的读数要求。以后若有具体分析要用中间轮次，再按需补拷 [N01]。
- 归档的写入派发在 06 的 P1 打出终点核对通过之后给，与明早的回读一起核 [N01]。

```claims
C01 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\line_todo_20261211\REPLY_P1_ARCHIVE_P5_20261211.md | 1f6e7c11b688cf8e272e1c05942c9dd5dbc7766e56921c5f0e5acf246b2f102c
C02 | sha | T5\cl829_mtr_formal_training_entry\exec\handoff_20261206\s0708_recovery\RULING_20261211_S08_STOPS_KEYAN6.md | e7b17bd678cc04a089565f7bcb8a34f07148527413e3c53d0ee37f915150a214
C03 | ruling | T5\cl829_mtr_formal_training_entry\exec\handoff_20261206\recovery16\USER_INSTRUCTION_20261207_1944_S07_S08_MANUAL.md | 5 | contains "遇到第一个 batch 就爆显存、没留下新检查点的，等 GPU1 空出足够显存后从同一个检查点再续"
C04 | ruling | T5\cl829_mtr_formal_training_entry\exec\handoff_20261206\recovery16\USER_INSTRUCTION_20261207_1944_S07_S08_MANUAL.md | 5 | contains "这些都属工程处理，不必逐次请示，事后记录即可"
C05 | line | T5\cl829_mtr_formal_training_entry\exec\handoff_20261206\s0708_recovery\RULING_20261211_S08_STOPS_KEYAN6.md | 7 | contains "停因是别的,停下报告,不续"
C06 | line | T5\cl829_mtr_formal_training_entry\exec\handoff_20261206\s0708_recovery\watch_s08_extra_once_20261210.py | 112 | contains "if int(free)<22528:"
C07 | line | T5\cl992_wayformer_womd_training_package\s3_exec\line_todo_20261211\REPLY_P1_ARCHIVE_P5_20261211.md | 32 | contains "Future valid bits as a window filter"
C08 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 558 | contains "每颗种子的读取里，先套用"
C09 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 557 | contains "三颗种子全部训练结束之后，才做评估真值的读取"
C10 | ruling | T5\cl722_mtr_trial_dispatch\RULINGS_2026-11-29_2322_builds_and_mtr_packing.md | 3 | contains "WOMD 评估输入在 241 上建，照“建不是读”记账，不打开未来字段，评估分片不离开 241"
C11 | line | T5\cl722_mtr_trial_dispatch\RELEASE_CL722_SUPP06_WOMD_EVAL_BUILD_r2.md | 48 | contains "If the native branch drops the ego after clearing (a filter that needs future validity), the script refuses"
C12 | line | T5\cl722_mtr_trial_dispatch\DELIVERY_CL722_SUPPLEMENT_06_WOMD_EVAL_BUILD_20261130.md | 26 | contains "build, not a read"
C13 | line | T5\cl992_wayformer_womd_training_package\s3_exec\line_todo_20261211\REPLY_P1_ARCHIVE_P5_20261211.md | 25 | contains "Not proposed: the GitHub copy"
C14 | line | T5\cl992_wayformer_womd_training_package\s3_exec\line_todo_20261211\REPLY_P1_ARCHIVE_P5_20261211.md | 26 | contains "Open choice: all 150 checkpoints of each seed on 243 as CL237 did"
C15 | line | T5\cl992_wayformer_womd_training_package\s3_exec\line_todo_20261211\REPLY_P1_ARCHIVE_P5_20261211.md | 26 | contains "about 27.4 GB per seed"
N01 | nocode | coordinator's answers to two executor questions; applies existing owner rulings, starts nothing
```
