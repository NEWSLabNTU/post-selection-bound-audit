# EVIDENCE_BLINDFIT_REAL_20261206：盲终拟合真实运行要留下的凭据

Tier 3 - 写错的代价是 7b 第 3、4 项要的凭据在运行之后拿不到；恢复途径：只在运行时刻存在的几项由执行方在启动前后按本表采集，拿不到的项挡启动。
Action: none
写于 2026-12-06 01:01，会话「留出线7b」。逐条来源：登记凭据清单第 3、4、11 项 [C01][C02][C03]，规格第 3、4、5、7、9 节与 O2、O4 [C04]，11-21 00:08 与 00:49 两份裁定 [C05][C06]。与同目录的 WALK 配套。[N01]

| 谁要 | 凭据 | 由谁写、何时写 | 只在什么时刻之前能取得 | 谁核、何时核 | 状态 |
|---|---|---|---|---|---|
| 登记第 3 项：拟合入口版本与摘要 [C01] | 回执里的 code_manifest_sha256，只在等于绑定代码表时写出 [C07] | supervisor 第 3 步测得，写进回执 | 运行时 | 7b 汇编时对冻结清单 8bc12a07… [C08] | 运行保留 |
| 登记第 3 项：封存的终拟合物 [C01] | `sealed/s<系统>/HANDOFF.bin` 与 `SEAL.json`，权限 000 [C09][C10] | supervisor 提交 SUCCESS 时 | 运行时 | 7b 时只核摘要，不打开 | 运行保留 |
| 登记第 3 项：日志只含许可字段 [C01] | 公开目录里只有定型回执，字段与编码固定 [C11] | receipt.build | 运行时 | 可观测性夹具 25/25 已核 [C12] | 运行保留 |
| 登记第 4 项：已封存的 P_diff 参数 [C02] | P_diff 网络随交接物一起封存（worker 把 P_diff 结果并入交接物）[C13] | worker | 运行时 | 7b 只核交接物摘要 | 运行保留 |
| 登记第 4 项：未读其 dev 输出的声明 [C02] | P_diff 只训练，不调用预测与评估，不留损失记录 [C14] | 声明由本线在 7b 时出具，依据代码与静态审计 | 不随时刻消失 | 7b | 7b 时出具 |
| 规格第 7 节：每次真实读取都记账，含中断的 [C15] | 访问日志的意向条与结果条；追加前的摘要与末条编号、追加后的摘要 [C16] | 执行方在 W4、W15（日志权限方追加） | 追加的那一刻（之后别的线追加会改变摘要） | 统筹在交付时核执行方读数 | 启动时由执行方采集 |
| 00:49 第 2 条第 4 个条件：每次启动计数，论文计数 [C17] | 每次启动在规范根下留下的 `public/LAUNCH_ID` 尝试标记 [C18]，以及回执状态 | supervisor 第 1 步 | 运行时 | 7b 汇编时清点 | 运行保留 |
| 00:49 第 2 条第 5 个条件：替身上两次启动摘要逐位相同 [C19] | 演练比较文件，三个系统 R1 与 R2 交接物摘要相同 [C20] | CL449 演练 | 已存在 | 本线已核摘要 | 已有 |
| O2 封存边界：封存后去读权限、摘要推送时间戳 [C05] | 改 000 [C10]；三份 SEAL 与交接物摘要的推送提交号 | supervisor；推送由执行方在 W16 | 推送之前封存物不动 | 统筹核推送报告 | 运行后由推送采集 |
| 规格第 5 节：绑定实际运行环境 [C21] | 绑定里的 runtime 字段（torch、CUDA、numpy、GPU 名称、线程、CUBLAS 设置）；worker 核对 [C22] | 执行方写进绑定，绑定摘要进放行与回执 | 启动前 | W2 预检 | 启动时由执行方采集（绑定文件留存） |
| 输入身份 | 回执里六个输入文件的摘要，只在等于绑定值时写出 [C23]；H5 摘要只在 SUCCESS 写出 [C24] | supervisor 第 6 步；worker | 运行时 | 7b 汇编 | 运行保留 |
| 机器标识与部署字节 | 241 主机名、代码目录 38 个文件摘要对冻结清单、`nvidia-smi` | 执行方 W0、W5 | 启动前 | 统筹 | 启动时由执行方采集 |
| 登记第 11 项：封存次序 [C03] | 本运行只管盲终拟合这一段：放行时刻、三张回执的发布槽时刻、推送提交时刻 | 执行方汇总 | 运行后 | 7b | 运行保留，次序表 7b 汇编 |

没有“拿不到”的行。只在启动时刻存在的四行（访问记录的摘要与编号、运行环境、机器标识与部署字节、推送）都写进了放行单的执行步骤。[N02]

