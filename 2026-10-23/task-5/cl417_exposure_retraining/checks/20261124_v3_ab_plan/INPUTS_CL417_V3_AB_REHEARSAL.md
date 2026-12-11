# CL417 M_X v3 A/B 本地方案输入清单
Tier 1 - 输入误绑会把其他版本的结果用于本候选。按逐文件摘要复核。
Action: none

以下路径相对 `D:/Codex/2026-10-23/task-5`。摘要核验为本地只读。候选和训练入口为方案对照原件，取证时的具体实验室运行包另行绑定。

| 引用 | 用途 | 文件 |
|---|---|---|
| [C01] | 裁定 | `GATE_CL417_V2_FINISHED_AND_AB_PLAN.md` |
| [C02] | 核对纪律 | `cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md` |
| [C03] | W4–W8 正式顺序 | `cl613_cl417_cl612_gate/WALK_CL417_v3_MY_20261124.md` |
| [C04] | 首批记录与逐轮比较证据字段 | `cl613_cl417_cl612_gate/EVIDENCE_CL417_v3_MY_20261124.md` |
| [C05] | 候选交付与现场缺口 | `cl613_cl417_cl612_gate/codex_repair_20261124/DELIVERY_CL417_WATCHER_v5r3.md` |
| [C06] | v2 终态和进程观测回报 | `cl417_exposure_retraining/checks/20261124_v2_terminal_readonly/REPORT_CL417_V2_TERMINAL_READONLY_r2.md` |
| [C07] | v2 终态原件，供 v2/v3 审计 | `cl417_exposure_retraining/checks/20261124_v2_terminal_readonly/records/terminal.json` |
| [C08] | v5r3 候选历史冻结清单 | `cl613_cl417_cl612_gate/codex_repair_20261124/FINAL_INPUTS.sha256` |
| [C09] | v5r3 watcher 原件，A 对照 | `cl613_cl417_cl612_gate/codex_repair_20261124/watch_241_v5r3.py` |
| [C10] | v5r3 候选安装器，对照 | `cl613_cl417_cl612_gate/codex_repair_20261124/package_final/install_watch5_241.sh` |
| [C11] | 候选四入口字节绑定 | `cl613_cl417_cl612_gate/codex_repair_20261124/package_final/SCRIPT_SHA256.json` |
| [C12] | v5r3 包内 M_X v3 start，A 生产基线 | `cl613_cl417_cl612_gate/codex_repair_20261124/package_final/scripts/00000000_04_00.0/cl417-mx-s20261007-v3/start_241.sh` |
| [C13] | 候选字节、语法与卡门夹具回执 | `cl613_cl417_cl612_gate/codex_repair_20261124/final_package.txt` |
| [C14] | 实际本机错卡拒绝回执 | `cl613_cl417_cl612_gate/codex_repair_20261124/card.txt` |
| [C15] | v5r3 watcher 替身回归判决 | `cl613_cl417_cl612_gate/codex_repair_20261124/final_regression/verdict.txt` |
| [C16] | v5r3 候选历史修补计划 | `cl613_cl417_cl612_gate/codex_repair_20261124/PLAN.md` |
| [C17] | job 再查卡门与 launcher 调用 | `cl417_exposure_retraining/launch/job_formal_local.py` |
| [C18] | 候选部署清单中的 launcher 原件 | `cl417_exposure_retraining/entry_rev11_cl612_r3/src/entry_launcher.py` |
| [C19] | 候选部署清单中的 r3 train_entry 原件 | `cl417_exposure_retraining/entry_rev11_cl612_r3/src/train_entry.py` |
| [C20] | 候选部署清单中的受控停止原件 | `cl417_exposure_retraining/entry_rev11_cl612_r3/src/entry_stop.py` |
| [C21] | CL612 的 r3 版本与 CPU 排演对照说明 | `cl417_exposure_retraining/REPORT_CL417_CL612_MEASURED_INIT_REFIT.md` |
| [C22] | r3 入口在 CPU 上的已有排演输出 | `cl417_exposure_retraining/checks/20261123_cl612/records/revtest_02_output.txt` |
| [C23] | I1–I9 及 X1 正式判定器定义 | `cl417_exposure_retraining/checks/20261123_cl613/compare/judge_init_records_cl612_r3.py` |

旧 WALK 的 v5r2 start 和 v5r3 最终 start 是不同字节。可抵扣的证据按实际执行范围引用。v5r3 start 自检表内的 job、launcher、r3 入口分别对应 C17、C18、C19，受控停止代码对应 C20。[C03][C11][C12][C17][C18][C19][C20]

## 待绑定的演练输入

| 待核项 | 冻结前需要的原件 | 缺项处置 |
|---|---|---|
| 实验室节点 | 独立 Linux 主机或 VM 名称，镜像和内核，GPU UUID、型号、BDF、索引、总显存、驱动，Python、CUDA、torch、Lightning、项目依赖的实际版本和摘要 | 保留 A 正向及 B GPU 待核。历史错卡记录仅证明拒绝分支。[C03][C14] |
| 隔离与记录 | 私有文件系统、进程和 GPU 设备范围的清单及隔离检查，专用账户、独立命名空间与 cgroup，护栏的绝对入口和 SHA | 保留隔离和进程身份待核。[C01][C02] |
| 影子运行包 | 与候选逐项差异表、影子 watcher/start/配置、payload/job/应用清单，合成 H5、列表、冻结清单、模型输入形状和依赖来源。证据中签名约束与本地夹具的适配需经过复审 | 保留卡门到正式形状交接和真实模型首批待核。遇到绑定拒绝保留原输出。[C03][C04][C12] |
| 用例及观察器 | `rehearsal/preflight_ab.py`、`rehearsal/observe_ab.py`、`rehearsal/judge_ab.py`、`rehearsal/cases_ab.json` 的绝对路径、SHA、运行入口和预先冻结的预期。当前为计划名，实际路径和 SHA 待定 | 未绑定前保留各行验收为待执行。[C01][C02] |
| 时间和空间 | 实验室预约、实际可见空闲空间、合成输入大小、各端写入预算、状态文件保存上限、GPU 时间上限和退出验证的操作者 | 将实测值与方案上限核对后交统筹裁定。[C01][C12][C19] |

