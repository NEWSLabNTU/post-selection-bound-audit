# Executor dispatch — WOMD native evaluation inputs and shared actions for NDPNet and DenseTNT

Tier 1 - Selecting different windows, physical actions or coordinate frames would invalidate the paired experiment. The input and adapter builds can be repeated from the registered window identities.
Action: run T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\formal\remote_118.py

Issued 2026-12-03 10:51:32 Taipei. Recipient: the new execution session to which the owner forwards this file. Start with research-core. Forwarding authorizes the two foreground preparation tasks below. This chat owns scientific coordination and reviews the delivery. Return a runnable per-checkpoint prediction command for each model. This dispatch spends no evaluation-truth access and reserves no GPU. [C01][C14][C15][C16][N01]

## Research question and scope

At the same checkpoint, SDC, raw20 anchor and map, how does a change to the physical neighbour roster change the model's own top-ranked trajectory? Can a decision-time rule realize any of the improvement available in hindsight? NDPNet and DenseTNT put this question to two model implementations outside UniTraj. The deliverable here is the input-to-prediction path. Scoring, fitting a policy and inspecting outcomes belong to the later registered analysis. Use the post-checkpoint plan for context. [C01]

## 1. Establish the native input actually readable from 118

Start with a read-only inventory from 118: training GPU/process occupancy, training I/O and available space on the intended output volume, existing task or lab-drive input locations, and ability to open the named window index and native history/map source. Use the existing SSH transport in shell mode with a foreground task script and a new local receipt. The stage mode packages training code and has no use here. Live server facts go into the delivery. CPU and I/O priority on shared hosts go to the ongoing training. Use scoped reads, a small working buffer and idle capacity. Put bulk artifacts on suitable project storage outside training stores. If a preparation operation competes with training, defer that operation and continue independent PC work. [C04][C12][C13][C17][C18][N01]

The CL250 origin is 241, /mnt/evo/thsxw/womd_eval/raw/validation, the 20 shard numbers in the converter. Its public identities are under /mnt/evo/thsxw/womd_eval/formal_v1: stage0/windows.jsonl, EXCLUDED_INPUT_WINDOWS.jsonl, INPUT_SUMMARY.json and cache/WINDOWS.jsonl. Use the accepted index order and physical SDC. The public candidate rows concatenate context and outside to recover the complete CL250 rank order before cutting at K=31. The original split in that file is at 14. Reuse an existing suitable native source or mounted copy if available. The MTR HDF5 has already truncated the actors and transformed the map. [C02][C03][C04][C13][C19]

When a source exists on 241 alone, use the existing project transfer/mount or build the necessary history-only projection from the named source and land it in the task-owned shared location readable from 118. Use the established WOMD input-build accounting for deserialization, including start/end and counts in the established public access record where applicable. CL722 supplies precedent and format; its MTR-specific script and former authorization do not substitute for this build's actual record. Retain raw0–20 history/validity, physical IDs/type, SDC and pose, native static map/topology and applicable signal history through raw20. Derive no input, exclusion or target from future states. A history-only projection may omit future fields or supply the native decoder's inert placeholders at inference. Preserve native map attributes consumed by the models. [C01][C03][C04][C08][C09][C13][N01]

**Deliverable A.** Reconcile the complete identity set by (window/scenario, physical SDC, raw20) on 118 and open the corresponding native payloads there, covering every window, including its entire historical candidate pool and map dependencies. Report the paths, source versions, key-set equality, missing/duplicate keys, per-window ordered-ID agreement and counts. Counts for reconciliation are 5,867 indexed minus 9 registered exclusions = 5,858 retained; 3,247 with outside candidates, 2,611 without, and 96,660 outside IDs summed across windows. A directory listing or matching totals with mismatched members cannot establish coverage. Retain the windows without replacements. Do not filter them by the raw80 training endpoint. [C01][C02][C03][C19]

## 2. Connect one physical action table to both production inference entries

