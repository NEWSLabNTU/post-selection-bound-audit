# 放行单（未签署）：盲终拟合真实运行，三个系统各一次 dev 读取

Tier 3 - 签错的代价是用绑错的字节花掉 dev 读取，或在别的线写访问日志时启动；恢复途径：放行字段不符时入口在构造读取器之前拒绝，记 REFUSED、不花读取。
Action: none
根据「留出线7b」原版填写，W5 条件于 2026-12-06 09:52 按增补 01 更新。本件未签署，不放行任何东西。第 2 节与签署文本的三个绑定摘要已用 CL977 W2 的交付文件填入。[C24][C25][C26] 设计页、WALK、EVIDENCE 见原包 [C01][C02][C03]。[N01]

## 1 启动前提（三条都满足才启动；不满足不挡签署，签署后执行方等到满足）

1. Wayformer 06 的登记打分关闭开发集访问日志 [C04]：执行方给出那条线最新的交付或把关记录路径与摘要，写明打分结束、访问日志最后一条已写；统筹确认此时没有别的线在写 dev 访问日志。[N02]
2. WALK 的 W0（241 部署 38 个文件摘要等于冻结清单）、W1（真实时刻参数的替身演练回执 SUCCESS）、W2（三份绑定的无标签预检通过）都已交付并经本线把关。[N02]
3. 每个系统启动前执行 W5。GPU 0 剩余显存须不少于 W1 实测 worker 峰值加经统筹核定的余量，且本机无 MPS server。记录剩余显存、门槛及同卡计算进程的 PID、用户、显存占用。余量尚待核定，W5 当前未通过。条件不满足时等待，不启动。[C27][N02]

## 2 放行的对象

冻结拟合入口 v5（部署包 52553eaa…，可执行清单 8bc12a07…）[C05][C06]，经启动包装 [C07] 在 241 上按 20261006、20261007、20261008 的次序各启动一次。[N02]

| 系统 | checkpoint 摘要 | 解锁摘要 | 规范根 | 绑定摘要 |
|---|---|---|---|---|
| 20261006 | 84e51bcd…ff70 [C08] | a9b85f65…8ec0 [C11] | `/home/thsxw/cl131/cl449_blindfit/real_fit/s20261006` [C14] | 531d979e3bd1db1237e79e8848a20e32d92047a7c80892a423b2a2e5f0c0cf41 [C24] |
| 20261007 | e5faf007…8645 [C09] | b41769c9…d653 [C12] | `/home/thsxw/cl131/cl449_blindfit/real_fit/s20261007` [C14] | 491c64b7bec57b2ee2738d686bdc6ece71544fa0b3d58ebfc06f43b1735c1bc0 [C25] |
| 20261008 | 2fc343be…d381 [C10] | 861dbfbb…d3d510 [C13] | `/home/thsxw/cl131/cl449_blindfit/real_fit/s20261008` [C14] | 1dba6297a08bbdf20d8c292bb363e640a3a8b6359c2a8e8c7f01dcd960a145ca [C26] |

每个系统的放行文件由执行方在签署后写出，五个字段与入口核对的完全一致 [C15]：`schema` 为 `cl449-release-v1`；`system`；`binding_sha256`；`code_manifest_sha256` 由执行方的脚本从冻结记录第 6 行读出（8bc12a07…，不手抄）；`phrase` 为 `RELEASE-CL449-BLIND-FIT:<系统>:<绑定摘要>`。[C06][N02]

## 3 读取与记账

- 每次启动构造一次 `H5Truth('dev', h5, cache, 'scoring', unlock)` [C16]，完整一遍 2,915 个 dev 窗口 [C17]；登记文件摘要 9bc95cf8… [C11]。[N02]
- 访问日志由执行方按规格第 7 节追加：启动前写意向条，回执后写结果条；追加前记摘要与末条编号，追加后记摘要；不预先占号、不改旧条 [C18][C19]。可写的字段：日期、任务、系统、启动号、读取者与用途、登记摘要、解锁摘要、计划读取数、绑定与放行摘要、回执状态、发布槽时刻、交接物摘要、未查看声明。不写：部分覆盖、失败位置、细粒度时刻、诊断文字 [C18]。[N02]

