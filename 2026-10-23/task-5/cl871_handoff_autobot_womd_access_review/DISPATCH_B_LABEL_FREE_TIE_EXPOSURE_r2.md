# Local preparation dispatch r2 · CL436 item B · AutoBot WOMD swap-pair exposure
Tier 1 - A wrong count could misdirect the decision before rehearsal A. The three original label-free ledgers support a repeatable count.
Action: none
Prepared for the CL298/CL436 implementer. The owner authorizes local implementation and synthetic fixture execution. Server access requires a later release. CL635 check discipline v4, reviewer gate v5. [C23][N03]

## What to deliver first

Implement the section B design locally under cl436_womd_reader_implementation/s12/records/cl871_b. Deliver count_tie_exposure.py, its digest, the exact invocation for each seed, the input and output path manifest, and the predeclared synthetic acceptance plan with original fixture results. Bind the script [C23] only after the reviewer compares its actual reads, writes and counting code to the r6 design already reviewed. Section B explicitly requires separate approval of the script SHA. No script digest or RUN entry is assigned by this draft. Submit the resulting package to the AutoBot WOMD reviewer for owner disposition before touching the 241 ledgers. [C23][N03]

Step 0. Verify the received document and its adjacent CLAIMS receipt, final line RESULT: PASS and digest equal to received bytes. Read section B in the bound design. For each premise identify contrary source or observation, and preserve any material contradiction for review. Record the local plan digest before the first fixture run. [C23][C39]

## The measurement and its limits

For each registered seed and each original superset window count unordered pairs of distinct swap actions. Authenticate the seed index from the matching CL250 report, then each named shard by its indexed digest. Check seed, window, action identities, stored shapes, finite values and first-argmax Top-1 alignment before counting. Use the unique original S0 and [C23] only the stored winning trajectory of each swap, all 30 × 2 coordinates. Keep the byte representation intact for the first count. Exclude deletion and order-control rows. Count a group of k distinct actions as k(k−1)/2, keeping all comparisons within a single seed and window. [C02][C03][C05][C23][C38]

1. Byte-identical pairs of stored Top-1 trajectories. [C23]
2. Numerically equal pairs over the same coordinates, including differences confined to signed zero. Use exact numeric equality. [C23]
3. Exposed pairs from count 2 whose trajectory differs numerically from that window's S0 Top-1. This third count controls the B-to-A decision. [C23]

For each property state the witness, its governing reason and a single-field violation. Exercise the four design fixtures before any real ledger count: identical swaps distinct from S0, signed-zero variants distinct from S0, identical swaps equal to S0, and a finite one-bit difference changing the value. Demonstrate that byte equality, numerical equality and the S0 exclusion produce their distinct outcomes, and that an incorrectly stored winning-mode index or failed shard authentication prevents a successful count. Return the frozen plan and original outcomes. [C23][C38]

For each seed also report the number of distinct superset windows with a strictly positive third count. Compute it by summing one indicator per window, regardless of the number of exposed pairs in that window. Verify this aggregate against the per-window fixture counts, including several exposed pairs concentrated in one window. Retain the existing three pair counts and the four design cases. Report the fourth figure as a seed total with the other three. [C23][C40]

## Proposed 241 counting phase, pending separate script approval

One CPU process per seed, serial, original ledger [C23] only. For 06 and 07 use the two seed-specific ledgers of phase_b_r3, for 08 use phase_b_s3. Permit [C23] only the pinned index, identity/header and indexed leaf files inside the three named directories. Do not traverse their parent, cache, scenario sources, annotations, either noise wave or any access log. All existing protected-name and sealed-directory restrictions in the CL871 handoff apply. No reader, scoring, model forward, eligibility calculation, GPU allocation or A run. [C02][C03][C05][C23][N03]

Keep each per-window table on 241 in a fresh task-owned directory. Its [C23] only keys are seed and superset_index, its values the three integer pair counts. Standard output contains per-seed totals [C23] only. Coverage, digest checks, completion and exit state go in an administrative receipt. Return aggregates, coverage and receipts to the reviewer; never transfer window rows, IDs, predictions or shards. A nonzero exposure total for any seed goes to the owner before A. Zero establishes absence of this structural class in the examined ledger; distinct trajectories can still yield equal ADE. An exposed pair triggers the CL176 stop [C23] only if both attain a positive maximum. [C05][C23][C31][C32]

The access block describes the local preparation phase of this draft. The separate approval of the exact script will carry the three host inputs and its fresh output root as enforceable access entries. Proposed host output is /home/thsxw/cl436_womd_reader/cl871_b/attempt_01. Report any prior occupancy; use of this path has not been verified on the host. [C23][N03]

