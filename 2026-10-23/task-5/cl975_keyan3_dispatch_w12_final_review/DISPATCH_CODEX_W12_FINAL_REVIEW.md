# CL975 派发：盲终拟合真实运行 W12 一段的跨家族终审（真值阶段：解锁、check_split、H5 摘要、真实读取器、逐窗读取）

Tier 3 - 如果终审漏看，代价是盲终拟合真实运行在真值阶段之后以 FAILED 结束（每次按一次开发集读取记账），或封存物不可用；恢复途径是终审之后统筹逐条把关，能在不读标签时核的项目加进 W2 预检，放行单签署与真实启动由负责人另行决定。本派发只读，不改任何文件，不连服务器。
Action: read-only
写于 2026-12-06 01:27，统筹会话「科研（3）」（Claude 一侧），skills 发布 `T5\cl635_skills_release_active` [C01]。

**收件：** 负责人新开 Codex 会话，会话名「盲终拟合W12终审」。你是 GPT 一侧 [N01]。别的会话收到本文件：不执行，回复负责人即可。

**发送条件：** 负责人发送本文件，即批准下面的只读复审；不批准任何部署、演练、放行、启动或读取 [N02]。负责人已同意本终审，并同意终审方打开 `cl449/truth.py` 这一个代码文件 [C02][C03]。

**子代理：** 可以用。代理的结论由你保存的脚本或你自己打印的原文行重新得出后才能进入复审意见；交付附代理工具调用的范围记录 [N03]。

## 1 这项工作支撑的论文内容

留出集主读数要用三个系统在开发集上的盲终拟合产出的冻结交接物 [C04]。盲终拟合读开发集标签，每个系统一次读取寿命，成功一遍是 2,915 次不重复的读取 [C05]；读过标签、封存之前失败可以重启、不设上限，但每次都记账并附条件 [C06]。真实运行的走查与证据由会话「留出线7b」写成 [C07][C08][C09]，统筹已复核 [C10]。走查里只有 W12 这一段在生产次序里没走过，因为必须读真值才能走到 [C11]。本轮只审这一段。

## 2 复审对象（第 0 步用脚本核对摘要，不符就停）

