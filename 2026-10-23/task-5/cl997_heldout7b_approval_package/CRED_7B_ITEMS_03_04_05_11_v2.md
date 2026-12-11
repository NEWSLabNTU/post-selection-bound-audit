# 7b 凭据第 3、4、5、11 项（第 2 版）

Tier 3 - 写错的代价是 7b 批准绑错封存物或漏核一项；恢复途径：本件各行按所绑原件重核，封存物与推送提交可随时重取。本件不放行 7b，也不放行任何留出输入。
Action: none
写于 2026-12-06 22:48，会话「留出线7b」。本件替换第 1 版 [C01]（已送终审，不改）；改动按 GPT 侧终审 [C02] 与我的逐条判断 [N02]。凭据清单原文在登记第 286 行起 [C03]。我没有打开任何封存物。[N01]

SUPERSEDED-OK CRED_7B_ITEMS_03_04_05_11.md 本件就是它的第 2 版，绑定第 1 版只为记明替换关系

## 第 3 项：入口版本、两套 α、封存终拟合物、运行日志

| 内容 | 绑定的原件 | 结果 |
|---|---|---|
| 盲终拟合入口 | v5 冻结把关记录，可执行清单 8bc12a07…（完整值见所绑把关记录第 6 行）[C04] | 三张回执的代码清单摘要都等于它 [C05][C06][C07] |
| 无标签套用入口：模块集 | 第一阶段清单 [C08]；第二阶段源文件绑定 [C09]；位移份额模块 `prelabel.py`、`displacement.py`、`bands.py`、`postlabel.py` [C10][C11][C12][C13] | 两阶段已验收 [C14]；位移模块经 CL952 把关 [C15] |
| 无标签套用入口：日志边界 | 标签之前可读的只有位移份额三项核对的合并通过或失败位，它列入 7b 绑定的套用入口日志边界 [C16] | 批准后把上列模块串成一次运行的连接代码还没有写；它只能按上列摘要原样载入模块，摘要写进运行派发并另行把关，不增加标签前可读字段 [N02] |
| N6 与 S 分存的两套 α | 交接物里各臂单独存 α [C17] | 在封存物里，7b 前不读数值 |
| 封存终拟合物 | 三份交接物的 SHA-256 写在三张回执里 [C05][C06][C07] | 回执、放行文件、绑定与签署已于提交 e552bae008d7974fd07dac318ab85fe31464300f 推送，提交时刻 2026-12-06T21:20:48+08:00 [C18]；新克隆逐行核过 [C19] |
| 运行日志与许可字段逐项对应 | 规格的完整白名单 [C20]；登记 11.6 的可读字段 [C21]；回执字段由冻结的生成函数固定 [C22]，其摘要在绑定里 [C23] | 见下表 |
| 有定义的臂：数值门槛（含 +∞）与原网格号 | 写出前，worker 对交接物的确切字节逐数核对所选行的 τ（含正负无穷）、原网格号与行号 [C24][C25]，核对在落名之前 [C26][C27] | 三系统都 SUCCESS，三份交接物都通过了逐数核对；数值本身 7b 前不读，由套用入口在 7b 后载入 |
| N6-1se | m 字段逐数核对 [C28]；有定义时核 SE、τ、网格号与行号，未定义时核状态、原因、空 SE／τ／编号 [C29]；未定义不存所选动作率 [C30] | 三系统 m 都是 40 [C05][C06][C07]，N6-1se 有定义；未定义分支在 CL449 用替身钩子走过 [C31]，真实运行没走到 |

回执字段与许可字段的对应 [C05][C20][C21]：

| 回执字段 | 对应 | 说明 |
|---|---|---|
| `status`、`exit_status` | 退出状态 | 许可 |
| `code_manifest_sha256`、`binding_sha256`、`input_sha256.*`、`h5_sha256`、`handoff_sha256` | 固定代码、输入与封存输出的 SHA-256 | 许可 |
| `fold_counts_days_recordings_windows_replaceable` | 五折的车日、录制、窗口数 | 第 4 列可替换窗口数不是拟合产物：它与前三列一起是运行前写死在入口里的期望计数 [C32]，回执只是重复它 |
| `p10_to_p3_fallbacks`、`nonfinite_flag`、`n6_1se_m` | P10 回退次数、非有限标志、m | 许可 |
| `schema`、`entry_version`、`launch_id`、`system`、`receipt_utc` | 信封 | 规格要求系统与折的位置在运行前固定、回执编码在启动前绑定 [C20]；这五项都在运行前确定，不含任何拟合结果。`receipt_utc` 是发布槽时刻，不是拟合完成时刻 |