## 4 失败与重启（照已有裁定）

- REFUSED：未构造读取器，不花读取；修好后用新启动号重启。绑定字节若改变，须重签该系统的放行。[N02]
- FAILED 或回执未提交：照 11-21 00:49 第 2 条重启，不设上限，五个条件照原文 [C20]；P_diff 同种子从第 0 步重来，论文附披露 [C21]。[N02]
- 回执已提交的 SUCCESS 是定案；封存物若留在 private，在锁下改名、不读内容 [C22]。[N02]

## 5 执行会话（我的决定）

交付了 `T5\cl965_heldout7b_apply_entry\exec2\REPORT_CL965_STAGE2_CAP_CHECK.md` 的执行会话。理由：它在 241 上部署过冻结的 v5 并用它跑出三张 SUCCESS 回执 [C23]，熟悉这台机器与这份代码。[N02]

## 6 可直接转发的签署文本（填好占位后负责人原样发出即签署；行末的方括号标签是本件的出处标记，转发时去掉）

> 负责人放行（〔签署时刻〕）：盲终拟合真实运行，冻结拟合入口 v5（可执行清单 8bc12a07…，见放行单第 2 节），在 241 上按 20261006、20261007、20261008 的次序各启动一次，每次一次 dev 读取。绑定摘要：20261006 为531d979e3bd1db1237e79e8848a20e32d92047a7c80892a423b2a2e5f0c0cf41，20261007 为491c64b7bec57b2ee2738d686bdc6ece71544fa0b3d58ebfc06f43b1735c1bc0，20261008 为1dba6297a08bbdf20d8c292bb363e640a3a8b6359c2a8e8c7f01dcd960a145ca。执行方据此写三个放行文件，按放行单第 3 节追加访问日志，按第 4 节处置失败。启动前提照放行单第 1 节：Wayformer 06 登记打分关闭开发集访问日志之后才启动。签。 [C06][C04]

