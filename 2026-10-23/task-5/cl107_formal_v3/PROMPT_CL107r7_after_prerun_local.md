# CL107 r7：预跑后的三件事（只做本地）

工作目录 `D:\Codex\2026-10-23\task-5\cl107_formal_v3\`。
- 开工前先核两项：当前清单 `FINAL_SHA_CL107.txt` 应为 `6ec02f8e…`；预跑读取报告 `STATUS_READ_01_REPORT_PRERUN.md` 应为 `c3df356b…`。
- 改动前整目录备份。
- 不连服务器；rev10、`cl104_repack\`、`cl98_server_test_d0_tools\` 只读。
- 第一次预跑（`task_CL107_prerun_s01`）的部署目录和证据只读，不改。

## A. 修正 PSS 计数规则，准备第二次预跑
背景：第一次预跑的身份核对通过，但 workers 2 的 PSS 记录被判无效，原因只有一个：区间内采到 123 次，规则要求 124 次。采样循环是「采一次 + 等 1 s」，实际间隔约 1.02–1.03 s，所以 `floor((t1−t0)/interval) − 1` 在长区间上系统性偏严。复审 v7 R2 已指出这一点。同一份记录里的覆盖条件全部满足：最大间隔 1.031 s，首次采样在 t0 前 20 µs 开始，末次采样在 t1 前 0.33 s 结束，没有 late，也没有 incomplete。

1. `job_prerun.py` 的 `record()`：**删掉按区间长度推算的计数门槛**，只保留 `in_interval ≥ 3`。覆盖改由下面这些已有条件保证：首次采样不晚于 t0 + 2×interval、末次采样不早于 t1 − 2×interval、最大间隔 ≤ 3×interval、没有 late 计入、`incomplete == 0`、没有异常、`alive_at_stop`、`t_start_sampler ≤ t0`。`expected_min_samples` 字段改名为 `min_samples`，固定为 3。规则同步写进 docstring、`PRERUN_REQUEST_DRAFT.md` 和申请 v3。其他判定逻辑一律不改。
2. 第二次预跑使用新的部署目录 `task_CL107_prerun_s02`、新的写入域 `task_CL107_prerun_s02` 和新的锁名，不复用 s01 的任何东西。身份核对和两次吞吐测量全部重跑，顺序和参数都与 s01 相同。由 `set_prerun_sha.py` 生成新的启动 stdin 和状态读取 stdin。
3. 测试：
   - 用 s01 中 workers 2 的真实 PSS 记录参数构造时间线（123 次、最大间隔 1.031 s、首末端点如上）→ 判为 valid；
   - 最大间隔 3.5 s → invalid；
   - 区间内只有 2 次 → invalid；
   - 原有 32 项全部重跑。
   - 原来测「计数不足」的那一项，按新规则改写断言，并在报告里写明改了哪几行、为什么改。

## B. 把第 ③ 环写入等价补充，做成可签字版
1. 第 ③ 环的依据是 s01 预跑的身份结果：
   - `identity.json` `c118f8a7f227ff50d77df0ef09add1564ad649a2b233919d1704cd1603499885`，state 为 `identity_passed`，705,832 行，0 处不一致；
   - 新 manifest 为 `3ffda6be…`（写全 SHA），旧 manifest 为 `a5a28b88…`；
   - `loader_record` 五项判定全部通过（SequentialSampler、BatchSampler、`in_order` 为 True、`train_shuffle` 为 False、`worker_init_fn` 为 None，torch 2.11.0+cu128）；
   - 证据路径：`evidence\prerun_status\read_01\attempt_01\files\`，并附 terminal `3cab5f39…`。

   写明范围：这一环只证明「v3 配置下、rev10 读取路径构建的数据集索引序列」与旧运行一致，预跑没有重新哈希 H5，文件字节由正式入口核对，而且预跑省略了模型构建。不要夸大。第二次预跑会再核一遍身份；如果两次结果不同，必须停下。
2. 生成 `FREEZE_EQUIVALENCE_ADDENDUM_v1_FOR_SIGNATURE.md`：
   - 按复审 v7 R6，把开头「草稿/不构成认可」的语句和 §6 的签字段落统一成一份正式文本；
   - 等价表的内容逐字取自 `EQUIVALENCE_TABLE`，并写上它的 SHA；
   - 签字栏写：签字人、日期时间、签字原文（留空，由用户填写）；
   - 不改草稿 v0。
3. 在报告中写明：签字后需要回填 20 个根 basis 的 SHA，并重跑 `make_roots_v3.py`、`make_run_formal_v3.py` 和 `make_config_diff_v3.py`。本轮不回填。

## C. 评估侧登记改为绑定冻结协议 V1_2
冻结协议：`D:\Codex\NewsLab RTX5090\冻结实验协议与数据边界\EXPERIMENT_PROTOCOL_AND_DATA_BOUNDARY_V1_2.md`，SHA `9e69eb484969e2f9bf224880da41befdcbb4d35f8c71eeacc8a0110b504c9583`。先核这个 SHA，再核它是否列在同目录的 `FROZEN_SHA256SUMS_V1_2.txt` 中；任何一项不一致就停下。

在 `EVAL_SIDE_REGISTRATION_ADDENDUM_v0_DRAFT.md` 的基础上生成 `EVAL_SIDE_REGISTRATION_ADDENDUM_v1_DRAFT.md`：
1. **(a)**
   - 引用 V1_2 的以下内容（写明节号和行号，并原样摘录）：
     - §5.1 第 204–207 行：J 是 ego Top-1 ADE（前 3 s），`D_w(a)=J_w(S0)−J_w(a)`，`H_w=max(0,max_{a∈A_all}D_w(a))`；
     - §4.2 的 `A_all`，以及第 175 行「未穷举不得称 exact oracle」；
     - §5.1 第 211 行的结构零和 NA 规则；
     - §5.3 的层级聚合。
   - 定义 `L_w = max(0, max_{a∈A_all} −D_w(a))`，与 H_w 用同一个 `A_all`、同一个 J、同一组窗口；聚合方式、结构零与 NA 规则完全同 H。
   - 复审 V1 的 Minimal wording 保留，但用这里的定义替换其中的 `ℓ_w` 和 `A_w ∪ {abstain}` 写法，并说明两者等价：含弃权时最大值 ≥ 0，所以等价于 `max(0, ·)`。
   - 相关系数：Spearman，ties 用 midrank，零方差记 NA；失败或缺失的评估不当作 0。
   - 组合：与修订稿 V0_1 §2 的模型集合一致。若某个模型没有运行，就照实写，不为凑数临时加实验（这条规则来自 `RESEARCH_CLAIM_FRAMEWORK_v1.md` 第 5 节）。
2. **(c)** 绑定 V1_2 第 237–243 行的原文：5 折，按 vehicle-day 分组；每个城市层内按 `SHA256("selector-fold-v1|"+vehicle_day)` 升序轮流分配到折 0–4；折隔离覆盖辅助网络、normalizer、特征选择、校准和阈值。复审 V3 的 Minimal wording 保留。另写一份验证计划：生成折之后先断言组之间不相交、留出的那一天没有泄漏，并且折分配不看任何标签就生成、写定哈希。
3. 文件头写：依据用户裁定 `bba0e635…`；绑定 V1_2 `9e69eb48…`；状态为「待用户确认后冻结（在正式训练启动前）」。
4. 如果发现 v0.70 与 V1_2 在上述任何一点上有冲突，就停下报告，不要自行取舍。

## 交回
- 新清单 `FINAL_SHA_CL107.txt` 及其 SHA
- 本轮 diff
- s02 的启动 stdin 和状态读取 stdin
- 测试输出末尾几行
- B、C 两份新文件的 SHA 和全文
- 第 ③ 环的那段原文

不申请启动。
