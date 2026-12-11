# CL999G 第 0 步交回并停下：规格第 8 条各项在 a1 封存包里都有对应；但登记第 1.6 节有三行要用的锚点自车速度 v₀ 与数值 L 没有封存，按派发第 4 节停下，没有补算，没有写入口代码 [C01][C10][C11][C12][C13]

Tier 1 - 判错的代价是接标签入口建在缺项的封存包上，或把缺项当成可以事后补算；恢复途径：本步只读代码与文件，没有读任何标签，没有写 241，没有写入口代码，没有跑演练。[N01]
Action: none
写于 2026-12-08 17:53，会话「留出套用连接」。派发 [C01]，回执 [C02]。交给「留出线7b」，抄送统筹。[N01]

## 0 结论

- 派发第 4 节：第 0 步发现缺项就停下 [C03]。这里有缺项：登记第 1.6 节的 O8、B1 及 O17、B3 三行要用 v₀ 或数值 L，这两个量 a1 都没有封存（第 4 节）。所以我停在第 0 步。入口代码、验收计划和 A、B、C 三组演练都没有开始。[N01]
- 规格第 8 条所列各项，a1 封存包里都有对应。其中各臂损失所需的动作轨迹不在包内文件里，要按封存的账本摘要回读账本（第 3 节）。[N01]
- 读取器：已绑代码里没有能读留出标签的读取器（第 1 节）。访问记录：我能读到的登记、补充与批准文件都没有规定位置和格式（第 2 节）。这两项都要「留出线7b」定。[N01]

## 1 留出 H5 的未来轨迹与掩码字段、读取器

- 字段名：`center_gt_trajs` 与 `center_gt_trajs_mask`。已绑的 `cl131/common.py` 把这两个字段列为仅有的真值字段 [C04][C05]。[N01]
- H5 结构，只看代码：每个窗一个组，用 `center_objects_id` 与 `scenario_id` 识别。`center_gt_trajs_mask` 是一维数组，前 30 位就是评分帧，受保护构建的核对器正是这样取 30 位、逐位比对源资格 [C06][C07][C08]。[N01]
- H5 本体：CL999C 在 241 生产根写出的 `0.h5`，两遍相同 [C09]。本派发没有给 241 构建根的读权限，我没有列出或打开它。[N01]
- 读取器：没有可用的。规格写的开发集读取器 `H5Truth` 在 `scoring.py`，不在 a1 的代码根里。已绑的 `cl131/common.py` 中 `check_split` 只放行 synthetic、train 和带解锁的 dev，其余一律拒 [C10]。规格第 6 节第 2 项要求留出用明确的 7b 入口，不能改名为别的切分，也不能用 dev 解锁 [C14]。所以留出读取器要新写；它怎样核 7b 授权，需要「留出线7b」定。[N01]

## 2 访问记录写在哪里、按什么格式

- 冻结登记 v1.0 只要求 7b 绑定无标签套用入口的“日志边界” [C15]；第 11.14 项列 7b 凭据，其中没有接标签访问记录的位置与格式 [C16]。[N01]
- v1.1 位移补充只说合并位列入套用入口的日志边界 [C17]。[N01]
- 7b 批准草稿 v3 [C18] 与签署版 [C19] 里都没有“访问”“日志”的条款 [C20]。[N01]
- 规格第 7 节写的期刊是开发集真值访问日志，在 `cl149_seed2_usability_gate` 下 [C21]。按常设约束我没有打开它。留出接标签是否记在那里、用哪些字段，文件里没有写，需要「留出线7b」绑定。[N01]

## 3 规格第 8 条各项在 a1 封存包里的对应

依据：驱动把每个系统的 `actions`、`bindings`、`action_identity` 写进 `system_<系统>.npz` [C22][C23]，公共部分写进 `common.npz` [C24]。各字段的生成见 `actions.py` 的私有字典 [C25]。a1 的私有根文件只算过摘要，本步没有打开。[N01]