## 第 4 项：已封存的 P_diff 参数及未读其 dev 输出的声明

- 封存：P_diff 的标准化参数、种子、更新数与网络状态写进交接物 [C33]，写出前逐数核对 [C34]，随第 3 项的三份交接物一起封存与推送 [C18]。[N01]
- 声明：P_diff 在盲终拟合里只训练，不调用预测、评估或嵌套拟合，不留损失记录 [C35]；回执里没有 P_diff 的任何输出 [C22]；三份交接物没有被任何人打开（执行方自述，服务器上未核）。本线没有读过 P_diff 的任何 dev 输出，dev 输出禁读在启封后继续有效 [C21]。[N01]

## 第 5 项：锁定索引

- 锁定索引 [C36]：从 CL995 推送后的新克隆，用 git log 与 sha256sum 生成，列出 Wayformer 计划 v1.0、修订 01、修订 02 与 03 及 MTR 设计页、修订 04、MTR 登记 v2 两次签字、封存摘要推送这 7 次提交的完整提交号、提交时刻与每个文件的完整 SHA-256，并核过每次提交都是 HEAD 的祖先。[N01]
- 其中：计划 v1.0 为 405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e [C49]，提交 277c9aaa9762d675dc0961a467c34eb978656388，2026-11-21T14:31:31+08:00 [C37]；修订 01 提交 58f2d772728b97190cc16f2065a4ba0e796cfa15，2026-11-25T20:26:27+08:00 [C38]；MTR 候选稿 291d9d0d657f4d10c484b7fc323695c7e056d294e4c356cf1c5e444d6cf9653d [C50]，两份签字都绑它 [C39][C40]。全部早于任何留出读取。[N01]
- WOMD 第三种子：结束记录已由 CL308 执行方读到：训练进程 10:45:36 已不在，终止文件与 epoch 100 检查点存在，记账里 100 条检查点完成记录 [C41][C42]；把关记录写明第三颗种子结束于 10:45:36 [C43]。这是执行方读数，服务器上本线未核。[N01]
- GitHub 收到时刻不需要，记提交时刻（负责人 22:02）[C44]。[N01]

## 第 11 项：封存次序的记录

登记要求的次序是：批准 → 受保护构建、独立逐键核对及评分掩码核验 → 无标签前向与账本 → 生成无标签分数、动作、参照选择、P_diff 切点及各系统 M2 供体映射与各自 SHA-256 → 封存 → 唯一一次连接标签 [C45]。规格第 8 条列了接标签之前要封存的全部内容 [C46]，v1.1 补充另加位移份额清单 [C47]。[N01]

- 批准之前已有的部分：盲终拟合三份交接物的封存不晚于各自回执的发布槽（06:01:53Z、09:04:08Z、12:06:02Z）[C05][C06][C07]，摘要随外部时间戳推送于提交 e552bae0… [C18]。留出集到批准前的读与列，见第 12 项声明及其一处例外 [C48]。[N01]
- 批准之后的各步，按批准记录的条件逐步追加：每一步的记录引用已签批准记录的摘要与上一步记录的摘要，另件只追加，不改已签字节；前置核验失败或缺证即停；规格第 8 条全部内容与 v1.1 清单封存、合并位为通过、封存包摘要推送并在远端核实之后，才做唯一一次连接标签 [C45][C46][C16]。[N02]