```claims
C01 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 290 | contains "盲终拟合与无标签套用入口的版本及 SHA-256"
C02 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 291 | contains "已封存的 P_diff 参数"
C03 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 298 | contains "封存次序的记录"
C04 | sha | T5\cl439_heldout_blind_final_fit\out\SPEC_HELDOUT_BLIND_FINAL_FIT_v0_2.md | 032201e7e82d70e27cc6e5dc94ecb1335199d2fc0821520760307448984eb252
C05 | line | T5\cl445_gate_spec_v0_2_survey_wayformer_plan\RULINGS_2026-11-21_0008_wayformer_womd_o2_o4.md | 13 | contains "封存后去掉读权限；摘要推送时间戳"
C06 | sha | T5\cl448_rulings_o4_reader_supplement_blind_fit\RULINGS_2026-11-21_0049_o4_and_womd_module.md | 2b6b0194814f12a18696693cd648e102a0168c838f65c5fc992e3289b5a353b3
C07 | line | T5\cl449_heldout_blind_fit_entry\code\cl449\receipt.py | 16 | contains "code_manifest_sha256    : the measured digest of the fixed code list"
C08 | line | T5\cl468_cl449_v5_freeze\GATE_CL449_V5_CODE_FREEZE.md | 6 | contains "8bc12a071cfb9083279758c8e36c1e683a6b35cdc5700e327380e37dc65ec1b2"
C09 | line | T5\cl449_heldout_blind_fit_entry\code\cl449\supervisor.py | 349 | contains "_link_unnamed(pending, 'SEAL.json', seal_rec, 0)"
C10 | line | T5\cl449_heldout_blind_fit_entry\code\cl449\supervisor.py | 362 | contains "os.chmod(sealed, 0)"
C11 | line | T5\cl449_heldout_blind_fit_entry\code\cl449\receipt.py | 3 | contains "The receipt is built field by field from predeclared typed scalars and digests"
C12 | line | T5\cl449_heldout_blind_fit_entry\REPORT_CL449.md | 52 | contains "可观测性夹具 25/25 通过"
C13 | line | T5\cl449_heldout_blind_fit_entry\code\cl449\worker.py | 332 | contains "arrays = seal.handoff_arrays(res, pd)"
C14 | line | T5\cl449_heldout_blind_fit_entry\code\cl449\pdiff.py | 4 | contains "No call to train / fit_and_score / nested / final_policy / predict and no fit log"
C15 | line | T5\cl439_heldout_blind_final_fit\out\SPEC_HELDOUT_BLIND_FINAL_FIT_v0_2.md | 116 | contains "Account for each actual truth access, including interrupted accesses"
C16 | line | T5\cl439_heldout_blind_final_fit\out\SPEC_HELDOUT_BLIND_FINAL_FIT_v0_2.md | 118 | contains "record the post-append digest"
C17 | line | T5\cl448_rulings_o4_reader_supplement_blind_fit\RULINGS_2026-11-21_0049_o4_and_womd_module.md | 22 | contains "每次启动都记入访问记录，并在论文里计数"
C18 | line | T5\cl449_heldout_blind_fit_entry\code\cl449\supervisor.py | 6 | contains "Create RUN_ROOT/public/LAUNCH_ID (the attempt marker"
C19 | line | T5\cl448_rulings_o4_reader_supplement_blind_fit\RULINGS_2026-11-21_0049_o4_and_womd_module.md | 23 | contains "两次的输出摘要须逐位相同"
C20 | sha | T5\cl449_heldout_blind_fit_entry\evidence\evidence_v5r2\REHEARSAL_COMPARE.json | 6520700870a1fc8f5645d8f8340125d6293cef823b3534fa9d06504a92fe30c7
C21 | line | T5\cl439_heldout_blind_final_fit\out\SPEC_HELDOUT_BLIND_FINAL_FIT_v0_2.md | 89 | contains "Bind the actual runtime before the single fit"
C22 | line | T5\cl449_heldout_blind_fit_entry\code\cl449\worker.py | 246 | contains "need(device_name == rt['device_name'])"
C23 | line | T5\cl449_heldout_blind_fit_entry\code\cl449\receipt.py | 18 | contains "input_sha256 entries    : a measured digest only when it equals the bound value"
C24 | line | T5\cl449_heldout_blind_fit_entry\code\cl449\receipt.py | 11 | contains "n6_1se_m, handoff_sha256, h5_sha256 null"
N01 | nocode | 本表的范围与来源
N02 | nocode | 我的判断：没有拿不到的行，启动时刻才存在的项交放行单执行步骤
```
