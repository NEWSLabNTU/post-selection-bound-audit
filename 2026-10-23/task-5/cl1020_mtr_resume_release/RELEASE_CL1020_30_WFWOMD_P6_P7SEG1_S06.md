# 放行 CL1020-30-R1：Wayformer WOMD 06 的 P6 搬运、CPU 预检和 P7 第一段（正式 xy30 参照），并答第一批的三个问题 [C01]

Tier 2 - 判错的代价是 P7 用了错的权重，或者 241 GPU1 被一次失败的运行占掉。恢复途径：全程不读标签，P6 和第一段都可以重做 [N01]。
Action: release [C02][C03][C04]

写于 2026-12-12 16:17，会话「科研（7）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：交付 `T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\DELIVERY_CL1020_30_BATCH1_20261212.md` 的「Wayformer WOMD 缓存构建执行」[C01]。走查与证据清单见 C05。

## 0 先读 30a、30b

你这批交付时还没读到补充 30b [C06]。负责人已经裁定：241 GPU1 允许共卡，判据是卡上没有我们自己的进程，且空闲显存不低于 P7 实测峰值加余量 [C07]。所以放行的是**草稿 B**（`ours_absent_free`，28,000 MiB）[C08]。草稿 A 不用 [N01]。

## 1 P6：放行

- 发送程序 `emit_142.sh`，摘要 `bf747dc853f4fad9f1669ddb8bbc41d2824b910392cd7faf55e1afd2d64c22d9` [C02]。
- 33 个文件的清单 `MANIFEST.json`，摘要 `56d8bcb47ffbc3497d7bf01e5519d8cd15993c5774a3e7675772b4611b42a122` [C09]。
- 分块用 `make_p6.py` [C10]，落地用 `land.py` [C11]，照你第 2 节的四步。
- 落地写到 241 的 `/mnt/evo/thsxw/womd_eval/wf_p6_cl1020/s06` [N01]。
- **142 上加两个只读路径**：`/home/thsxw/wf_train/entry` 和 `/home/thsxw/cl464/src/UniTraj_dea7c744_worker_patch/unitraj`。训练代码确实在那里：正式配置里写着这个 unitraj 路径 [C12]，142 的读数里有 entry 下的 `train_entry.py` [C13]。
- 241 的 `/mnt/evo/thsxw/unitraj_av2_v1` 只读，只用它的解释器。P6、P7 都确认可用，与 P5 相同 [C14]。

## 2 CPU 预检：放行

- 程序 `preflight_241.sh`，摘要 `5aeaf7e00ea935a99b416a9f1b7ce85e84d82cac139864c8f3865253658eea60` [C03]。
- 参数文件 `PREFLIGHT_PARAMS_S06.json`，摘要 `83e32d4f015998821b098fc4bbdf3790c871a9f7553bad36f15071c077c3c9cc` [C15]。
- 在 P6 的落地回执出来以后跑。不用 GPU，不存预测 [N01]。

## 3 P7 第一段：放行，但要等第 1、2 节都过了

- 放行件就是草稿 B，`RELEASE_DRAFT_B_OURS_ABSENT_FREE.json`，摘要 `f17590200c67588214e2fecdacd5759e2b05e5fefc46f5065fa9eb9a1dd6e3b9` [C08]。
- 用 `place_release_B_OURS_ABSENT_FREE_241.sh` 放上去，摘要 `aad642fd64b59f28f7eda2403879af8f1a00796aed26c766be93b6faa4c82703` [C04]。
- **放的前提**：P6 的 `LANDING_RECEIPT.json` 已经有了，而且 CPU 预检通过。两样缺一样就不放 [N01]。
- 草稿里的 28,000 MiB 来自你给的推算：同一架构、批 128，在 142 上实测保留显存 27,913,093,120 字节，再加余量 [C16]。我接受这个数作为放行值。它不是在 241 上测的 [N01]。
- **跑的时候要记下：**
  - 241 上实际的峰值保留显存；
  - 这一段的耗时；
  - 开跑和跑完时，卡上别的进程各占多少显存。
  - 负责人要你在第一段跑完后报实测速度，共卡太慢时是否改回严格等卡空，由他定 [C07]。
- **失败时：** OOM 或程序出错，照你的程序记为失败、不封存，然后报告我。重跑由我定，这是工程问题 [N01]。

## 4 答三个问题

1. **142 的两个只读路径：** 已加，见第 1 节。
2. **32 个槽位以外的候选对象：**
   - 现在不开放 `formal_v1/converted` 的直接读取 [N01]。
   - 照 P5 的做法 [C17][C18]：你把 P5 的构建程序扩展成也保留 32 个槽位以外的对象，同一个投影，载入时清空未来帧。
   - 先在替身数据上彩排。正式构建要另有放行件，"构建而非读取"的那一行访问记录由我写 [N01]。
3. **V 门比对的对象：** 同意你的提议：P7 第二段用同一个生产程序、批 128，产出正式的全动作账本（S0、删除、替换）。
   - 它排在任何正幅之前，因为它不只是 V 门的参照，也是主读数要用的账本 [N01]。
   - 它依赖第 2 条的新输入。
   - 动作集怎么定义，照现有 Wayformer 账本里 `history.py` 的候选池 [N01]，以及模块里"逐种子依同一生产者对齐正式 xy30 参照"那一句 [C19]。若你读下来发现两者有不一致，停下来报告我。
   - 第二批交付时，带上第二段的程序和彩排结果。