```access
READ | pc | T5\cl436_womd_reader_implementation\s12\src\SECTION_12_ITEMS_A_TO_F_r6.md
READ | pc | T5\cl250_womd_eval_ledger_forward\REPORT_CL250_PHASE_B.md
READ | pc | T5\cl250_womd_eval_ledger_forward\REPORT_CL250_SEED3.md
READ | pc | T5\cl430_womd_reader_spec\out\SPEC_WOMD_READER_v0_3.md
CHECK | pc | T5\cl871_handoff_autobot_womd_access_review\DISPATCH_B_LABEL_FREE_TIE_EXPOSURE_r2.md
CHECK | pc | T5\cl871_handoff_autobot_womd_access_review\CLAIMS_DISPATCH_B_LABEL_FREE_TIE_EXPOSURE_r2.txt
WRITE | pc | T5\cl436_womd_reader_implementation\s12\records\cl871_b
FORBID | pc | T5\cl250_womd_eval_ledger_forward\WOMD_EVAL_TRUTH_ACCESS_LOG.md
FORBID | pc | T5\cl149_seed2_usability_gate\DEV_TRUTH_ACCESS_LOG.md
FORBID | 241 | /mnt/evo/thsxw/womd_eval
```

## Governing check discipline [C39]

**核对纪律 v4（必须遵守）**

核对的价值在于发现问题，不在于让流程继续。

[C39] **A 停下的类别。** 下列情形是**派发没有授权的、或意料之外的**时，保存第一次的原始输出，列出具体项，停下报告，不自己绕过。派发明确授权的动作（例如批准的一次启动、批准的真值读取）照派发执行；验收计划里预先写明、本该失败的反例按预期失败，不算停下的理由。验收计划里专门用来触发某个守卫拒绝的反例，其预期拒绝不算停下；执行方自己的操作被拒绝，才算第 6 类。但工具或守卫的拒绝（第 6 类）、看过结果后改判据（第 5 类）、有证据的科学约束违反（第 1 类），无论由哪个测试暴露、无论是否在授权动作之中，一律优先停下。
1. 触及派发写明的科学约束（不读真值、数值与判据不变、登记的计数相等等）。
2. 涉及真值：读取、打开、列出受保护的真值或封存文件。
3. 一次性步骤：读真值、封存、正式预测、推送、删除、无人值守的启动入口；任何做了就不能原样重来的步骤。
4. 远端状态：本任务自己目录之外的写入、正在运行的进程（启动、停止、发信号）、或不可恢复的改动。
[C39] 5. 看过结果之后[C39]，改动已冻结的检查脚本、阈值、容差、预期值或输入。
6. 任何工具、守卫或检查拒绝执行（报错、`unsafe`、`refused`、权限不足、校验失败）。先查清它为什么拒绝，不删目标、不换参数、不缩范围、不换工具或路径去绕过。
7. 检索越出点名范围（见 D）。
8. 已交付文件或绑定文件的摘要与派发不符。
9. 审查方理由与证据矛盾（见 C 第 0 步）。

**拿不准**是否触及上面某一类：停下问。**其他拿不准**：选一个做法，把备选写进记录，继续，并在交付里单列。