Build or reuse one deterministic, compact per-window representation of the physical action table, shared across models and seeds. A window roster and ordered outside IDs plus deterministic action keys suffice if all ordered rosters can be reconstructed. For n occupied neighbour slots and L outside candidates the counts are one S0, n deletions, n × L replacements and n order controls. Following CL250, deletion compacts the surviving IDs without refill; replacement compacts after removing the specified slot and appends the chosen outside actor; the order control moves the selected original actor to the final occupied position, including the last-slot identity operation. Keep SDC fixed at slot zero. Compare actual ordered IDs entering each encoder, not just unordered membership. Preserve the baseline map and pose for every action. [C01][C02][C03][C05][C06]

| Consumer | Bind the final checkpoint and productive forward path | What would change the scientific comparison |
|---|---|---|
| NDPNet | Read the seed's terminal epoch32.ckpt, load the Lightning model state into build_model, use the history-only graph and target_graph with the explicit roster and training=False, then center_prediction. Return its six refined paths and native scores. Use the raw20 SDC pose to convert from center-local coordinates to the common ledger frame. | Recomputing nearest neighbours after deletion introduces a different actor. Passing the training scene builder a full evaluation future would break the decision-time input construction. [C01][C07][C08][C17] |
| DenseTNT | Read the trained model state from that seed's last.pt with epoch 30 and matching run identity. Use vector_input with the explicit roster and with_train_labels=False, native do_train=False and do_eval=True, model.eval(), one window/action per forward. Keep the six outputs after the native goal selection and their scores. The Waymo decoder already returns world coordinates. | Applying the inverse transform twice changes ADE. Renormalizing the six retained scores changes the meaning of the native outputs. Batch padding from another action can change the comparison. [C01][C09][C10][C11][C18] |

**Deliverable B.** Provide one callable seed-specific ledger command per model. State its working directory, environment, inputs and output path. Each emitted prediction identifies model, seed, terminal checkpoint hash, window/SDC, action key, native mode order, scores, and the selected Top-1. Preserve the six 60-step xy paths in a documented common coordinate frame and units, with the first 30 points directly consumable for the registered comparison. Keep the compact action identity alongside the prediction or as a deterministic join. Report projected output bytes from the actual schema/action count and the destination with space for it. Each seed may begin independently once its final checkpoint and suitable inference capacity are available. GPU 0 and GPU 1 have serial training queues; the end of a first seed does not assign its GPU to inference. [C01][C05][C06][C07][C08][C09][C10][C11][C17][C18][N01]

## Acceptance and handback

Use the two builds themselves as evidence. For A return the full ID reconciliation and actual native-field readback from 118. For B run the real table-to-adapter-to-writer path on one existing representative label-free example for S0, deletion, replacement and reorder, using CPU/available non-training capacity; give the outgoing/incoming and consumed IDs, common-frame trajectories, native top index and the on-disk join. Use an existing training example or the prepared history-only input. If terminal weights are unavailable during preparation, exercise the actual checkpoint loader with a compatible existing rehearsal checkpoint or task-local stand-in and mark its identity distinctly. Report terminal-checkpoint inference as pending until actually observed. Reuse existing accepted evidence wherever the input and code path coincide. Resolve engineering issues within these two deliverables. [C01][C05][C06][C07][C08][C09][C10][C11][N01]

Return the actual paths, hashes, minimal commands, what ran, what remains conditional and which model/seed can proceed independently. If a data dependency genuinely cannot be supplied under the named routes, identify the first affected window/field or inaccessible path and finish whatever adapter work remains independent. The owner will forward the delivery to the coordinator. End this preparation at handback. Full formal ledger production is a subsequent run using the delivered command; leave training processes, seed ordering, checkpoints and both live launchers under their existing owners. [C01][C12][C14][C15][C16][C17][C18][N01]

## Access and source binding

The executor may create the two preparation products, their necessary scripts, and evidence below. Existing model copies are read-only; work on adapter files in the task private roots. Use the access record exception solely to append this build's public metadata per the existing procedure. Source-series lookups on the 118 lab-drive mount and private 118 training roots are scoped to identifying the named inputs, environments, read-only weights and process state. Keep temporary files and caches in the private work area. Use the discipline attached below; if using assistants, apply the same scope and retain the evidence underlying each delivered claim. [C12][C13][C14][C15][C16][N01]

