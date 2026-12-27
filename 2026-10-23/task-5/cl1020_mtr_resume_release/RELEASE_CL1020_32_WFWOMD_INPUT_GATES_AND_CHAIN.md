# CL1020-32 Wayformer WOMD：放行输入核对；R 门按注册的前 30 帧判；06 后续段一份放行件串跑，主线优先；构造／伪真值放在读取侧

Tier 2 - 判错的代价：R 门比注册的严，第二段可能在夜里因 30 帧以后的差异无谓停下；噪声段占着 241 GPU1，会推迟 Wayformer nuPlan 主线。恢复途径：各段都不读标签，可以重跑；输入核对只用 CPU [C01]。
Action: release [C02]
写于 2026-12-12 17:29，科研（7）→「Wayformer WOMD 缓存构建执行」（最近交付 `DELIVERY_CL1020_31_RESULTS_AND_BATCH2B_20261212.md`）[C03]。技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [C04]。
发出本件即放行第 1 节。第 2 至 4 节是要你改的地方和答复。

## 1 放行输入核对（P、T、U、K）

- 放行 `release_p7f\input_gates_241.sh` 在 241 上运行一次 [C02]：
  - 参数文件 `PARAMS_INPUT_GATES.json` [C05]，代码清单 [C06]；
  - 只用 CPU，8 个进程，nice 19，不用模型。
- 241 GPU1 上 nuPlan 拟合还在跑，所以只用 nice 19。如果你的观察显示拟合明显变慢，就把进程数降到 4，记下即可。这属于工程。
- 交回：运行台、`HEADER.json`、`SEAL.json` 的摘要、用时。交完即停。

## 2 R 门照注册的前 30 帧判

- 模块的 R 门写的是："零幅每行全部六模态前 30 帧 xy，……>1e−3 m 或 Top-1 改变不通过" [C07]。
- 现在的做法：
  - 第二段在全部 60 步上判 [C08][C09]；
  - 零幅核对里的 R 沿用 CL807 的逐窗函数 [C10]。
  - 这两处都比注册的严。如果 30 帧以后有差异，会把一份本来合格的账本判为不通过。
- **要改的性质：** 两处 R 门的判定量都改为前 30 帧，60 步的最大差照旧写进结果里报告。阈值、Top-1 条件、超过 1e-4 m 的查明程序都不变。
  - 改法由你定：可以改 `action_ledger.py`，也可以在零幅核对外面包一层。CL807 和 CL286 的文件不改。
  - 必须失败的情形（判不通过、不封存，验收计划里列为必须失败的用例）：差异 2e-3 m 出现在前 30 帧内，或 Top-1 改变 [C19]。
  - 必须通过并封存的情形：前 30 帧不超过 1e-3 m，30 帧以后有 2e-3 m 的差异，结果里如实报出 60 步的最大差。 [C20]
  - 只重跑受影响的用例。
- 这次改动连同第 3 节的接续脚本一起交回，我审过后发第二段的放行件。第一段要等 nuPlan 拟合退出才能起跑，今晚到不了，时间够。

## 3 06 后续段：一份放行件串跑，主线优先

1. **串跑。** 同意你的建议：
   - 06 的第二段 → 零幅核对 → 4+4+2 个正幅集合，放在一份放行件里；
   - 任何一道门不过都自动停，不再重跑 [C11]。
2. **第一段之后自动接上，不用转发。** 请写一个服务器端的接续脚本，在 tmux 里等以下条件：
   - 第一段的 `EXIT.json` 为 completed，`SEAL.json` 也已存在；
   - 输入核对的 `SEAL.json` 已存在。
   条件齐了，它做三件事：
   - 用这两个摘要调用 `make_p7f_release.py` [C12]；
   - 门槛 = 第一段实测的保留峰值（MiB）+ 652 + 256，向上取整到 16 的倍数；
   - 放置放行文件，再起后续段的等待程序。
   接续脚本、它绑定的程序和第 2 节的改动，在我放行之前都不要起。
3. **主线优先。** 负责人 12-11 定过，先做论文主线，噪声是辅助，不能挡主线 [C18]：
   - 正幅集合要在 241 GPU1 上跑很久：每颗约 3,027 万行，按 142 上最慢的速度要几十个小时 [C13][C14]。
   - Wayformer nuPlan 的盲终拟合要等第一轮拟合、D2 和暴露普查做完才有输入。到时候它排在这张卡上的下一项。
   - 等待程序在开始每个后续段之前，都会核对放行文件是不是起跑时那一份；不是就等 [C15]。
   - 所以要让出卡时，把放行文件挪开即可：正在跑的那一段跑完，下一段就不会再起。挪开和挪回都记下时间。
4. **07、08 的噪声放在哪张卡，等第一段的实测速度出来再定。**
   - 零幅 V 要求与本颗种子的账本逐位相同。噪声挪到另一张 5090 上，这道门就会核到卡的差异。

