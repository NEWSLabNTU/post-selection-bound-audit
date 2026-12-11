# CL788 Wayformer 账本 B 阶段准备包：绑定真实生产者、真实输入上的演练计划、WALK 与 EVIDENCE（本轮不运行真实前向，不读标签）

Tier 1 - 写错的代价是 B 阶段放行建在不完整的准备上，多一轮；本轮不产生任何不可重做的东西。真实输入上的演练与全量账本前向（Tier 2）在本包过关后另行放行。
Action: read-only
写于 2026-11-30 09:58，CL779 审查会话（skills 发布 `T5\cl635_skills_release_active`）。收件：CL471 训练执行方，即交付 `REPORT_CL787_STAGE_A_20261130.md` 的会话 [C01]。A 阶段已过关 [C02]。核对纪律 v4 照附 [C03]。

## 0 这一轮做什么

把 A 阶段的代码接到真实生产者上，写出 B 阶段每一步要跑的脚本（带 SHA-256），交回放行所需的 WALK 与 EVIDENCE 草稿。本轮可以读代码、读文本记录、在本机或服务器上用替身跑测试；不在三颗真实检查点上前向，不打开开发 H5 的内容，不读标签。读取范围照 CL784 派发第 1 节与其补充 01 [C04][C05]。

## 1 科学约束

1. 不读任何标签。开发 H5 内含中心真值；本轮不打开它。B 阶段从它建缓存时只能经白名单投影历史字段（同 `cache_build.py` 的白名单做法），这一步按“构建，非读取”记入开发集访问日志；本轮只写出这一步的脚本与记账做法，不执行。
2. 不在任何真实检查点上前向；不影响 142 上 20261008 的训练（中位步时升高超过 10% 即停或降负载 [C06]）。
3. 不改登记文本、不改已冻结原件；新代码在你的任务目录。
4. 不懂就停下问。

## 2 要交回的（性质；检查与脚本由你定）

1. **真实生产者的绑定。** 142 上 UniTraj 中 Wayformer 的构造器、配置文件与依赖：路径与 SHA-256，A 阶段适配器改为加载它们；20261006、20261007 的末轮检查点按 RUN_LINEAGE 记录的摘要绑定 [C07][C08]，20261008 在训完后同法绑定，适配器加载时重算文件摘要。
2. **真实缓存生产器。** 从开发 H5（241 上，路径与摘要见 CL447 补充 14 的记录）经白名单投影历史字段，按登记的窗口名单与锚点建 31 槽缓存；缓存头绑定 H5 摘要、窗口名单、白名单与代码摘要。写明它在哪台机器跑、缓存怎样到 GPU 所在主机（只搬无标签的缓存，不搬 H5）。
3. **标签前验收在真实输入上的跑法**（计划第 327 行 [C09]）：H5 身份、同锚点、无标签 S0 与动作身份、压紧与置换、K=31 逐窗计数与数据依赖常数、确定性测速名单的摘要（在任何账本前向之前锁定）。每项写脚本与它产出的回执。
4. **装批比较的判定路径。** 修订 03 r10 第 1 节第 3 条：坐标差超过 0.1 mm 要在冻结前调查，超过 1 mm 时该比较在查明原因前不进科学解读；第 5A 节第 2 条：这些在访问前判定完 [C10]。A 阶段代码只接受 ready。补一条路径：访问入口接受一份按摘要绑定的判定记录（由审查方写、负责人定），记录说明该比较进还是不进科学解读；入口本身不替人判定。
5. **规模与时间。** 每颗种子约 256 万个动作、两份账本：写出正式（批 128）与证书（批 1）前向在哪张卡、多少并发、预计用时（以 CL722 Phase C 的单样本吞吐为参照，注明是估计）、磁盘占用与断点续跑方式。
6. **演练计划。** 在真实输入上的一个事先固定的小子集（窗口名单与摘要写进计划）按真实顺序走一遍：缓存 → 验收 → 正式账本 → 证书账本 → 装批比较；全程无标签。只写计划与脚本，本轮不跑。
7. **WALK 与 EVIDENCE 草稿。** 照 pre-launch-gate 的两份文件格式：WALK 逐步写真实运行的父子进程与次序、每步留下的状态、只在那一刻存在的证据；EVIDENCE 列每条性质的证据文件与检查脚本。

## 3 交付

你的任务目录下：代码与 SHA-256 清单、脚本、验收计划（摘要在首次运行前记下）、替身测试原始输出、`WALK_CL788_DRAFT.md`、`EVIDENCE_CL788_DRAFT.md`、`REPORT_CL788_STAGE_B_PREP_<日期>.md`，都过提交检查 [C03]。

```claims
C01 | sha | T5\cl471_wayformer_training\REPORT_CL787_STAGE_A_20261130.md | 03e6c3da5b5cc5f2404ba5bf27add5a179ea7397ff7651f0cab0c47adf033b3a
C02 | sha | T5\cl788_wayformer_ledger_stage_b\GATE_CL787_STAGE_A_r3.md | bfddd7aac70a61774126a5d9dd4f831bc99abee4a5b457c282837a69637f802b
C03 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C04 | sha | T5\cl784_wayformer_ledger_walk\DISPATCH_CL784_WAYFORMER_LEDGER_READONLY_WALK_r2.md | 968bd994bd83f4690783ed7b8625d0dc9c9ba5898daafe7539da4798c026490f
C05 | sha | T5\cl784_wayformer_ledger_walk\GATE_AND_SUPPLEMENT_01_CL784.md | cd1564a50c05fb79e31f14582f69a7d336089e2c0275b42a7a34c212673f9039
C06 | line | T5\cl722_mtr_trial_dispatch\DISPATCH_CL722_SUPPLEMENT_06_MTR_INPUT_BUILDS.md | 20 | contains "rises by more than 10% over the preceding window"
C07 | line | T5\cl471_wayformer_training\remote\ssh142_log\0165_10.2.15.142\stdout.txt | 3 | contains "aee1b31ce302ddc9c10437ce6e2028226b23d8bddcd9ef9f66db9e3504f3056f"
C08 | line | T5\cl471_wayformer_training\remote\ssh142_log\0165_10.2.15.142\stdout.txt | 6 | contains "1ed3f76a4214269f7747a1ed8fc7f471424283b3fe13979ca42d585a2f3cd98f"
C09 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 327 | contains "逐种子使用固定末 epoch"
C10 | sha | T5\cl779_wayformer_amendment_03_packing\AMENDMENT_03_WAYFORMER_NUPLAN_v1_0_DRAFT_r10.md | 6dd9cd9f6bf709eb7411301db7fde4d92d42d2dcf8dc5e0c465da15dfd3cf301
```