```claims
C01 | sha | T5\cl972_heldout7b_blindfit_prelaunch\DESIGN_BLINDFIT_REAL_20261206.md | 0f4a1d8e535e8475cca14ef21c0940bf95a9d33c8e85c83c5e8d05705bc26ae2
C02 | sha | T5\cl972_heldout7b_blindfit_prelaunch\WALK_BLINDFIT_REAL_20261206.md | 200112f106447da9cd97dbf7010fd5d0c13fbc1ff752a3fea62bbc1eb87b31f6
C03 | sha | T5\cl972_heldout7b_blindfit_prelaunch\EVIDENCE_BLINDFIT_REAL_20261206.md | 56d9d2408c9276d1b62ef32737545316e34130d0e47d38db2f0353146c386642
C04 | line | T5\cl972_heldout7b_blindfit_prelaunch\OWNER_INSTRUCTION_2026-12-06_0042_EXCERPT.txt | 3 | contains "写明它要等 Wayformer 06 登记打分关闭开发集访问日志后才启动"
C05 | line | T5\cl468_cl449_v5_freeze\GATE_CL449_V5_CODE_FREEZE.md | 5 | contains "52553eaa91a64e4eb1689e73c222f79c93073ec626e86b4ae7c00e9927d1630b"
C06 | line | T5\cl468_cl449_v5_freeze\GATE_CL449_V5_CODE_FREEZE.md | 6 | contains "8bc12a071cfb9083279758c8e36c1e683a6b35cdc5700e327380e37dc65ec1b2"
C07 | sha | T5\cl449_heldout_blind_fit_entry\code\launch\blindfit_launch.sh | e0107b32b508696d4bbf84fa35b68c45d9548a0900c0a6ca5288a3f9ffda7ed1
C08 | line | T5\cl449_heldout_blind_fit_entry\code\cl449\realbind.py | 22 | contains "84e51bcd26bffdcfdac323cc730616cc30ebc6f924a8735a054c123b4d03ff70"
C09 | line | T5\cl449_heldout_blind_fit_entry\code\cl449\realbind.py | 27 | contains "e5faf007d0561a758a576470cc36f9aea449e542ca6fd2e936f1ef8b85498645"
C10 | line | T5\cl449_heldout_blind_fit_entry\code\cl449\realbind.py | 32 | contains "2fc343be2b50b54e1aac531ae2f2a9a3f867eb2f3f8312ed531000f6ee39d381"
C11 | line | T5\cl439_heldout_blind_final_fit\out\SPEC_HELDOUT_BLIND_FINAL_FIT_v0_2.md | 112 | contains "a9b85f658b2f6e592cc49bfea726838aedb81adeee92558e2f3e8fd594db8ec0"
C12 | line | T5\cl449_heldout_blind_fit_entry\code\cl449\realbind.py | 30 | contains "b41769c98334c0a73707f99d38161bae481ea50a3a3f74a7fd78dbe8224cd653"
C13 | line | T5\cl449_heldout_blind_fit_entry\code\cl449\realbind.py | 35 | contains "861dbfbb2302ae058e3b78d0bdfd0513b48cd874f77ecf315d838ccdb3d3d510"
C14 | line | T5\cl449_heldout_blind_fit_entry\code\cl449\realbind.py | 7 | contains "CANONICAL_ROOT = '/home/thsxw/cl131/cl449_blindfit/real_fit/s%d'"
C15 | line | T5\cl449_heldout_blind_fit_entry\code\cl449\worker.py | 195 | contains "rel.get('schema') == 'cl449-release-v1'"
C16 | line | T5\cl439_heldout_blind_final_fit\out\SPEC_HELDOUT_BLIND_FINAL_FIT_v0_2.md | 114 | contains "Construct `H5Truth('dev', h5, cache, 'scoring', unlock)`"
C17 | line | T5\cl439_heldout_blind_final_fit\out\SPEC_HELDOUT_BLIND_FINAL_FIT_v0_2.md | 110 | contains "2,915 unique dev gets per successful full pass"
C18 | line | T5\cl439_heldout_blind_final_fit\out\SPEC_HELDOUT_BLIND_FINAL_FIT_v0_2.md | 116 | contains "Append only, without preassigning numbers or rewriting prior entries"
C19 | line | T5\cl439_heldout_blind_final_fit\out\SPEC_HELDOUT_BLIND_FINAL_FIT_v0_2.md | 118 | contains "Snapshot SHA and last number at start and immediately before an append"
C20 | line | T5\cl448_rulings_o4_reader_supplement_blind_fit\RULINGS_2026-11-21_0049_o4_and_womd_module.md | 18 | contains "允许重启，不设次数上限，附五个条件"
C21 | line | T5\cl448_rulings_o4_reader_supplement_blind_fit\RULINGS_2026-11-21_0049_o4_and_womd_module.md | 17 | contains "论文不得无条件写“每系统拟合一次”，须附披露"
C22 | line | T5\cl449_heldout_blind_fit_entry\REPORT_CL449.md | 68 | contains "SUCCESS 已提交、封存物仍在 private"
C23 | line | T5\cl965_heldout7b_apply_entry\exec\REPORT_CL965.md | 12 | contains "三个公开回执均为 `SUCCESS`"
C24 | sha | T5\cl977_heldout7b_blindfit_w0_w2\exec\cl977_s20261006.json | 531d979e3bd1db1237e79e8848a20e32d92047a7c80892a423b2a2e5f0c0cf41
C25 | sha | T5\cl977_heldout7b_blindfit_w0_w2\exec\cl977_s20261007.json | 491c64b7bec57b2ee2738d686bdc6ece71544fa0b3d58ebfc06f43b1735c1bc0
C26 | sha | T5\cl977_heldout7b_blindfit_w0_w2\exec\cl977_s20261008.json | 1dba6297a08bbdf20d8c292bb363e640a3a8b6359c2a8e8c7f01dcd960a145ca
C27 | sha | T5\cl972_heldout7b_blindfit_prelaunch\WALK_BLINDFIT_REAL_20261206_ADDENDUM_01_W5.md | 8a64384e666da334af25f1b6ec874fdddb39746d36881712fb5ff4ea68ac8774
N01 | nocode | 本件的性质与填写次序
N02 | nocode | 放行的内容、前提、记账与处置；依据在句中所绑原件；执行会话是我的决定
```
