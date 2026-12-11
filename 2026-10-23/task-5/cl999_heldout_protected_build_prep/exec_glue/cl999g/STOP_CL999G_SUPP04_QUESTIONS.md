# CL999G 补充 04（c4ef3f2b）停下问：演练 A 要读的开发集账本与交接物不在 241 的 READ 里；另有两处定义找不到、两处取法请你确认 [C01][C03][C05]

Tier 1 - 判错的代价是照猜测写登记输出，或越出读取范围；恢复途径：本轮只读了 READ 所列文件与 241 上三个许可目录的源码与配置，没有写入口代码与验收计划，没有读任何标签。[N01]
Action: none
写于 2026-12-08 21:28，会话「留出套用连接」。补充 04 [C01]，回执 [C02]；上一份停下说明 [C04]。交给「留出线7b」，抄送统筹。[N01]

## 0 结论

- 补列的定义文件都读了，入口的大部分算法现在有出处（第 3 节）。下面五个问题要你定。问题 1 不定，演练 A 跑不了；问题 2、3 的定义我在已绑文件里找不到；问题 4、5 我有读法，请你确认。[N01]
- 241 上只做了三次只读：W/code_r3 与 glue_rehearsal 的文件名、源码、r2 输入配置和暴露标志的字段名，记录 #6519 至 #6521 [C06][C07][C12]。没有打开任何私有根里的数组，没有读标签。[N01]

## 1 要你定的五件事

1. **演练 A 要读的开发集文件不在本轮 241 的 READ 里。** 派发要求演练 A 以 r2 的开发集替身封存包为输入 [C05]。r2 的输入配置把三个系统的账本指向 `/home/thsxw/cl131/formal_s20261006/ledger` 等三个目录，交接物指向 `/home/thsxw/cl131/cl965_apply_entry/stage1_r2_retry/input/handoff_*.bin` [C06][C07]。本轮 241 的 READ 只有 glue_rehearsal、W/code_r3、W/code_g1 三处 [C08][C09][C10][C11]。入口要回读账本才能算 A-S、H、θ、策略各项与补充分析三项；O3 选择诊断要读交接物。两条路：[N01]
   - (a) 给这几个路径的只读权限（账本与交接物都不含标签）。我推荐这条。[N01]
   - (b) 不给。我在 join_build 里自己合成账本与交接物，演练 A 改用一份完全合成的封存包，不用 r2 的包。这偏离派发第 2 节的写法。[N01]
   - 两条路都一样：v₀/L 替身封存件用合成值，键与 r2 的包一致，不读缓存。r2 的暴露标志全是未知，命中键为空 [C12][C13]，所以 O18 与 Q9 的手算核对我另做一份派生替身包（合成标志与命中键，自带清单摘要），放在演练根里。[N01]
2. **“连通块（150、92、1）”没有定义。** 登记第 1.6 节要求按连通块分层 [C14]，出处 Stage 2 只写了这三个大小 [C15]，全文只有这两处提到连通块 [C16]。我的猜测是车辆 ID 与日期组成的二部图的连通分量，但不敢照猜测写。请给定义：用什么图，在全部 243 个车日上还是在有效日上算，输出时各块怎样标名。[N01]
3. **“该日期是否在 dev 或训练集出现过”找不到对应的封存标志。** Stage 2 按这个二分分层 [C17]，登记第 11.18 节说这张表另表沿用 [C18]。封存的车日标志只有四个：vehicle_seen_dev、vehicle_seen_training、date_seen_dev、same_city_date_seen_training [C12]。其中训练日期一项是同城口径 [C19]。两条路：[N01]
   - (a) 用 date_seen_dev 或 same_city_date_seen_training 合成，表注写明训练一侧是同城口径；[N01]
   - (b) 认定这项不能由封存的标志算出，记 NA 并写原因。不读任何新的元数据。[N01]