**A. 主要对象：冻结入口 v5 的真值阶段。**
- `D:\Codex\2026-10-23\task-5\cl449_heldout_blind_fit_entry\code\cl449\worker.py` [C12]：第 247 行起为真值阶段 [C13]，到读取次数与有限值核对为止；逐窗读取函数 `truth_pass` 在第 146 行 [C14]；第 189–216 行的放行核对与 `run` 开头也请读，作为进入真值阶段的前提 [C12]。
- `D:\Codex\2026-10-23\task-5\cl449_heldout_blind_fit_entry\code\cl449\truth.py`：摘要以部署清单第 10 行为准 [C15]。**你可以打开这个文件名含 truth 的代码文件** [N04]。
- 冻结 cl131 的 `common.py`（`check_split` 在第 56 行起）[C16][C17] 与 `scoring.py`（`H5Truth`）[C18]，在 `D:\Codex\2026-10-23\task-5\cl449_heldout_blind_fit_entry\code\frozen\cl131\cl131\` 下。
- 同一入口的 `realbind.py` [C19]、`inputs.py` [C20]、`supervisor.py` [C21]（真值阶段前后的进程布局与失败处置）。

**B. 已有的演练与测试。**
- 单元测试 `D:\Codex\2026-10-23\task-5\cl449_heldout_blind_fit_entry\code\tests\test_cl449_supp02.py` [C22]，真实读取器的测试在第 248 行起 [C23]。
- CL449 报告 [C24]（演练在 241 上用真实无标签输入与替身标签）；CL965 第二阶段报告 [C25] 与上限核对报告 [C26]（R1 在 241 新目录部署并顺序跑三个系统）。

SUPERSEDED-OK REPORT_CL965_STAGE2.md 上限核对报告是同一阶段的补充交付，不取代第二阶段报告里 R1 部署与三系统顺序演练的记录，两份都要读。

**C. 走查、证据与统筹的复核。** WALK [C07] 第 2 节 W2、W11–W14 行与第 4 节；EVIDENCE [C08]；设计页 [C09]；未签放行单 [C27]；统筹复核 [C10]；负责人本轮裁定记录 [C02]。

## 3 管辖文本

盲终拟合规格 v0.2 [C04]；11-21 00:49 的 O4 与重启裁定 [C06]；v5 代码冻结把关记录 [C28]。读不到就停下问，不要检索。

## 4 要回答的问题（逐条作答；每条意见给文件:行）

1. **逐句走 W12。** 真实模式下，从 `worker.py` 第 247 行起 [C13] 逐句走到读取次数与有限值核对：每一句的输入（绑定字段、解锁文件、登记文件、H5、缓存目录）、会抛出什么、抛出后入口记什么。列出其中**不读标签就能事先排除**的失败，以及 W2 预检（WALK 第 2 节 W2 行）是否已经排除了它；没有排除的，写出 W2 应加的核项。
2. **真实读取器与替身的差别。** `truth.py` 的真实读取器（经 `scoring.H5Truth` [C18]）与替身读取器在接口与行为上有哪些差别（窗口编号到 H5 的映射、缓存目录、掩码与形状、关闭、读取计数、异常类型）。对每一处：已有演练与第 248 行起的合成 H5 测试 [C23] 碰到了没有；没碰到的，在真实 H5 上可能怎样失败，W2 能否在不读标签时排除。
3. **check_split 与解锁。** W2 预检是否完整复现了 `check_split` 对解锁内容与登记文件的条件；`check_split` 或真实读取器是否写任何文件、依赖任何进程外状态。
4. **显存与内存（与 W5 的新规则有关）。** 负责人已裁定 W5 改为：绑定卡剩余显存不少于 W1 替身演练实测峰值加余量、无 MPS、记下同卡进程 [C02]。W1 用替身标签、真实无标签输入与真实时刻参数。请判断：真实读取器在真值阶段是否用 GPU，或使 worker 的显存或主机内存峰值高于替身运行；若高，高在哪一步。再请给出余量的推导思路（采样粒度、分配器行为、你认为该考虑的因素）。这是阈值，负责人要求先问你 [N05]；不必给最终数值。
5. **H5 字节摘要。** 第 258 行 [C30] 在真值阶段读整份 H5 计算摘要，不符即 FAILED，且重启不能修好。按管辖文本，在 W2 预先计算这份摘要是否构成读取标签；不论你的结论，给出依据的文件:行。你只给意见，不作裁定。
6. **缺的事实。** 列出你作答时缺、但本派发没给的事实或文件。

最后给一个总判断：CONFIRM（没有新的 MUST），或 REVISE（列出 MUST）。MUST 的含义：不改就可能有一次本可事先排除的 FAILED、封存物不可用，或读取与登记不符。

## 5 范围与禁止（科学约束与只读）

- 只读第 2、3 节点名的路径。不连接任何服务器。不运行入口、包装、演练驱动或测试；为核对可以在临时目录里用你自己保存的脚本做语法树比较、摘要计算、文本检索。
- 受保护路径一律不打开：开发集访问日志所在的 `cl149_seed2_usability_gate\`；WOMD 评估账本目录 `cl250_womd_eval_ledger_forward\`；路径含 sealed、封存、真值、DEV_TRUTH、confirmation 的；以 `_s` 结尾、编号后紧跟 s 或含 judgement 的顶层目录。第 2 节 A 点名的 `cl449/truth.py` 除外 [N04]。
- 不改任何文件；不写派发、补丁或修正版。意见只写在交付文件里。
- 停下来问的情形：管辖文本互相矛盾；一处代码的含义读不懂；需要点名之外的文件。不要猜，不要检索。

## 6 交付

在 `D:\Codex\2026-10-23\task-5\cl975_keyan3_dispatch_w12_final_review\` 下新建：

1. `REVIEW_CL975_W12.md`：逐条意见，每条写严重程度（MUST、SHOULD、NOTE）、文件:行、触发的具体情形、是否消耗一次读取；第 4 节六个问题逐一作答；总判断。
2. 第 0 步的摘要核对输出、你保存的脚本与原始输出、工具调用范围记录。

交付后停下。

## 7 核对纪律

附 `D:\Codex\2026-10-23\task-5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md` [C29] 中 `---` 以下全文，按其适用。

```access
READ   | pc | T5\cl449_heldout_blind_fit_entry\code
READ   | pc | T5\cl449_heldout_blind_fit_entry\deploy\SHA256SUMS_deploy_v5.txt
READ   | pc | T5\cl449_heldout_blind_fit_entry\REPORT_CL449.md
READ   | pc | T5\cl965_heldout7b_apply_entry\exec2\REPORT_CL965_STAGE2.md
READ   | pc | T5\cl965_heldout7b_apply_entry\exec2\REPORT_CL965_STAGE2_CAP_CHECK.md
READ   | pc | T5\cl972_heldout7b_blindfit_prelaunch
READ   | pc | T5\cl973_keyan3_check_cl972_blindfit\CHECK_CL973_CL972_BLINDFIT.md
READ   | pc | T5\cl974_keyan3_rulings_blindfit_w5_w12
READ   | pc | T5\cl439_heldout_blind_final_fit\out\SPEC_HELDOUT_BLIND_FINAL_FIT_v0_2.md
READ   | pc | T5\cl448_rulings_o4_reader_supplement_blind_fit\RULINGS_2026-11-21_0049_o4_and_womd_module.md
READ   | pc | T5\cl468_cl449_v5_freeze\GATE_CL449_V5_CODE_FREEZE.md
READ   | pc | T5\cl635_skills_release_active
WRITE  | pc | T5\cl975_keyan3_dispatch_w12_final_review
FORBID | pc | T5\cl149_seed2_usability_gate
FORBID | pc | T5\cl250_womd_eval_ledger_forward
FORBID | pc | T5\cl976s_keyan3_w12_review_judgement
FORBID | 241 | *
FORBID | 142 | *
FORBID | 243 | *
FORBID | 118 | *
```

```claims
N01 | nocode | 跨家族复审的分工，依负责人 11-06 与 11-21 的要求
N02 | nocode | 发送即批准的范围
N03 | nocode | 子代理规则，依负责人 11-23 01:24 的裁定
N04 | nocode | cl449/truth.py 文件名含受保护词，提交检查不允许绑定；它是代码，不是数据；摘要由部署清单第 10 行给出，终审方第 0 步自行重算对照
N05 | nocode | 负责人 11-19 的要求：不确定的阈值先问 Codex 与 Fable；本问只取思路
C01 | sha | T5\cl635_skills_release_active\ENVIRONMENT.md | e7f47de5d980b02c9c8533fe04da28de0684aaf552092eaa5f5ec2af778ae93c
C02 | sha | T5\cl974_keyan3_rulings_blindfit_w5_w12\RULINGS_2026-12-06_0117_blindfit_w5_w12.md | b242783ae59bcade4a590e39a94a0f0231048130fca3698673f0e665ff9496b5
C03 | line | T5\cl974_keyan3_rulings_blindfit_w5_w12\OWNER_MESSAGE_2026-12-06_0117.txt | 5 | contains "回复二：同意"
C04 | sha | T5\cl439_heldout_blind_final_fit\out\SPEC_HELDOUT_BLIND_FINAL_FIT_v0_2.md | 032201e7e82d70e27cc6e5dc94ecb1335199d2fc0821520760307448984eb252
C05 | line | T5\cl439_heldout_blind_final_fit\out\SPEC_HELDOUT_BLIND_FINAL_FIT_v0_2.md | 110 | contains "2,915 unique dev gets per successful full pass"
C06 | line | T5\cl448_rulings_o4_reader_supplement_blind_fit\RULINGS_2026-11-21_0049_o4_and_womd_module.md | 18 | contains "读过标签之后、封存之前失败：允许重启，不设次数上限"
C07 | sha | T5\cl972_heldout7b_blindfit_prelaunch\WALK_BLINDFIT_REAL_20261206.md | 200112f106447da9cd97dbf7010fd5d0c13fbc1ff752a3fea62bbc1eb87b31f6
C08 | sha | T5\cl972_heldout7b_blindfit_prelaunch\EVIDENCE_BLINDFIT_REAL_20261206.md | 56d9d2408c9276d1b62ef32737545316e34130d0e47d38db2f0353146c386642
C09 | sha | T5\cl972_heldout7b_blindfit_prelaunch\DESIGN_BLINDFIT_REAL_20261206.md | 0f4a1d8e535e8475cca14ef21c0940bf95a9d33c8e85c83c5e8d05705bc26ae2
C10 | sha | T5\cl973_keyan3_check_cl972_blindfit\CHECK_CL973_CL972_BLINDFIT.md | dd7b433eddf527db2d3329b1c24e6c957a500aade1c087427f5416d24e867b89
C11 | line | T5\cl972_heldout7b_blindfit_prelaunch\WALK_BLINDFIT_REAL_20261206.md | 41 | contains "这一段只能在真值阶段走，生产次序里没有走过"
C12 | sha | T5\cl449_heldout_blind_fit_entry\code\cl449\worker.py | 303d534dd38a5407ccb8ccbfbb82c4d471b78e76dbb42bdb6644acd356205522
C13 | line | T5\cl449_heldout_blind_fit_entry\code\cl449\worker.py | 247 | contains "truth phase (from here every stop is FAILED)"
C14 | line | T5\cl449_heldout_blind_fit_entry\code\cl449\worker.py | 146 | contains "def truth_pass(tr, window_ids, Y0, TS0, PS0, ES, np, fitcore):"
C15 | line | T5\cl449_heldout_blind_fit_entry\deploy\SHA256SUMS_deploy_v5.txt | 10 | contains "9f299c6b90c64e32a30b214ba3d9dee363ed6eb6008a8d897680264632b0cee0  cl449/truth.py"
C16 | sha | T5\cl449_heldout_blind_fit_entry\code\frozen\cl131\cl131\common.py | 26b6cd53f62f0338f41668a4da7526b055c24b6fc907240e8dff84dce12211aa
C17 | line | T5\cl449_heldout_blind_fit_entry\code\frozen\cl131\cl131\common.py | 56 | contains "def check_split(split, purpose, unlock=None):"
C18 | sha | T5\cl449_heldout_blind_fit_entry\code\frozen\cl131\cl131\scoring.py | 3c8b467814eb20aa9fe3df65785c8776c9eef127cfd809133fb70c77845f3231
C19 | sha | T5\cl449_heldout_blind_fit_entry\code\cl449\realbind.py | f1a19dae52fc1de39ba1ae9d789bf1ed446cb6590cfb5148fbc5938c8812b9d9
C20 | sha | T5\cl449_heldout_blind_fit_entry\code\cl449\inputs.py | 14c2502820994812c5d12ec948f116c9485344597e5fb7b897f1cbc7667aa3e0
C21 | sha | T5\cl449_heldout_blind_fit_entry\code\cl449\supervisor.py | a5378a53e65a32209589e6c06780ee39b1816bc81e1f167cf59dd3ebd8caf8d8
C22 | sha | T5\cl449_heldout_blind_fit_entry\code\tests\test_cl449_supp02.py | 1cb8dc232e33b67725421a1adcdc5b89c270b2fc0a1d038c42aec94898500fee
C23 | line | T5\cl449_heldout_blind_fit_entry\code\tests\test_cl449_supp02.py | 248 | contains "def test_real_reader_positive_and_nan"
C24 | sha | T5\cl449_heldout_blind_fit_entry\REPORT_CL449.md | 1a9b2dba1f995b681dda8bb07ec7a00fd932aa25e65a45697128e4e096e36085
C25 | sha | T5\cl965_heldout7b_apply_entry\exec2\REPORT_CL965_STAGE2.md | d2b097ac294cea266d65a52dee5381fd7690fba566c1c77786511f236e07fc29
C26 | sha | T5\cl965_heldout7b_apply_entry\exec2\REPORT_CL965_STAGE2_CAP_CHECK.md | 28cf153db5b5b92887ec62e9c2761bcd82453e520ae7f08320d5f2418c7bcac2
C27 | sha | T5\cl972_heldout7b_blindfit_prelaunch\RELEASE_SHEET_BLINDFIT_REAL_UNSIGNED.md | 2be68458a108569f45f66610d9dfcc573b8ab7b9c1b38f5872676cdd3ac34e01
C28 | sha | T5\cl468_cl449_v5_freeze\GATE_CL449_V5_CODE_FREEZE.md | 20e819ba2231c0f91def2ee2ccd5b46ba9d8bedad526afc7b39a52c4ec357ba6
C29 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C30 | line | T5\cl449_heldout_blind_fit_entry\code\cl449\worker.py | 258 | contains "CM.sha256_file(lab['h5_path']) != lab['h5_sha256']"
```