```claims
C01 | sha | T5\cl997_heldout7b_approval_package\CRED_7B_ITEMS_03_04_05_11.md | 00752a7aee654184fcc36e88ae4fa31abc9b02a9b514f590acfb77e1987e47ee
C02 | sha | T5\cl997_heldout7b_approval_package\review\REVIEW_7B_APPROVAL_PACKAGE_GPT.md | db2716467f85b8044467f03350dee4db87d0443fb1b4a29fa291cf4649f5108e
C03 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 286 | contains "以下为 7b 应核凭据"
C04 | line | T5\cl468_cl449_v5_freeze\GATE_CL449_V5_CODE_FREEZE.md | 6 | contains "8bc12a071cfb9083279758c8e36c1e683a6b35cdc5700e327380e37dc65ec1b2"
C05 | sha | T5\cl984_heldout7b_blindfit_real_run\exec\CL984_s20261006_a1_RECEIPT.json | bb1cb5848b46e9f89709bf0f65660cc7aa9828e29078df474365529f24070317
C06 | sha | T5\cl984_heldout7b_blindfit_real_run\exec\CL984_s20261007_a1_RECEIPT.json | 2a6ee6a9c6e779061cbad558018e999fff86fbf41453af4a2672f54bb94aa2e7
C07 | sha | T5\cl984_heldout7b_blindfit_real_run\exec\CL984_s20261008_a1_RECEIPT.json | 1689d8343efd9e0e1e2a4f4c34dbcd64dc63d02001773a4d81c63d280ea0d8d4
C08 | sha | T5\cl965_heldout7b_apply_entry\exec\SHA256SUMS_CL965.txt | d1cb1eb56c3b145de077234e0cdbe4307e193dca9f8cc7a2291a7be6259dc46f
C09 | sha | T5\cl965_heldout7b_apply_entry\exec2\SOURCE_BINDINGS_CL965_STAGE2.txt | f87f5b0c2014f1d9daa9cc9d049f57414e13642ad4eec2561170f18171efd721
C10 | sha | T5\cl949_heldout_v1_1_scripts\exec_r2\prelabel.py | 0bfe9ee2b4f6718274c8e59025fc780ffbac74933442b7b42d8838be8b6cbdb1
C11 | sha | T5\cl949_heldout_v1_1_scripts\exec_r2\displacement.py | 7dfaef9a6d42be31e958b0841d7e1cfe6d65cf1a658a63c186ead768827825e6
C12 | sha | T5\cl949_heldout_v1_1_scripts\exec_r2\bands.py | 9d394c0ecb2e3f8a61afffb49feb2313f8185a6a411e9636aeb17eb79db8a80e
C13 | sha | T5\cl949_heldout_v1_1_scripts\exec_r2\postlabel.py | 1fadad15f1484a50f25398e8a6526c50421d8c8a0f6b29f04455ed8b0ff2eb66
C14 | sha | T5\cl965_heldout7b_apply_entry\GATE_CL965_STAGE2_DELIVERY.md | 02286de389a81ce12e79d797c2341e23bf27a6548c8c0d868198b3cdca220654
C15 | sha | T5\cl952_gate_cl949_delivery\GATE_CL952_CL949_DELIVERY.md | 89dd795ccc5ad8e7412471afd80e12431b7b7d136ff501fa314846d4b3d61d05
C16 | line | T5\cl943_keyan2_heldout_v1_1_freeze\HELDOUT_ROUND2_REGISTRATION_v1_1_SUPPLEMENT_DISPLACEMENT_FROZEN.md | 93 | contains "它列入 7b 所绑定的无标签套用入口的日志边界"
C17 | line | T5\cl449_heldout_blind_fit_entry\code\cl449\seal.py | 70 | contains "A[nm + '.alpha'] = f8(ch['alpha'])"
C18 | line | T5\cl995_push_blindfit_seals\REPORT_CL995_PUSH.md | 6 | contains "commit e552bae008d7974fd07dac318ab85fe31464300f at 2026-12-06T21:20:48+08:00"
C19 | sha | T5\cl995_push_blindfit_seals\GATE_CL995_PUSH.md | 118090ddab274addd57654de8228c07df4efae0e42c2758eecb7057fa38ff0b9
C20 | line | T5\cl439_heldout_blind_final_fit\out\SPEC_HELDOUT_BLIND_FINAL_FIT_v0_2.md | 60 | contains "Bind the receipt encoding, including incomplete execution, before launch."
C21 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 226 | contains "可读日志仅含退出状态、代码和输入／输出 SHA-256、各折的车日／录制／窗口数、P10 回退到 P3 的次数、非有限标志及 m"
C22 | line | T5\cl449_heldout_blind_fit_entry\code\cl449\receipt.py | 81 | contains "fallbacks, nonfinite_flag, n6_1se_m, handoff_sha256, receipt_utc):"
C23 | line | T5\cl977_heldout7b_blindfit_w0_w2\exec\cl977_s20261006.json | 9 | contains "1f476d97ff168bb1d562ad7039e8742bb00a57635651b523fa0c0ddcc0ce8227"
C24 | line | T5\cl449_heldout_blind_fit_entry\code\cl449\seal.py | 200 | contains "numeric tau (incl. +-inf) and original index, number for number"
C25 | line | T5\cl449_heldout_blind_fit_entry\code\cl449\seal.py | 205 | contains "if got[nm + '.tau'][0].tobytes() != _fbits(ch['tau']) or int(got[nm + '.grid'][0]) != ch['grid']"
C26 | line | T5\cl449_heldout_blind_fit_entry\code\cl449\worker.py | 339 | contains "digest = seal.verify(back, arrays, identity, res, pd)"
C27 | line | T5\cl449_heldout_blind_fit_entry\code\cl449\worker.py | 346 | contains "os.link('/proc/self/fd/%d' % fd, 'HANDOFF.bin'"
C28 | line | T5\cl449_heldout_blind_fit_entry\code\cl449\seal.py | 234 | contains "if int(got['n6_1se.m'][0]) != one['m']:"
C29 | line | T5\cl449_heldout_blind_fit_entry\code\cl449\seal.py | 249 | contains "raise SealError('1se undefined record')"
C30 | line | T5\cl449_heldout_blind_fit_entry\code\cl449\seal.py | 130 | contains "no selected rate is stored"
C31 | line | T5\cl449_heldout_blind_fit_entry\REPORT_CL449.md | 370 | contains "force_1se_undefined"
C32 | line | T5\cl449_heldout_blind_fit_entry\code\cl449\realbind.py | 19 | contains "EXPECTED_FOLD_COUNTS = [[10, 47, 940, 685]"
C33 | line | T5\cl449_heldout_blind_fit_entry\code\cl449\seal.py | 103 | contains "A['pdiff.mean'] = pd['std_mean']"
C34 | line | T5\cl449_heldout_blind_fit_entry\code\cl449\seal.py | 252 | contains "raise SealError('pdiff state')"
C35 | line | T5\cl449_heldout_blind_fit_entry\code\cl449\pdiff.py | 4 | contains "No call to train / fit_and_score / nested / final_policy / predict and no fit log"
C36 | sha | T5\cl997_heldout7b_approval_package\LOCK_INDEX_ITEM05_FROM_CLONE.txt | d13c8a3a098fb50cdbec3d14f825674bf8baa27a8656b3ce8cae8427bd15e495
C37 | line | T5\cl997_heldout7b_approval_package\LOCK_INDEX_ITEM05_FROM_CLONE.txt | 14 | contains "405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e"
C38 | line | T5\cl997_heldout7b_approval_package\LOCK_INDEX_ITEM05_FROM_CLONE.txt | 31 | contains "58f2d772728b97190cc16f2065a4ba0e796cfa15 2026-11-25T20:26:27+08:00"
C39 | line | T5\cl997_heldout7b_approval_package\LOCK_INDEX_ITEM05_FROM_CLONE.txt | 64 | contains "291d9d0d657f4d10c484b7fc323695c7e056d294e4c356cf1c5e444d6cf9653d"
C40 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\signatures_v2\SIGNATURE_A_NUPLAN.md | 8 | contains "SHA-256 291d9d0d657f4d10c484b7fc323695c7e056d294e4c356cf1c5e444d6cf9653d"
C41 | line | T5\cl308_womd_noise_controls_presealing\REPORT_CL308_WAVE1_RESUME2.md | 39 | contains "已不在（10:45:36、10:45:51 两次）"
C42 | line | T5\cl308_womd_noise_controls_presealing\REPORT_CL308_WAVE1_RESUME2.md | 42 | contains "100 条；最后一条 epoch 100"
C43 | line | T5\cl399_rulings_1219_gate_cl268\GATE_RECORD_CL268_STAGE2.md | 18 | contains "第三颗种子结束于 10:45:36"
C44 | ruling | T5\cl997_heldout7b_approval_package\OWNER_MESSAGE_2026-12-06_2202.txt | 2 | contains "也没必要知道具体的推送时刻"
C45 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 298 | contains "批准 → 受保护构建、独立逐键核对及评分掩码核验"
C46 | line | T5\cl439_heldout_blind_final_fit\out\SPEC_HELDOUT_BLIND_FINAL_FIT_v0_2.md | 104 | contains "Before **one** label join, seal the ordered keys"
C47 | line | T5\cl943_keyan2_heldout_v1_1_freeze\HELDOUT_ROUND2_REGISTRATION_v1_1_SUPPLEMENT_DISPLACEMENT_FROZEN.md | 44 | contains "封存清单并入 7b 的账本保留内容"
C48 | sha | T5\cl972_heldout7b_blindfit_prelaunch\RECEIPTS_7B_ITEMS_05_06_07_12.md | cc4b01500a0047385540ce07d91ba6f561d1d2989f4e3737331ba649574ca467
C49 | sha | T5\cl995_push_blindfit_seals\verify\push57_2026-11-21\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e
C50 | sha | T5\cl995_push_blindfit_seals\verify\push_cl858_2026-12-06_mtr_nuplan_v2\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 291d9d0d657f4d10c484b7fc323695c7e056d294e4c356cf1c5e444d6cf9653d
N01 | nocode | credential compilation; every value and code fact on these lines is bound by the claims listed
N02 | nocode | my judgement of the review points and my arrangement for the apply-entry chain and the post-approval part of item 11
```