4. **请确认策略部分照搬哪些。** 登记写的是“Policy 的 U、其余适用分量、regret、条件均值、分位数及留一范围” [C20]。策略阶段登记第 P7 节列了五个策略的 11 项，另有 R_swap、阳性对照、B* 与 P8 [C21][C22]。a1 封存了 H_cv、H_cv 的 τ = 0 版、G_direct、G_direct 强制出手、P_del 五组参照动作 [C23][C24]。我的读法：[N01]
   - 对这五组动作按摘要载入冻结的 `report.py`，调用它的 `policy`（第 1–8、10 项）、`item9` 与 `b11`；另调用 `rswap`。[N01]
   - 第 9 项的预测分就是封存的窗口分数，冻结代码里两者是同一个值 [C25]。[N01]
   - 不算阳性对照、B* 与 P8。B* 要开发集匹配录制，P8 要各折模型的分数，留出包里都没有。[N01]
   - 带照 `report.py` 原样：期望层取数据里出现的城市 [C26]。登记第 4.2 节给 θ 定的是固定五层 [C27]，两者在留出集上可能不同；θ 的带仍由 `postlabel_analysis` 按五层算，不受这里影响。[N01]
5. **请确认 Stage 2 A13 第 4 点只用于 θ1–θ4。** 那一点写“四个参数各算一套” [C28]。我的读法：分层点值、日中位数、截尾均值、影响最大的 5 日、窗数分布、窗等权均值与正收益份额，只对 θ1–θ4 算，按系统报，另报三个系统的算术平均 [C29]；不扩到十二项新增对比。[N01]

## 2 你定之后我照做的

- 先写验收计划，逐行列出登记第 1.6 节各行、第 4.2 节两类调用、v1.1 第 4 节、补充分析三项 → 函数 → 合成测试，在第一次运行之前记下摘要。之后写代码，再在 join_build 里跑 A、B、C。[N01]

## 3 已经能定的取法（不需要你定，验收计划里会逐条写出处）

- H、W、H^del 照 `report.py` 第 62–64 行，定义照 Stage 2 第 269 行 [C30][C31]。[N01]
- W-N6、W-S 参照：在入选窗上施用策略去门后的动作；某段录制有缺口时，录制内参照整体不可用，依赖它的对比记不可用 [C32]。[N01]
- 补充分析 (a)：抽号照 `donor_draw` 的写法，第一次调用取 20 个号，随机流换成计划写的新序列。直接调用 `donor_draw` 会用 CL240 原来的随机流，所以不直接调用 [C33][C34]。[N01]
- 补充分析 (c)：逐窗调用冻结的 `cl485_core.Seed.add`。供体方向传空数组，因为计划只报 L 与计数。L 的分子分母取删除动作的最小误差一格。这个适配层就是 CL490 冻结记录说的留出站点适配器，要由你在 WALK 里绑定 [C35]。[N01]