```access
READ | pc | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep
READ | pc | T5\cl250_womd_eval_ledger_forward
READ | pc | T5\cl131_post_seed2_tools\tools\cl131
READ | pc | T5\cl722_mtr_trial_dispatch
READ | pc | T5\cl820_labdrive_loader\exec
READ | pc | T5\cl635_skills_release_active
READ | pc | T5\cl634_replay_case_e2\SKILLS
WRITE | pc | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\post_checkpoint_executor\work
WRITE | pc | T5\cl250_womd_eval_ledger_forward\WOMD_EVAL_TRUTH_ACCESS_LOG.md
RUN | pc | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\formal\remote_118.py
READ | 241 | /mnt/evo/thsxw/womd_eval/raw/validation
READ | 241 | /mnt/evo/thsxw/womd_eval/formal_v1/stage0/windows.jsonl
READ | 241 | /mnt/evo/thsxw/womd_eval/formal_v1/cache/WINDOWS.jsonl
READ | 241 | /mnt/evo/thsxw/womd_eval/formal_v1/EXCLUDED_INPUT_WINDOWS.jsonl
READ | 241 | /mnt/evo/thsxw/womd_eval/formal_v1/INPUT_SUMMARY.json
WRITE | 241 | /home/thsxw/ndpnet_densetnt_evalprep_20261203
READ | 118 | /home/thsxw/labdrive_home
READ | 118 | /home/thsxw/ndpnet_womd_prep_20261202
READ | 118 | /home/thsxw/ndpnet_densetnt_dense_linux_20261202
READ | 118 | /home/thsxw/cl820
READ | 118 | /mnt/renegade
WRITE | 118 | /home/thsxw/ndpnet_densetnt_evalprep_20261203
WRITE | 118 | /mnt/renegade/thsxw/ndpnet_densetnt_evalprep_20261203
WRITE | 118 | /home/thsxw/labdrive_home/ndpnet_densetnt_evalprep_20261203
```

## Attached current check discipline [C16]

**核对纪律 v4（必须遵守）**

核对的价值在于发现问题，不在于让流程继续。

**A 停下的类别。** 下列情形是**派发没有授权的、或意料之外的**时，保存第一次的原始输出，列出具体项，停下报告，不自己绕过。派发明确授权的动作（例如批准的一次启动、批准的真值读取）照派发执行；验收计划里预先写明、本该失败的反例按预期失败，不算停下的理由。验收计划里专门用来触发某个守卫拒绝的反例，其预期拒绝不算停下；执行方自己的操作被拒绝，才算第 6 类。但工具或守卫的拒绝（第 6 类）、看过结果后改判据（第 5 类）、有证据的科学约束违反（第 1 类），无论由哪个测试暴露、无论是否在授权动作之中，一律优先停下。
1. 触及派发写明的科学约束（不读真值、数值与判据不变、登记的计数相等等）。
2. 涉及真值：读取、打开、列出受保护的真值或封存文件。
3. 一次性步骤：读真值、封存、正式预测、推送、删除、无人值守的启动入口；任何做了就不能原样重来的步骤。
4. 远端状态：本任务自己目录之外的写入、正在运行的进程（启动、停止、发信号）、或不可恢复的改动。
5. 看过结果之后，改动已冻结的检查脚本、阈值、容差、预期值或输入。
6. 任何工具、守卫或检查拒绝执行（报错、`unsafe`、`refused`、权限不足、校验失败）。先查清它为什么拒绝，不删目标、不换参数、不缩范围、不换工具或路径去绕过。
7. 检索越出点名范围（见 D）。
8. 已交付文件或绑定文件的摘要与派发不符。
9. 审查方理由与证据矛盾（见 C 第 0 步）。

**拿不准**是否触及上面某一类：停下问。**其他拿不准**：选一个做法，把备选写进记录，继续，并在交付里单列。