## 5 之后的顺序

P6 → CPU 预检 → 放行件 B → 第一段（拟合退出后自动起跑）→ 第二批：扩展 P5 的构建、第二段全动作账本 → 零幅 R/V → 正幅 [N01]。

SUPERSEDED-OK ssh_log.py 本线 241 的记录包装；ssh_log_cl447_s15.py 是 CL447 专用变体

```access
READ   | pc  | T5\cl992_wayformer_womd_training_package
WRITE  | pc  | T5\cl992_wayformer_womd_training_package\s3_exec\*
READ   | pc  | T5\cl1020_mtr_resume_release
READ   | pc  | T5\cl1014_wfwomd_p5_and_n0_gates
READ   | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
READ   | pc  | T5\cl471_wayformer_training\remote\ssh142.py
WRITE  | pc  | T5\cl471_wayformer_training\remote\ssh142_log\*
READ   | 142 | /tmp3/thsxw_wf/womd_v1
READ   | 142 | /home/thsxw/wf_train/entry
READ   | 142 | /home/thsxw/cl464/src/UniTraj_dea7c744_worker_patch/unitraj
READ   | 241 | /mnt/evo/thsxw/womd_eval/wf_eval_inputs_cl1014
READ   | 241 | /mnt/evo/thsxw/unitraj_av2_v1
WRITE  | 241 | /mnt/evo/thsxw/womd_eval/wf_p6_cl1020
WRITE  | 241 | /mnt/evo/thsxw/womd_eval/wf_p7_cl1020
```

```claims
C01 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\DELIVERY_CL1020_30_BATCH1_20261212.md | 77e45b5302fd683892aaac8297a2833bd00b5e60da82d48b682086380477ed36
C02 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\p6_s06\emit_142.sh | bf747dc853f4fad9f1669ddb8bbc41d2824b910392cd7faf55e1afd2d64c22d9
C03 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_s06\preflight_241.sh | 5aeaf7e00ea935a99b416a9f1b7ce85e84d82cac139864c8f3865253658eea60
C04 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_s06\place_release_B_OURS_ABSENT_FREE_241.sh | aad642fd64b59f28f7eda2403879af8f1a00796aed26c766be93b6faa4c82703
C05 | sha | T5\cl1020_mtr_resume_release\WALK_EVIDENCE_CL1020_WFWOMD_P6_P7SEG1_S06.md | 722e5f14741fb03e8a763314fd7fb728f9c233285e114135475d30536e0203ef
C06 | sha | T5\cl1020_mtr_resume_release\SUPPLEMENT_CL1020_30B_241GPU1_SHARE_RULING.md | 0adb4d61820361f13de54a47a285667ac7aaa47963d7f4b82be957c2d16cb5c0
C07 | ruling | T5\cl1020_mtr_resume_release\USER_INSTRUCTION_20261212_1554_241GPU1_SHARE.md | 5 | contains "241 GPU1 允许共卡"
C08 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_s06\RELEASE_DRAFT_B_OURS_ABSENT_FREE.json | f17590200c67588214e2fecdacd5759e2b05e5fefc46f5065fa9eb9a1dd6e3b9
C09 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\p6_s06\MANIFEST.json | 56d8bcb47ffbc3497d7bf01e5519d8cd15993c5774a3e7675772b4611b42a122
C10 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p6\make_p6.py | 39536e56e73981b2d29bbcc16a194ea7d5dfd9fe4a43fcece73c027a2f9c4a15
C11 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p6\land.py | 4682de6dca8c8e9438965d0d5f36445db869aefd30b7dbfd6291a40bca2d6f21
C12 | line | T5\cl992_wayformer_womd_training_package\s3_exec\dot_cl992_t1_20261208\DRAFT_womd-s20261006-v1_with_womd_application.json | 1236 | contains "UniTraj_dea7c744_worker_patch/unitraj/configs/config.yaml"
C13 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\STATUS_142_console.txt | 198 | contains "/home/thsxw/wf_train/entry/train_entry.py"
C14 | sha | T5\cl1014_wfwomd_p5_and_n0_gates\RELEASE_CL1014_05_P5_PHASE_B.md | 9974f691d75c1681094850098f91231040de1cc983eaa50c60df520636e00ca4
C15 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_s06\PREFLIGHT_PARAMS_S06.json | 83e32d4f015998821b098fc4bbdf3790c871a9f7553bad36f15071c077c3c9cc
C16 | line | T5\cl807_wayformer_noise_production\final_delivery_20261203\FINAL_EVIDENCE.json | 845 | contains ""peak_reserved_bytes": 27913093120"
C17 | line | T5\cl1014_wfwomd_p5_and_n0_gates\RELEASE_CL1014_05_P5_PHASE_B.md | 32 | contains "futures cleared on load as rehearsed"
C18 | line | T5\cl1014_wfwomd_p5_and_n0_gates\RELEASE_CL1014_05_P5_PHASE_B.md | 76 | contains "/mnt/evo/thsxw/womd_eval/formal_v1/converted"
C19 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_MODULE_WOMD_v0_4_DRAFT.md | 142 | contains "逐种子依同一生产者对齐正式 xy30 参照"
N01 | nocode | coordinator's release conditions, answers and order
```