```claims
C01 | sha | T5\cl999_heldout_protected_build_prep\SUPPLEMENT_04_CL999G.md | c4ef3f2bc53083c0ebe622b83dc0cd6364836b8f307f134daea62bdd881f5154
C02 | output | T5\cl999_heldout_protected_build_prep\CLAIMS_SUPPLEMENT_04_CL999G_4.txt | regex ^RESULT: PASS$ | exactly 1
C03 | line | T5\cl999_heldout_protected_build_prep\SUPPLEMENT_04_CL999G.md | 38 | contains "不懂的地方停下问，不猜"
C04 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\STOP_CL999G_SUPP04_SCOPE.md | 28352bcbb419301e46d58e55134608459e027680f3f1122d61e46dc97bac4d7b
C05 | line | T5\cl999_heldout_protected_build_prep\DISPATCH_CL999G_LABEL_JOIN_ENTRY_BUILD.md | 27 | contains "以 r2 演练的开发集替身封存包为输入"
C06 | output | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\s04\records\ssh_6521_stdout.txt | regex formal_s2026100[678]/ledger | exactly 12
C07 | output | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\s04\records\ssh_6521_stdout.txt | regex cl965_apply_entry/stage1_r2_retry/input/handoff_ | exactly 6
C08 | line | T5\cl999_heldout_protected_build_prep\SUPPLEMENT_04_CL999G.md | 62 | contains "/home/thsxw/cl999_glue_rehearsal"
C09 | line | T5\cl999_heldout_protected_build_prep\SUPPLEMENT_04_CL999G.md | 63 | contains "/home/thsxw/cl999_ho7b_decision/code_r3"
C10 | line | T5\cl999_heldout_protected_build_prep\SUPPLEMENT_04_CL999G.md | 64 | contains "/home/thsxw/cl999_ho7b_decision/code_g1"
C11 | output | T5\cl999_heldout_protected_build_prep\SUPPLEMENT_04_CL999G.md | regex /home/thsxw/cl131/ | exactly 0
C12 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\s04\records\ssh_6521_stdout.txt | 283 | contains "flag keys ['date_seen_dev', 'day', 'same_city_date_seen_training', 'vehicle_seen_dev', 'vehicle_seen_training']"
C13 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\s04\records\ssh_6521_stdout.txt | 284 | contains "n tight 0 n wide 0"
C14 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 37 | contains "Stage 2 按城市、连通块、日期分层"
C15 | line | T5\cl134_registration_amendment\REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md | 241 | contains "按连通块（150、92、1）"
C16 | output | T5\cl134_registration_amendment\REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md | regex 连通块 | exactly 2
C17 | line | T5\cl134_registration_amendment\REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md | 241 | contains "该日期是否在 dev 或训练集出现过"
C18 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 322 | contains "的描述另表沿用"
C19 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 163 | contains "日期是否见于同城预测器训练"
C20 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 37 | contains "Policy 的 U、其余适用分量、regret、条件均值、分位数及留一范围"
C21 | line | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md | 179 | contains "对 H_cv（调阈值与 τ = 0 两个版本）、G_direct、P_del、强制出手诊断报告"
C22 | line | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md | 198 | contains "## P8. 冻结稿留到本稿的事项"
C23 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\s04\records\ssh_6519_stdout.txt | 576 | contains "'H_cv_tau0': action_fields"
C24 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\s04\records\ssh_6519_stdout.txt | 598 | contains "result['G_direct_forced'] = action_fields"
C25 | line | T5\cl162_policy_pipeline_code\code\cl162\core.py | 585 | contains "pbest[j] = seg[k]"
C26 | line | T5\cl162_policy_pipeline_code\code\cl162\report.py | 73 | contains "exp = self.strata if self.opts.band_strata == 'dev'"
C27 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 103 | contains "`EXPECTED_CITIES` 固定为"
C28 | line | T5\cl134_registration_amendment\REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md | 240 | contains "四个参数各算一套"
C29 | line | T5\cl134_registration_amendment\REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md | 259 | contains "按种子分别报，另报三种子的算术平均"
C30 | line | T5\cl162_policy_pipeline_code\code\cl162\report.py | 62 | contains "self.H[:, :, e] = np.maximum(0.0, D[:, :, a:a + m].max(axis=2))"
C31 | line | T5\cl134_registration_amendment\REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md | 269 | contains "H_w = max(0, max_{a∈A_w} D_w(a))"
C32 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 137 | contains "该匹配对照和依赖它的分配差别记不可用"
C33 | line | T5\cl999_heldout_protected_build_prep\PLAN_HO7B_SUPPLEMENTARY_ANALYSES_v1.md | 42 | contains "这是相对第 12a 项种子序列的改动"
C34 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\s04\records\ssh_6520_stdout.txt | 38 | contains "np.random.SeedSequence([STREAM_PREFIX[0], STREAM_PREFIX[1],"
C35 | line | T5\cl489_push59\staging\push59_2026-11-22\FREEZE_RECORD_PROJECTION_SIGN_v0_10.md | 27 | contains "Site adapters (S1 WOMD hook; S2 held-out amendment"
N01 | nocode | stop note of CL999G supplement 04 round 2: rehearsal-A read scope, two undefined strata, two readings to confirm, what was done
```