| 规格第 8 条的项 | a1 封存包里的对应 | 证据 |
|---|---|---|
| 有序键 | `common.npz` 的 keys | [C24] |
| 资格与覆盖 | `common.npz` 的 eligibility：安全键摘要、受保护回执的覆盖与决策覆盖 | [C24][C26] |
| 跨系统身份证据 | 各系统的 action_identity；驱动逐系统核分组与动作身份相等，不等即拒 | [C22][C27] |
| 原生与修正后的预测及动作身份、登记损失所需字段 | actions 里各臂的输出轨迹：S0、C_med、N6、N6_1se、M1、M2、S；动作身份在 action_identity 与 bindings.ledger | [C25][C22] |
| 各臂门分与动作 | N6、M2、S 的 score 与 acted；N6_1se 的 acted；参照在 references | [C25][C28] |
| P_diff 分数与切点、归格 | P_diff；cells 含 cuts、quintile、L_band、counts、unavailable、status | [C25][C29] |
| 两个 W 池、名额、缺口、选择与去门动作 | W_N6、W_S 含 pool、系统级与录制内的 requested、available、shortfall、selected；N6 的 ungated_step、S 的 ungated_row | [C25][C30] |
| A-S 的门与菜单 | A_S 的 acted 与 menus | [C25] |
| 各系统 M2 映射与摘要 | M2 的 mapping、map_sha256、counts；落盘前再核一次映射摘要 | [C25][C31] |
| 登记的诊断计数 | n6_pool_counts 四类、s_nonfinite、calibration_fallback、M2 counts | [C25][C32] |
| 各车日暴露标志与两档历史命中键 | `common.npz` 的 exposure：daily_flags 含四个指标，另有 tight_hit_keys、wide_hit_keys | [C24][C33] |
| 区分未定义与不可用 | N6-1se 未定义时为空；匹配有缺口时 selected 为空；cells 带 status | [C25][C30][C29] |
| 绑定输入、版本、摘要与封存时间 | bindings（账本、参照、终拟合交接物、输入摘要）、codes、package.json 的 staged_utc | [C22][C34] |

- 说明：W-S 参照、A-S 菜单、θ2 至 θ4、历史比率 U/H̄ 与 11.13 的 H，都要用到未出手窗或全部合法动作的轨迹。包里只存动作行号与菜单，轨迹在账本里。账本按摘要绑定在 bindings.ledger [C22]，接标签时要按摘要回读账本并对每窗核 action_identity。这不算缺项，但入口要读账本。[N01]

## 4 登记第 1.6 节各行能否由封存包加标签算出

不能算的三行：[N01]

| 1.6 的行 | 缺的量 | 依据 | 证据 |
|---|---|---|---|
| O8 速度三档 | 锚点自车速度 v₀ | 第 11.8 节按 v₀ 分三档 | [C11][C35] |
| B1 调整值及 O17 同支持参照 | v₀ 与数值 L | 第 11.7 节回归列 rank(L)、rank(v₀) | [C12][C36] |
| B3 两种边际相关 | 数值 L | 第 7.3 节算 Spearman(H, L) | [C13] |

- 两个量都在无标签批次里：`Batch` 带 speed 与 excess [C37][C38]，但驱动只封存了由 excess 算出的 L 档 [C29]，没有封存这两个量本身 [C24][C25]。[N01]
- 补救需要「留出线7b」裁定，我没有做。可能的做法：在接标签之前，由无标签入口按已绑载入器重算两列并另行封存；或者在接标签进程里按缓存摘要重读。两者都属于补算。[N01]

其余各行：[N01]
- 总体与覆盖、动作率、匹配分歧与共有出手比例、O16、M2 诊断、O4 与 O5/O13（L 档已封存）、O10、B2、O18、Q9：由封存包加标签可算 [C24][C25][C29][C33]。[N01]
- 全集配对收益与参照对比、θ1 至 θ4、历史比率与份额、其余历史描述量：还要回读按摘要绑定的账本（第 3 节说明）。[N01]
- O3 选择诊断：取自终拟合交接物，它的摘要绑定在 bindings.fit_handoff [C22]。[N01]