本清单可随方案提交。未来执行前冻结完整输入散列和生成回执、输出目录、尝试标识及缺项处置。生产身份和 v2 终态仅作审计链输入，影子运行使用单列的合成数据和身份。[C01][C02][C07]

```claims
C01 | sha | GATE_CL417_V2_FINISHED_AND_AB_PLAN.md | 3df8a836da710a36e90c4be75410f376b90720901073db7438d40df1d660f0e1
C02 | sha | cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C03 | sha | cl613_cl417_cl612_gate/WALK_CL417_v3_MY_20261124.md | 411471eaf101cc5f474808bb532034a4d4cb59decdddc6859fd0617c7a017ae3
C04 | sha | cl613_cl417_cl612_gate/EVIDENCE_CL417_v3_MY_20261124.md | 87be06be576d583f5cae72c79727973839b3db9ee93ec23110b51ce49a73bcbf
C05 | sha | cl613_cl417_cl612_gate/codex_repair_20261124/DELIVERY_CL417_WATCHER_v5r3.md | 22213049b0f9dfc12d9ca3b1d6ebf4b2c8512def6a84841e628bbdf63dd44d1e
C06 | sha | cl417_exposure_retraining/checks/20261124_v2_terminal_readonly/REPORT_CL417_V2_TERMINAL_READONLY_r2.md | 2bbbe3efbc93ba039d233e1f34c019efa6d1999ff9f07ab8179863bf29f13a94
C07 | sha | cl417_exposure_retraining/checks/20261124_v2_terminal_readonly/records/terminal.json | 0105fc461562d03a95837f71df551b4d76f235924e429ae989ec363c40e96ebd
C08 | sha | cl613_cl417_cl612_gate/codex_repair_20261124/FINAL_INPUTS.sha256 | 23d2635d0bf280a85e036733d0b7e4f78d2f7d5788b552e9de48a967eac23262
C09 | sha | cl613_cl417_cl612_gate/codex_repair_20261124/watch_241_v5r3.py | 9b5b5a5a4c3751f9eefc0d03d6dfea362080398f7418a249c090bc683064c3e5
C10 | sha | cl613_cl417_cl612_gate/codex_repair_20261124/package_final/install_watch5_241.sh | e596f224be1ade04855cb0ceb91456221aec82005df652c9da57254077e80803
C11 | sha | cl613_cl417_cl612_gate/codex_repair_20261124/package_final/SCRIPT_SHA256.json | 40faf538eae0d588a9cf0d0cdb32253ee1dc2ef72258a7f566d8e801e598de3c
C12 | sha | cl613_cl417_cl612_gate/codex_repair_20261124/package_final/scripts/00000000_04_00.0/cl417-mx-s20261007-v3/start_241.sh | 06ecde0dd250890df2f48910a9ce98534f0616edb0d1236d271dbdcc4926356b
C13 | sha | cl613_cl417_cl612_gate/codex_repair_20261124/final_package.txt | f62eb2289779ac521f04008fb5c8e6f00316d67c99fca5af5124883976b65b07
C14 | sha | cl613_cl417_cl612_gate/codex_repair_20261124/card.txt | 4daf5d8e63979e17ecb98d443602a13a680d15a1d65d41c4754dd1eb7e56fca7
C15 | sha | cl613_cl417_cl612_gate/codex_repair_20261124/final_regression/verdict.txt | 5c8e2bc5611712c7cf170a617d7a8758735223aba55941608fe4f4c2794532cc
C16 | sha | cl613_cl417_cl612_gate/codex_repair_20261124/PLAN.md | 37371271a7c4027d2e3818df184b55242d72919dde039d7cab998a108959670e
C17 | sha | cl417_exposure_retraining/launch/job_formal_local.py | a85d4d20af7cbe8af762a93c7770564a80494d8bd482c35ac987870bb3f8e533
C18 | sha | cl417_exposure_retraining/entry_rev11_cl612_r3/src/entry_launcher.py | efbefcc96cc3aa4ac6a0834f7d5eca55dd4a7da724d95f37bcd3b7636a403884
C19 | sha | cl417_exposure_retraining/entry_rev11_cl612_r3/src/train_entry.py | c67875a05117c72e4c4f9bf57bcddf7272551c1ba300ddd64da2b4037c0fcd25
C20 | sha | cl417_exposure_retraining/entry_rev11_cl612_r3/src/entry_stop.py | 6dece0b72b716d36dfab7578ee7e75ed32adfe1fff16b031f84888f02fe303c9
C21 | sha | cl417_exposure_retraining/REPORT_CL417_CL612_MEASURED_INIT_REFIT.md | 1286c40b07e7ef804e6390aa605226512eff8ffe7e19cc55cc9604c5ceee989f
C22 | sha | cl417_exposure_retraining/checks/20261123_cl612/records/revtest_02_output.txt | e12aa9297329d3ce3c5a8e566952f32d1176f24a4d1784543b307bf055cbd6cc
C23 | sha | cl417_exposure_retraining/checks/20261123_cl613/compare/judge_init_records_cl612_r3.py | 3adcb225ee8bb42edb91ed86bbd490839ba83a60bcda86d5686480625421c638
```
