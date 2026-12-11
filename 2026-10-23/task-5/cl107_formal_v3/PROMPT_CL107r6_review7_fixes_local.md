# CL107 r6：按定向复审 v7 修正预跑和启动核对（只做本地工作）

工作目录：`D:\Codex\2026-10-23\task-5\cl107_formal_v3\`。
复审原文：`cl108_cross_review\cross_review_07\response.md`，SHA `77a30ecd72c4672f4a618f4bb27518dc9228cc920713f462a05b59cbdf370ed1`。开工前先核这个 SHA。
规则：
- 不连服务器；
- rev10 和 `cl104_repack\`、`cl98_server_test_d0_tools\` 下的文件都只读；
- 改动前先整目录备份，当前清单是 `76f06f22…`；
- **本轮不碰评估侧登记草稿**，那部分另行裁定。

## 必改
1. **P3 残留（v7 R2，BLOCKER）：采样要覆盖计时区间**，改 `job_prerun.py`。
   - 每次采样记下 `time.monotonic()` 的开始和结束时刻。计时区间 `[t0, t1]` 也用 monotonic，取自 `loader_pass` 实际计时的起点和终点，传给 `record()`。
   - 有效计数只算结束时刻 ≤ t1 的完整采样。在 `join()` 期间才完成的采样不算，并单独计入 `late`。
   - `valid` 必须同时满足下面几条（规则同时写进 docstring 和 `PRERUN_REQUEST_DRAFT.md`）：
     - 原有条件仍然成立：没有异常，`alive_at_stop`，`incomplete == 0`；
     - 区间内的有效计数 ≥ `max(3, floor((t1 − t0) / interval) − 1)`；
     - 第一个有效采样在 `t0 + 2 × interval` 之内开始；
     - 最后一个有效采样在 `t1 − 2 × interval` 之后结束；
     - 相邻两个有效采样之间的最大间隔 ≤ `3 × interval`；
     - 采样器的启动时刻 ≤ t0，并记录 `t_start_sampler`。
   - 补测试：
     - 复审给的反例：区间内 8 次，第 9 次在 join 时才完成 → `inconclusive`；
     - 中间缺口过大 → `inconclusive`；
     - 首次采样太晚 → `inconclusive`；
     - 覆盖正常 → 判定与原规则一致。
2. **C1 残留（v7 R3，MAJOR）：读取顺序的设置从「只记录」改成「要判定」**。身份核对通过后，只有 `loader_record` 同时满足以下条件，才把结果写成 `identity_passed`：
   - `train_shuffle is False`；
   - sampler 类名为 `SequentialSampler`；
   - batch_sampler 类名为 `BatchSampler`；
   - `in_order` 为 `True`，或者为 `None` 且 torch 版本低于引入该参数的版本（写明依据）；
   - 没有 `worker_init_fn`。
   任一条不满足，状态写成 `loader_order_unverified`，不得写成 `identity_passed`。补两项测试：`in_order=False` 时，以及 sampler 类名不符时，状态都不得是 `identity_passed`。
3. **P2 残留（v7 R4，MAJOR）：保证启动核对用到的都是同一次预跑的结果**。
   - `job_prerun.py` 写出的 `identity.json` 和 workers 判定文件，都要带上 `job_sha256`（即 job.json 的 SHA）、`config_sha256`、`prerun_code_sha256`（job_prerun.py 自身的 SHA）和 `run_id`；判定文件里还要带 `identity_sha256`。
   - `check_launch_vs_prerun.py` 要核对以下几条：
     - 判定文件、identity、config、job 四者互相引用的 SHA 一致；
     - `prerun_code_sha256` 等于预跑 stdin 绑定的那份 `job_prerun.py` 的 SHA（作为参数传入）；
     - 启动侧那两项冻结字段**必须**是 `MADE_AT_START_FROM_THE_FILE_LISTS`，即使它们与预跑侧相同也要单独检查。
   - 补测试：判定来自另一次预跑（job SHA 不同）→ 失败；启动侧冻结字段不是标记 → 失败。
4. **P1 措辞（MINOR）**：`job_prerun.py:369` 的说明和 `PRERUN_REQUEST_DRAFT.md:118` 中的「torch RNG only」，改成 v7 R3 给出的表述，意思是：在已审的应用层构造器里没有发现 NumPy 随机调用；第三方构造器的内部没有完全审计；预跑省略了模型构建。`SOURCE_AUDIT_C1_P1.md` 里说状态哈希不同「就说明」由省略模型构建造成的那句话，改为「需要进一步诊断」，并注明 `apply_gpu_allocator_limit` 也在这条前序路径上。
5. 重新生成预跑 stdin（`set_prerun_sha.py`），并更新申请 v3 和 `PRERUN_REQUEST_DRAFT.md` 中受影响的 SHA 和规则描述。

## 测试
- 只新增上面点名的测试；
- 原有 24 项全部重跑。

## 交回
- 新的 `FINAL_SHA_CL107.txt` 及其 SHA；
- 本轮 diff；
- 新的预跑启动 stdin；
- 测试输出的末尾几行；
- 按 v7 条目（P3 残留、C1 残留、P2 残留和冻结标记、P1 措辞）逐条说明改了哪个文件的哪几行。

不申请启动。如果修复需要改 rev10、改 `run_formal_v3.py` 的检查逻辑，或改评估侧草稿，就停下报告。