## 5 读取范围与交回

- 本机只读了派发 READ 所列目录里的文件，以及派发点名的批准草稿 v3。另读了签署版批准 [C19]：派发要求按 7b 批准办，签署版即该批准，它不在 READ 列表里，如实写明。还读了我自己的记忆记录（CL999C、CL999D）。[N01]
- 241 上只读了 `W/code_r3` 里五个模块的摘要与两个模块的源码，记录 #6498 [C39]。[N01]
- 没有读任何标签，没有写 241，没有写入口代码。交回后停下 [N01]。

```claims
C01 | sha | T5\cl999_heldout_protected_build_prep\DISPATCH_CL999G_LABEL_JOIN_ENTRY_BUILD.md | 99b886da9d416f67b99eaa0cfed8d94c3b85ec0d41a57132623cf466392cb5b0
C02 | output | T5\cl999_heldout_protected_build_prep\CLAIMS_DISPATCH_CL999G_LABEL_JOIN_ENTRY_BUILD_3.txt | regex ^RESULT: PASS$ | exactly 1
C03 | line | T5\cl999_heldout_protected_build_prep\DISPATCH_CL999G_LABEL_JOIN_ENTRY_BUILD.md | 47 | contains "第 0 步发现有缺项"
C04 | line | T5\cl999_heldout_protected_build_prep\exec_glue\records\ssh_6187_stdout.txt | 1336 | contains "H5_TRUTH_FIELDS = frozenset(('center_gt_trajs', 'center_gt_trajs_mask'))"
C05 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999f\launch\f_00_precheck_a1_241_r2.sh | 18 | contains "26b6cd53f62f0338f41668a4da7526b055c24b6fc907240e8dff84dce12211aa  cl131/common.py"
C06 | sha | T5\cl999_heldout_protected_build_prep\exec_build\prod\protected_eligibility_param_v1.py | d6881880b6024da25c830df2a4423f9a79986826521c5e4545bffb9cc20dc2b0
C07 | line | T5\cl999_heldout_protected_build_prep\exec_build\prod\protected_eligibility_param_v1.py | 115 | contains "dataset = group['center_gt_trajs_mask']"
C08 | line | T5\cl999_heldout_protected_build_prep\exec_build\prod\protected_eligibility_param_v1.py | 118 | contains "writer_bits = np.asarray(dataset[:width])"
C09 | line | T5\cl999_heldout_protected_build_prep\exec_build\REPORT_CL999C.md | 77 | contains "两遍相同，40,520,953,665 字节，sha256 41f9583d"
C10 | line | T5\cl999_heldout_protected_build_prep\exec_glue\records\ssh_6187_stdout.txt | 1373 | contains "if split in SPLITS_NEVER or split not in ('dev',):"
C11 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 44 | contains "O8 速度三档"
C12 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 46 | contains "逐种子对取两侧 H、J 及共同 L、速度均有限的配对窗"
C13 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 157 | contains "Spearman(H, L)"
C14 | line | T5\cl439_heldout_blind_final_fit\out\SPEC_HELDOUT_BLIND_FINAL_FIT_v0_2.md | 98 | contains "The CL131 closed-split guard requires an explicitly authorized 7b entry, never a renamed split or a dev unlock"
C15 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 226 | contains "7b 绑定盲终拟合与无标签套用两个入口的版本、SHA-256 及其日志边界"
C16 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 286 | contains "O14 独立冻结及 7b 凭据清单"
C17 | line | T5\cl943_keyan2_heldout_v1_1_freeze\HELDOUT_ROUND2_REGISTRATION_v1_1_SUPPLEMENT_DISPLACEMENT_FROZEN.md | 93 | contains "它列入 7b 所绑定的无标签套用入口的日志边界"
C18 | line | T5\cl997_heldout7b_approval_package\APPROVAL_RECORD_7B_DRAFT_v3.md | 42 | contains "第二次连接标签"
C19 | sha | T5\cl997_heldout7b_approval_package\APPROVAL_RECORD_7B_SIGNED.md | 14ecc30ad46600b984a77e89b26554b3bd3d8b1878e371c6709e08e9adb04e8a
C20 | output | T5\cl997_heldout7b_approval_package\APPROVAL_RECORD_7B_SIGNED.md | regex 访问记录 | exactly 0
C21 | line | T5\cl439_heldout_blind_final_fit\out\SPEC_HELDOUT_BLIND_FINAL_FIT_v0_2.md | 116 | contains "The authoritative desktop file is `cl149_seed2_usability_gate/DEV_TRUTH_ACCESS_LOG.md`"
C22 | line | T5\cl999_heldout_protected_build_prep\exec_glue\apply_heldout_r3.py | 655 | contains "result[system] = {'actions': policies, 'action_identity': action_id, 'displacement': displacements,"
C23 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\records\ssh_6498_stdout.txt | 314 | contains "write_package(root / file, {name: entry[name] for name in ('actions', 'bindings', 'action_identity')})"
C24 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\records\ssh_6498_stdout.txt | 305 | contains "common = {'schema': 'cl965-stage1-rehearsal-v1', 'keys': batch.keys, 'alpha': windows.alpha,"
C25 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\records\ssh_6498_stdout.txt | 223 | contains "private = {'S0': native, 'C_med': baseline, 'calibration_fallback': fallback,"
C26 | line | T5\cl999_heldout_protected_build_prep\exec_glue\apply_heldout_r3.py | 408 | contains "'protected_coverage': receipt[fields['coverage']]}, counts"
C27 | line | T5\cl999_heldout_protected_build_prep\exec_glue\apply_heldout_r3.py | 645 | contains "raise Refused('cross-system action identities differ')"
C28 | line | T5\cl999_heldout_protected_build_prep\exec_glue\apply_heldout_r3.py | 653 | contains "policies['references'] = apply_references("
C29 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\records\ssh_6498_stdout.txt | 109 | contains "band = np.where(replaceable, np.searchsorted([26, 52], excess, side='left'), -1)"
C30 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\records\ssh_6498_stdout.txt | 96 | contains "return {'requested': requested, 'available': available, 'shortfall': deficit,"
C31 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\records\ssh_6498_stdout.txt | 289 | contains "if m2['map_sha256'] != digest(m2['mapping'].astype('<i8', copy=False).tobytes()):"
C32 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\records\ssh_6498_stdout.txt | 233 | contains "'n6_pool_counts': {'all_replaceable': len(idx), 'empty_layer': int(np.sum(repl & ~has_axis)),"
C33 | line | T5\cl999_heldout_protected_build_prep\DISPATCH_CL999E_HELDOUT_EXPOSURE_CENSUS.md | 23 | contains "`vehicle_seen_dev`、`vehicle_seen_training`、`date_seen_dev`、`same_city_date_seen_training`"
C34 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\records\ssh_6498_stdout.txt | 326 | contains "'staged_utc': datetime.now(timezone.utc).isoformat(timespec='seconds')}"
C35 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 232 | contains "按锚点自车速度 v₀（m/s）另列三档"
C36 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 228 | contains "按截距、rank(Jₐ)、rank(Jᵦ)、rank(L)、rank(v₀) 的顺序入列"
C37 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\records\ssh_6498_stdout.txt | 37 | contains "speed: np.ndarray"
C38 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\records\ssh_6498_stdout.txt | 38 | contains "excess: np.ndarray"
C39 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\SHA256SUMS_CL999G_STEP0.txt | cbc18424b5d7912bde86e538889117cd6550e231c59f87da9dff4eec1eb9e6ae
N01 | nocode | step-0 findings of CL999G: H5 fields and reader, access record, spec item 8 mapping, registration 1.6 computability, stop
```