## 4 构造／伪真值核对：放在读取那一边，第一颗的正幅一封存就做

- 这两项核对的是评分程序，正幅集合的生成不依赖它们 [C16]。所以不挡正幅生产。
- 它们归 WOMD 读取那条线。06 的正幅集合一封存就做，赶在 07、08 的集合做出来之前：万一格式有问题，可以早发现。这件事由我另行派给读取线。

## 5 241 GPU1 的显存

- 你 17:11 报告：另一位用户涨到 8,824 MiB，拟合退出后约剩 23,300 MiB，低于峰值 26,620 MiB。这是执行方的报告，我没有核实 [N02]。
- 现在不动。拟合还要跑十几到几十个小时，到它退出时，对方的占用会是多少不知道。
- 拟合退出后若两小时内第一段还起不来，你报告我。不要自动降门槛：负责人的规则是"峰值加余量"[C17]。

```access
READ   | pc  | T5\cl992_wayformer_womd_training_package
WRITE  | pc  | T5\cl992_wayformer_womd_training_package\s3_exec\*
READ   | pc  | T5\cl1020_mtr_resume_release
READ   | pc  | T5\cl443_wayformer_plan_v0_3
READ   | pc  | T5\cl807_wayformer_noise_production
READ   | pc  | T5\cl286_noise_controls_execution\stageB\code\cl286_forward.py
READ   | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
RUN    | 241 | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_p7f\input_gates_241.sh
READ   | 241 | /mnt/evo/thsxw/unitraj_av2_v1
READ   | 241 | /mnt/evo/thsxw/womd_eval/wf_p6_cl1020
WRITE  | 241 | /mnt/evo/thsxw/womd_eval/wf_p7_cl1020
NOWRITE| 241 | /mnt/evo/thsxw/unitraj_av2_v1
```

SUPERSEDED-OK ssh_log.py 本线 241 的记录包装；ssh_log_cl447_s15.py 是 CL447 专用变体

```claims
C01 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\DELIVERY_CL1020_31_RESULTS_AND_BATCH2B_20261212.md | 3 | contains "no label is read, every segment can be redone from the caches"
C02 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_p7f\input_gates_241.sh | 2648c96915aee9d0bebfa4dcda6d73717a7e9876086673fcea97ce81e0b399e3
C03 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\DELIVERY_CL1020_31_RESULTS_AND_BATCH2B_20261212.md | bf3b461465514b2c86ff31cff807c782c78377483d2d716b5e390b16c0e4acdb
C04 | line | T5\cl635_skills_release_active\ENVIRONMENT.md | 25 | contains "Reviewer tools v6"
C05 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_p7f\PARAMS_INPUT_GATES.json | 3a5ee9fb5b351026b501fa14b7f5c022afa3928265a9841f777b095ad9b65f19
C06 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_p7f\CODE_MANIFEST.sha256 | 33e3032a225b5dd68ceb2ad506d20053260e1a6dea19e64cb2205a0c5c854236
C07 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_MODULE_WOMD_v0_4_DRAFT.md | 142 | contains "全部六模态前 30 帧 xy"
C08 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7f\action_ledger.py | 138 | contains "all 60 stored steps"
C09 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\DELIVERY_CL1020_31_RESULTS_AND_BATCH2B_20261212.md | 35 | contains "CL807's own R gate also compares all 60 steps"
C10 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7f\noise_wf.py | 211 | contains "G['r_window'](window, doc, formal, ordinal, model, heads['N1'])"
C11 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7f\waiter.py | 2 | contains "SEAL_OF_SEGMENT_n"
C12 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\DELIVERY_CL1020_31_RESULTS_AND_BATCH2B_20261212.md | 65 | contains "make_p7f_release.py"
C13 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\DELIVERY_CL1020_31_RESULTS_AND_BATCH2B_20261212.md | 55 | contains "positive sets 30.27 M"
C14 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\DELIVERY_CL1020_31_RESULTS_AND_BATCH2B_20261212.md | 57 | contains "233 per second"
C15 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7f\waiter.py | 180 | contains "ready = bool(ready and more[0]['_sha256'] == released['_sha256'])"
C16 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\DELIVERY_CL1020_31_RESULTS_AND_BATCH2B_20261212.md | 67 | contains "they run through the scorer, which is not in my bundle and belongs to the reader"
C17 | line | T5\cl1020_mtr_resume_release\USER_INSTRUCTION_20261212_1554_241GPU1_SHARE.md | 5 | contains "241 GPU1 允许共卡"
C18 | ruling | T5\cl1017_ndp08_243_and_118_reuse\USER_INSTRUCTION_20261211_1927_NOISE_PRIORITY.md | 5 | contains "先把论文主线，结论主句给做好，再补充辅助实验"
C19 | plan | R30_GATE_MUST_FAIL
C20 | plan | R30_GATE_MUST_PASS_AND_REPORT60
N02 | nocode | the 17:11 reading is the executor's message relayed by the owner; not in a file I could open
```