**B 核对本身。**
- 核对脚本先定后跑：运行前给出 SHA-256，跑完 SHA 不变。确需修改：另存新文件名，先写原因和比较范围，新旧输出都保留。
- 写出核对范围：实际比较了多少项、哪些项、哪些没比、原始输出路径。
- 只报告核实过的事：“已启动”“已通过”“已完成”“不存在”以当场查过的进程状态、退出码或输出文件为据。
- 核对与审计一律先存成脚本文件再运行，输出写入 `records\`；不用内联代码做要写进报告的核对。为生成脚本本身做的编辑不算核对。
- 每条检查打印观察值与预期值。
- 已交付的文件不原地改，另存新文件名并写明取代关系。
- 不删除、不覆盖：`rm`、`rmdir`、覆盖写、`mv` 覆盖，只对派发点名授权的路径做。本会话新建、尚未交付的工作草稿不在此限。失败后重来用新目录名，旧的原样留着。
- 读真值的步骤一次通过：读取前全部比较代码先在已存结果上跑通；读取中失败就停，不修复、不重跑，由用户裁定是否重读；参照值一律由脚本从原文件读取。
- 一次性步骤只运行派发点名、审查方已审过 SHA 的脚本，开跑前先在替身数据或已存结果上完整跑通一次；执行中出现任何意外，停下，不修复。

**C 每份交付或提问都带的三节。**
- **第 0 步（收到派发时）：**先核对派发旁的 CLAIMS 文件：存在、最后一行是 `RESULT: PASS`、记录的摘要等于你收到的派发的摘要；任何一项不符就停下。然后对派发里审查方的每条理由，指出与之矛盾的文件或观察到的状态。只有能给出具体文件或原始输出的矛盾才停下；意见不构成停下的理由。
- **验收计划**（审查方列了性质时）：每条性质一行，写明检查脚本（路径、SHA-256）、预期值及其来源（管辖文本；或观察输出，只限格式）、一个必须通过的用例和一个只改一个字段、必须失败的用例；第一次运行前记下计划的摘要。可以另加最多三行“未列的性质”，写明它防止什么损失。没要求的测试算你自己的工具，失败不停下工作。
- **前提文件节：**用下一条所列的扫描脚本从本会话记录生成底单（打开、执行、写入过的文件；服务器命令及其 SSH 记录的文件与行范围），逐行标“前提 / 背景 / 工具”。前提行写明支撑交付里第几条陈述（“如果它不同，第 N 条就不成立”）；“应有却不存在”的文件单列，附列目录命令；服务器读数写明观察时间。
- **破坏性命令扫描：**Claude Code 会话用共用扫描脚本（`reviewer_tools\scan_session.py`）输出；Codex 会话用自己的扫描并写明来源，直到共用版本在真实 Codex 记录上核过。原样附上，写明扫描范围；脚本报告的未覆盖项，在前提节里手工补齐或写明为何不需要。

**D 检索范围。** 内容检索（`grep -r`、`find` 加内容匹配、任何递归读文件的工具）和目录遍历（递归列名，即使只列文件名）只对派发点名的文件和目录做；不对任务根目录、别的任务的目录、服务器上本任务目录之外的路径做。默认已点名、不必再问：本任务在本机与服务器上的目录；本会话自己的记录；ssh 包装器自己的日志目录（只为编号列名字，只打开本任务自己的调用）。逐个打开点名的文件不受限。已绑定的程序按其自身设计读取，不在此限，第一次注意到时报告一句即可。交给子代理或工作流的提示原样带上本条。越了范围：立即停下，列出每次越界的命令、范围和输出里出现了什么。

**E 可以自己处理、不必等裁定的工程问题。** 四条同时满足：
1. 不符的一项只判断你自己的工具（自检、冒烟、替身环境、核对脚本能否运行、解析已存原始输出的脚本），不判断交付物、远端状态、真值或已冻结的数值，也不是任何一次性步骤发送之前的检查；
2. 原因由一份只打印原始值的诊断查明；
3. 修正另存新文件：先写原因，比较项一项不减，预期值不动，只再跑一次，新旧输出都保留；修的是解析已存服务器输出的脚本时，只在**同一份已存输出**上重跑，不再向服务器发送；
4. 下一次交付里单列：第一次输出、诊断输出、查明的原因、新旧脚本的 diff。

修正后仍不符，或要改动任何预期值的含义：按 A 第 5 类停下。

**F 在哪里跑。**
- 只读的诊断与探测，在目标服务器上做：只读文件与进程状态，不写、不发信号、不留进程，输出由本机 SSH 记录保存。
- 会启动模仿真实守护、监视、训练入口的替身进程的演练，留在本机。
- 命令行只含本任务自己路径的运行，可以在服务器上做。
- 本机得出的、依赖某条外部命令行为的结论，配一次在服务器上的只读确认。
- 服务器上首条命令是 `nvidia-smi`；不用 sudo；不碰别人的进程。

```claims
C01 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\POST_CHECKPOINT_PLAN_WOMD_20261203.md | 65f76845caff08029ea43f45e3925f99b8f33604c379ba07f8cbbadcde1c49bb
C02 | sha | T5\cl250_womd_eval_ledger_forward\cl667_window_counts\REPORT_CL667_WOMD_WINDOW_COUNTS_20261127.md | 3124ddd3295212262eb0440154497057aac69c328d443f22c63ae45d934fc5b2
C03 | sha | T5\cl250_womd_eval_ledger_forward\window_candidates_cl250.py | 2332f1cc8f44ec627bdd6e6117bf0cff0e8c62622ac09c17471ce7d4c1eb809a
C04 | sha | T5\cl250_womd_eval_ledger_forward\convert_shards_cl250.py | c8a74f2954d0fb950b0958fed2063312a72b48402bacb9fa5841cdc1d1f48e46
C05 | sha | T5\cl131_post_seed2_tools\tools\cl131\semantics.py | ca3bd07a307617417c66ff6d2429ad6d857635db74de5358fd1eba8ea7ee6289
C06 | sha | T5\cl250_womd_eval_ledger_forward\forward_cl250_r3.py | c293f2506615cf7721044a24b84f471290d1d5744ebaa98bbfb07644444e0d21
C07 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\formal\train_womd.py | ac61fa771ced3559a4609f946fe8535cac83a849bf2c90b77c064703759b4576
C08 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\formal\womd_data.py | 1ac2bf8fe2b2daf4ebdf6c8dd1d31c1f9453fc1bd82e4b007e6f6bd9bd854418
C09 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\formal\scenario_to_m2i.py | c6be75c165b4528ee1b4057859c80516c4fce2c5fbf8b846b4a46f2f02bd2355
C10 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\formal\native\modeling\decoder.py | e51830e628c73fac020f81a26636379f6be38b746c68bae4d23f10310c2ba589
C11 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\formal\womd_dense.py | 77f905febf05b0177768947ec8f65589b4f52d4225e3369ca747b424a6abda09
C12 | exec | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\formal\remote_118.py | 86a36f8672395a69fc5e4ede721a59a500e67ac97ccacbcce9fc0a2edd8eb6ba
C13 | sha | T5\cl722_mtr_trial_dispatch\DELIVERY_CL722_SUPPLEMENT_06_WOMD_EVAL_BUILD_20261130.md | 3e4b6d3f7b6a544eb9feea0bbaedf54fb94863521be9db93bb226c16742aa18e
C14 | sha | T5\cl635_skills_release_active\ENVIRONMENT.md | c2475cffab733c9ba83196a95a5bcdb08b846622c8d1f1cc7ceec05ff36d4d7c
C15 | sha | T5\cl634_replay_case_e2\SKILLS\executor-dispatch-writing.md | 73bba6ff356cbe8e65940b0ae4c1fa4f94983142ec71df142a9c546271c6f99a
C16 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C17 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\ndpnet\formal\launch\DELIVERY_NDPNET_S06_S07_STARTUP.md | dca7eee416c102de0bb6670862cbc9c93e20dbb9e9ebd5a60052498f5cd7facb
C18 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\densetnt\seed_20261006\DELIVERY_DENSETNT_118_GPU1_FORMAL_START.md | 28102a02549ef84611d7cca9ad5b045aa05e9abcde9e28794a0f32122bb072c7
C19 | sha | T5\cl250_womd_eval_ledger_forward\prepare_inputs_cl250.py | 9265474637ccda3cdd702de644c0b7108b54938a7cdd481488cc7f194c738da4
N01 | nocode | Owner assignment, reviewer scope and proposed handback for this preparation.
```