**B 核对本身。**
- 核对脚本先定后跑：运行前给出 SHA-256，跑完 SHA 不变。确需修改：另存新文件名，先写原因和比较范围，新旧输出都保留。
- 写出核对范围：实际比较了多少项、哪些项、哪些没比、原始输出路径。
- 只报告核实过的事：“已启动”“已通过”“已完成”“不存在”以当场查过的进程状态、退出码或输出文件为据。
[C39] - 核对与审计一律先存成脚本文件再运行，输出写入 `records\`；不用内联代码做要写进报告的核对。为生成脚本本身做的编辑不算核对。
[C39] - 每条检查打印观察值与预期值。
- 已交付的文件不原地改，另存新文件名并写明取代关系。
- 不删除、不覆盖：`rm`、`rmdir`、覆盖写、`mv` 覆盖，只对派发点名授权的路径做。本会话新建、尚未交付的工作草稿不在此限。失败后重来用新目录名，旧的原样留着。
- 读真值的步骤一次通过：读取前全部比较代码先在已存结果上跑通；读取中失败就停，不修复、不重跑，由用户裁定是否重读；参照值一律由脚本从原文件读取。
- 一次性步骤只运行派发点名、审查方已审过 SHA 的脚本，开跑前先在替身数据或已存结果上完整跑通一次；执行中出现任何意外，停下，不修复。

**C 每份交付或提问都带的三节。**
[C39] - **第 0 步（收到派发时）：**先核对派发旁的 CLAIMS 文件：存在、最后一行是 `RESULT: PASS`、记录的摘要等于你收到的派发的摘要；任何一项不符就停下。然后对派发里审查方的每条理由，指出与之矛盾的文件或观察到的状态。只有能给出具体文件或原始输出的矛盾才停下；意见不构成停下的理由。
[C39] - **验收计划**（审查方列了性质时）：每条性质一行，写明检查脚本（路径、SHA-256）、预期值及其来源（管辖文本；或观察输出，只限格式）、一个必须通过的用例和一个只改一个字段、必须失败的用例；第一次运行前记下计划的摘要。可以另加最多三行“未列的性质”，写明它防止什么损失。没要求的测试算你自己的工具，失败不停下工作。
- **前提文件节：**用下一条所列的扫描脚本从本会话记录生成底单（打开、执行、写入过的文件；服务器命令及其 SSH 记录的文件与行范围），逐行标“前提 / 背景 / 工具”。前提行写明支撑交付里第几条陈述（“如果它不同，第 N 条就不成立”）；“应有却不存在”的文件单列，附列目录命令；服务器读数写明观察时间。
[C39] - **破坏性命令扫描：**Claude Code 会话用共用扫描脚本（`reviewer_tools\scan_session.py`）输出；Codex 会话用自己的扫描并写明来源，直到共用版本在真实 Codex 记录上核过。原样附上，写明扫描范围；脚本报告的未覆盖项，在前提节里手工补齐或写明为何不需要。

**D 检索范围。** 内容检索（`grep -r`、`find` 加内容匹配、任何递归读文件的工具）和目录遍历（递归列名，即使只列文件名）只对派发点名的文件和目录做；不对任务根目录、别的任务的目录、服务器上本任务目录之外的路径做。默认已点名、不必再问：本任务在本机与服务器上的目录；本会话自己的记录；ssh 包装器自己的日志目录（只为编号列名字，只打开本任务自己的调用）。逐个打开点名的文件不受限。已绑定的程序按其自身设计读取，不在此限，第一次注意到时报告一句即可。交给子代理或工作流的提示原样带上本条。越了范围：立即停下，列出每次越界的命令、范围和输出里出现了什么。

**E 可以自己处理、不必等裁定的工程问题。** 四条同时满足：
1. 不符的一项只判断你自己的工具（自检、冒烟、替身环境、核对脚本能否运行、解析已存原始输出的脚本），不判断交付物、远端状态、真值或已冻结的数值，也不是任何一次性步骤发送之前的检查；
2. 原因由一份只打印原始值的诊断查明；
[C39] 3. 修正另存新文件[C39]：先写原因，比较项一项不减，预期值不动，只再跑一次，新旧输出都保留；修的是解析已存服务器输出的脚本时，只在**同一份已存输出**上重跑，不再向服务器发送；
4. 下一次交付里单列：第一次输出、诊断输出、查明的原因、新旧脚本的 diff。

[C39] 修正后仍不符，或要改动任何预期值的含义：按 A 第 5 类停下。

**F 在哪里跑。**
- 只读的诊断与探测，在目标服务器上做：只读文件与进程状态，不写、不发信号、不留进程，输出由本机 SSH 记录保存。
- 会启动模仿真实守护、监视、训练入口的替身进程的演练，留在本机。
- 命令行只含本任务自己路径的运行，可以在服务器上做。
- 本机得出的、依赖某条外部命令行为的结论，配一次在服务器上的只读确认。
- 服务器上首条命令是 `nvidia-smi`；不用 sudo；不碰别人的进程。

```claims
C40 | sha | cl873_keyan2_gate_autobot_womd_r2/GATE_CL873_AUTOBOT_WOMD_R2_AND_B_DRAFT.md | b8cafe70d22233a25b6905b0b95265a0057c08f66efece67789bbfbb8114a56c
C02 | sha | T5\cl250_womd_eval_ledger_forward\REPORT_CL250_PHASE_B.md | 2f6c753a09625a085ff405bc6173f2cc6ed1142136ac9703791b1bf4d9d1f958
C03 | sha | T5\cl250_womd_eval_ledger_forward\REPORT_CL250_SEED3.md | b7226958c4ff6e08f40595b324c80a7ca354df6075c5206e5215149417a40ec8
C05 | sha | T5\cl430_womd_reader_spec\out\SPEC_WOMD_READER_v0_3.md | 6c92681d478f87df574c718c68883c38b176be617af53fe08ccdb86e640e6c12
C23 | sha | cl436_womd_reader_implementation/s12/src/SECTION_12_ITEMS_A_TO_F_r6.md | c926c1a0f6394b2c6b5cde5857619f2a7e365f92be1ce87c1a8ce45f96535a8f
C31 | line | cl436_womd_reader_implementation/s12/stage/dev33/womdr/wrappers.py | 331 | contains "flat == flat.max()"
C32 | line | cl436_womd_reader_implementation/s12/stage/dev33/womdr/wrappers.py | 422 | contains "cl176_positive_tie"
C38 | line | cl436_womd_reader_implementation/s12/stage/dev33/womdr/preflight.py | 131 | contains "np.argmax"
C39 | sha | cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
N03 | nocode | Owner authorized dispatch after local checks. Host counting needs the reviewed script and separate authorization.
```
