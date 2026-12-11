# CL v0.95 输入清单（确切路径 + 完整 SHA-256）

由 `tools\build_inventory.py` 对本机文件实算。「相符」= 实算值等于括注来源的期望值；「首次登记」= 提示只有前缀或没有期望值。
本机副本的 SHA 只说明这份本机文件；**不说明服务器当前文件**。DRAFT 清单是文件与 SHA 的登记来源，不单独证明当前部署状态；历史预检也不代替未来现场核验（附言第 3 点）。

未使用任何记忆目录中的文件版本。

## A 批准

| 路径 | 字节 | SHA-256 | 状态 | 期望值来源 | 说明 |
|---|---:|---|---|---|---|
| `D:\Codex\2026-10-23\task-5\cl95_0001_residual_acceptance_prep\APPROVAL_NOTE_CL_v0_95.md` | 3,425 | `0495dc0f5a32333b630ba25a30ade3e3d4e4c183733c7e98ae7683c2141787ea` | 相符 | 启动粘贴 |  |
| `D:\Codex\2026-10-23\task-5\cl95_0001_residual_acceptance_prep\PROMPT_CL_v0_95_0001_residual_acceptance_prep_local.md` | 8,196 | `cd82f7518ed7883b2004222b2924cb651e6cafe3302297580028d7673702ae63` | 相符 | 启动粘贴 |  |
| `D:\Codex\2026-10-23\task-5\cl95_0001_residual_acceptance_prep\RULINGS_2026-10-31_0948_cl90_route.md` | 6,590 | `89bb7e1e39d889a147e9c6ba632e0cab977a18961625bd9a8ac2fc926b82ff7d` | 相符 | 启动粘贴 |  |

## B 本批证据

| 路径 | 字节 | SHA-256 | 状态 | 期望值来源 | 说明 |
|---|---:|---|---|---|---|
| `D:\Codex\2026-10-23\task-5\cl90_c2r_0001_readonly_check\CL90_REPORT.md` | 27,561 | `eff77418f16452009a01eb952695c6608c91fbfd8d33c9a6c3cbea4929b11d8f` | 相符 | 提示 §1 |  |
| `D:\Codex\2026-10-23\task-5\cl90_c2r_0001_readonly_check\evidence\check\attempt_01\stdout.jsonl` | 63,882 | `344a3ccf132093f6312fadb9783f15a4f90dc5b7a0998808d448501a139b8eff` | 相符 | CL90 §1.3 | 回执 base64 在第 24 行；只在内存解码 |
| `D:\Codex\2026-10-23\task-5\cl90_c2r_0001_readonly_check\evidence\check\attempt_01\stderr.txt` | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | 相符 | CL90 §1.3 |  |
| `D:\Codex\2026-10-23\task-5\cl90_c2r_0001_readonly_check\evidence\check\attempt_01\PAYLOAD.json` | 21,390 | `b70d910ce0ca7bc6c564c71d0814844f0c06f68c5d9fe7759f030a0799eac144` | 相符 | CL90 §1.3 |  |
| `D:\Codex\2026-10-23\task-5\cl90_c2r_0001_readonly_check\evidence\check\attempt_01\attempt.json` | 544 | `848ac9097945c9a741d37cfd77a00306373f753f38887d17e180719e51b6ebc8` | 相符 | CL90 §1.3 |  |
| `D:\Codex\2026-10-23\task-5\cl90_c2r_0001_readonly_check\evidence\check\attempt_01\SSH_EXIT.json` | 1,893 | `4bf2ce84b826ca6bb1517de80fe842a7faa1f49ea218f6d3a304288cccf017b7` | 相符 | CL90 §1.3 |  |
| `D:\Codex\2026-10-23\task-5\cl90_c2r_0001_readonly_check\evidence\check\attempt_01\stdin.sha256` | 65 | `ce083fa129bd212db8809b47350e5f2a2e7d6ab2cf20fb7778b56df6dc1ed469` | 相符 | CL90 §1.3 |  |
| `D:\Codex\2026-10-23\task-5\cl88_1_c2r_tools\STAGE_C_RUN_REPORT.md` | 25,865 | `307af6c5513dad9c82f8e4c2d8a03e3fddeed75a862dc6d566d75db24ef96c3e` | 相符 | 提示 §1 |  |
| `D:\Codex\2026-10-23\task-5\cl87_c2_0003_readonly_check\CL87_REPORT.md` | 47,473 | `235272e45c57d3c0ff53baa91b6c54188196186f850f0f004aa094e905e44c0d` | 首次登记 | — | 只用于 oomd 配置的历史读数（测试计划风险项） |

## C 配置

| 路径 | 字节 | SHA-256 | 状态 | 期望值来源 | 说明 |
|---|---:|---|---|---|---|
| `D:\Codex\2026-10-23\task-5\cl88_1_c2r_tools\config\SERIAL_CONFIG_C2R_v4_1_B.json` | 109,118 | `0dc9a6528161def3216bc3e011b4660b24007f50f4ace45e236d458fcfe0b9e2` | 相符 | 提示 §1 | 草稿的底；不改 |
| `D:\Codex\2026-10-23\task-5\cl88_1_c2r_tools\record\RESUME_EXCEPTION_RULING_dev-v1_c2r.json` | 6,035 | `8280ade7a5c42681e9fdfd2d25c9006d0f72b4095d6ca00929a7b8d4182e4224` | 相符 | 提示 §1 | accept_residual 路径不读它（只在 run 的 start_problems 读） |

## D 登记来源（不证明当前部署）

| 路径 | 字节 | SHA-256 | 状态 | 期望值来源 | 说明 |
|---|---:|---|---|---|---|
| `D:\Codex\2026-10-23\task-5\cl83_driver_v4_1\PAYLOAD_MANIFEST_v4_1_DRAFT.json` | 3,961 | `4e340c5c3054299192ab6f12d4dc059add9c1387ae8a56e6f38562283ca6ca79` | 首次登记 | — | 提示只给前缀 4e340c5c；status DRAFT_NOT_FROZEN |
| `D:\Codex\2026-10-23\task-5\cl83_driver_v4_1\DIFF_serial_driver_v4_to_v4_1.diff` | 26,178 | `d623d149df356f7e0e8cf812bfdeed3a653e15716b3299bf196bd7391ee5540b` | 首次登记 | — | 只作对照，比对另由 AST 切片完成 |
| `D:\Codex\2026-10-23\task-5\cl83_driver_v4_1\STAGE_A_REPORT_v4_1.md` | 69,161 | `d23c8e2fcf2817efce3e986137557d8ae597d9bd0b212ef5bd243441628abd70` | 首次登记 | — |  |

## E check_code 实际核验的文件

| 路径 | 字节 | SHA-256 | 状态 | 期望值来源 | 说明 |
|---|---:|---|---|---|---|
| `D:\Codex\2026-10-23\task-5\cl76_supplement_6_7\deploy\task_CL76_supplement_v1\base_dataset_provenance.py` | 55,011 | `8eb457b6c74432e0a992d125aae9375d0746180d1aaba9bca5834ae65d3427b6` | 相符 | DRAFT 清单 code_files | check_code；配置 code_sha256 与清单一致 |
| `D:\Codex\2026-10-23\task-5\cl76_supplement_6_7\deploy\task_CL76_supplement_v1\d_parent.py` | 17,776 | `1f6d777b9ee3aa4209fa339c72ee06cd87f7e4d3b70b94a34e184410fbe7dc03` | 相符 | DRAFT 清单 code_files | check_code；配置 code_sha256 与清单一致 |
| `D:\Codex\2026-10-23\task-5\cl76_supplement_6_7\deploy\task_CL76_supplement_v1\dev_filter_confirm.py` | 7,039 | `c2751410426a99b5e2aec662c993fe33d1d4b9b117ccf32d4ead0cde76608dc0` | 相符 | DRAFT 清单 code_files | check_code；配置 code_sha256 与清单一致 |
| `D:\Codex\2026-10-23\task-5\cl76_supplement_6_7\deploy\task_CL76_supplement_v1\expected_set.py` | 20,358 | `99d29000aa949bea1eeae9c390687d0066cce1cbe7fb19af2a8e2484a08f0568` | 相符 | DRAFT 清单 code_files | check_code；配置 code_sha256 与清单一致 |
| `D:\Codex\2026-10-23\task-5\cl76_supplement_6_7\deploy\task_CL76_supplement_v1\ledger_client.py` | 2,311 | `b048aabe884bdafe7c627fd6a7977b5b8f7bd74296b0bc255b14cc11296b2805` | 相符 | DRAFT 清单 code_files | check_code；配置 code_sha256 与清单一致 |
| `D:\Codex\2026-10-23\task-5\cl76_supplement_6_7\deploy\task_CL76_supplement_v1\run_full_autobot_h5.py` | 18,427 | `e7f999e01b81b05f3f9ed730a1b226de112078fe29493c7157bdab6b36f23e0f` | 相符 | DRAFT 清单 code_files | check_code；配置 code_sha256 与清单一致 |
| `D:\Codex\2026-10-23\task-5\cl83_driver_v4_1\serial_driver.py` | 102,583 | `4ef75682df94664a36b240d25438eba19868f3da462b02ad60da1b2997d4fd70` | 相符 | DRAFT 清单 code_files | check_code；配置 code_sha256 与清单一致。本地副本取 cl83；提示所写 cl76 目录中的同名文件是 v4（567968a6），不是 v4.1 |
| `D:\Codex\2026-10-23\task-5\cl76_supplement_6_7\deploy\task_CL76_supplement_v1\shared_budget.py` | 2,474 | `69d650f2bc327bb638a092f662dfe29052483f15addf8ccb8d01ba40d3d973b4` | 相符 | DRAFT 清单 code_files | check_code；配置 code_sha256 与清单一致 |
| `D:\Codex\2026-10-23\task-5\cl76_supplement_6_7\deploy\task_CL76_supplement_v1\supervisor.py` | 15,003 | `4c741ed77d90312e10b6d3931385c454e6e43a47d3aef5fbcd1109e042f1f97f` | 相符 | DRAFT 清单 code_files | check_code；配置 code_sha256 与清单一致 |
| `D:\Codex\2026-10-23\task-5\cl76_supplement_6_7\deploy\task_CL76_supplement_v1\v4_rules.py` | 12,155 | `a3b31653b8baf6aecfeb82dc18ef8eba4b692b32aa49e958b5c68eba6f24b30b` | 相符 | DRAFT 清单 code_files | check_code；配置 code_sha256 与清单一致 |
| `D:\Codex\2026-10-23\task-5\cl76_supplement_6_7\deploy\task_CL76_supplement_v1\verify_full_h5.py` | 14,079 | `a379a0df8cab35e55349d0c0a9ea12d9e2db5384afd5122731984a881d4ee3dd` | 相符 | DRAFT 清单 code_files | check_code；配置 code_sha256 与清单一致 |
| `D:\Codex\2026-10-23\task-5\readonly_consumer_binding_20261026\originals\project\unitraj\datasets\common_utils.py` | 19,831 | `f26f3866d4058beea7f5f139db572ca0cfdda748b6950f6ae546852876ff1e7a` | 相符 | 配置 code_sha256（清单 server_resident_bound_not_deployed 同值） | check_code 第 271 行在 unitraj_root 下核，不在 code_dir；服务器路径 /mnt/disk1/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch/unitraj/datasets/common_utils.py |
| `D:\Codex\2026-10-23\task-4\task_C_v1_2\code\cross_stage_ledger.py` | 31,938 | `81af76204a029a9087e50259e3514367269a92a02352af6714000d22322e0d8f` | 相符 | 配置 cross_stage_ledger_sha256 | check_code 第 274 行在 c_dir 下核；服务器路径 /mnt/disk1/thsxw/unitraj_av2_v1/code/task_C_cross_stage_ledger_v1_2/cross_stage_ledger.py |
| `D:\Codex\2026-10-23\task-5\cl83_driver_v4_1\APPROVAL_NOTE_CL_v0_83.md` | 2,031 | `6e37ea53d586446378b633a08251c3e27aa600d288e5cb510aad7ee1baea87f8` | 相符 | DRAFT 清单 ruling_files | check_code 不核；代码目录 14 文件的其余 3 个，列出以闭合 15 项清单 |
| `D:\Codex\2026-10-23\task-5\cl83_driver_v4_1\PROMPT_CL_v0_83_driver_v4_1_local.md` | 4,981 | `de68bee7da311f307cc97d652b82852cc0f00fb2e342ef4664e3640a9411c152` | 相符 | DRAFT 清单 ruling_files | check_code 不核；代码目录 14 文件的其余 3 个，列出以闭合 15 项清单 |
| `D:\Codex\2026-10-23\task-5\cl83_driver_v4_1\ruling\RESUME_EXCEPTION_RULING_dev-v1.json` | 2,662 | `790968edfb041654115b2aabc2b6454abe0a433ecac21092aa5b7db2ced12d87` | 相符 | DRAFT 清单 ruling_files | check_code 不核；代码目录 14 文件的其余 3 个，列出以闭合 15 项清单 |

## F 实际部署报告（历史写入与核验记录）

| 路径 | 字节 | SHA-256 | 状态 | 期望值来源 | 说明 |
|---|---:|---|---|---|---|
| `D:\Codex\2026-10-23\task-5\cl83_3_stage_b\STAGE_B_REPORT.md` | 28,941 | `c22a1792e8357546d5f2e47087ee5f26672dbb98b4964ae8610900bd85a77039` | 首次登记 | — | 代码目录的实际部署：退出码 5，14 文件 + ruling/ 已写入，0444；未覆盖当前状态 |
| `D:\Codex\2026-10-23\task-5\cl83_stage_b\STAGE_B_REPORT.md` | 18,014 | `01a31cd619d2b0da970f870c631c9884c0ac7e2543c6cce35e53e84a6e6b903d` | 首次登记 | — | 退出码 3，部署前被拒，未写入；不是部署依据，列出防混淆 |
| `D:\Codex\2026-10-23\task-5\cl88_1_c2r_tools\STAGE_B_DEPLOY_REPORT.md` | 7,199 | `cb402d0039bce975109a1994b14e8af20281c73811c6f8e6ce0b65fffd0c92d3` | 相符 | 提示 §1 | 配置 0dc9a652 的部署；代码目录只读核对 |
| `D:\Codex\2026-10-23\task-5\cl88_1_c2r_tools\PREFLIGHT_REPORT.md` | 68,414 | `7cdcca06aa462c7bfdd97c656571c2080838632528b26afa463b30efc2075cc5` | 首次登记 | — | 10-30 历史实测（代码目录、common_utils、ledger、0001 输入）；不代替未来现场核验 |
| `D:\Codex\2026-10-23\task-5\cl75_driver_v4\STAGE_B_REPORT.md` | 38,493 | `8fc978f18b9b70bc25f93640d1b5b7311f2d5b4c5826845d71fd853fab161ee0` | 首次登记 | — | v4 目录与 inputs/ 的部署；0001 的 manifest 仍读该目录 |

## G 先例

| 路径 | 字节 | SHA-256 | 状态 | 期望值来源 | 说明 |
|---|---:|---|---|---|---|
| `D:\Codex\2026-10-23\task-5\cl75_driver_v4\stage_b3\STAGE_B3_REPORT.md` | 24,665 | `9393c3c9dc808167e713a28a8d3b9119e816410057f590643024ed116491963b` | 相符 | 提示 §1 |  |
| `D:\Codex\2026-10-23\task-5\cl75_driver_v4\stage_b3\B3_PREP.md` | 9,003 | `f100d27b3892d7b3e8c80bfbdd0b93e5278f970f8f64e1e1b2e105f2248648e7` | 相符 | B-3 报告附录 A |  |
| `D:\Codex\2026-10-23\task-5\cl75_driver_v4\stage_b3\remote_stage_b3.py` | 12,111 | `2091ea420e9180f55334501de35b7413a55388ffd06af7243abf77d9fa3757f9` | 相符 | B-3 报告 §1 |  |
| `D:\Codex\2026-10-23\task-5\cl75_driver_v4\stage_b3\run_stage_b3.py` | 6,573 | `63662b663b34e7dd3af6af3ee5e9f2d1d71c26743f187c521743701b74ca444c` | 相符 | B-3 报告 §1 |  |
| `D:\Codex\2026-10-23\task-5\cl75_driver_v4\stage_b3\evidence\files\acceptance\ACCEPTANCE_b7e7505aaaf54087aa1aa77c625496bf.json` | 2,653 | `e85e1ae175bd13d5e2876556f6be3e5ae2c8d5ce79a23d923f615a14a857d40d` | 相符 | B-3 报告 §11；提示前缀 e85e1ae1 | ACCEPTANCE 记录（本地解包副本；服务器路径见 §报告） |
| `D:\Codex\2026-10-23\task-5\cl75_driver_v4\stage_b3\evidence\files\acceptance\b7e7505aaaf54087aa1aa77c625496bf\run-1793167860839823478\ACCEPT_RESIDUAL_REPORT.json` | 10,890 | `a37050c6e96aa59ba2739836b6cdd3e10bcf2436c12326e2fff468972939dab5` | 相符 | B-3 报告 §10 |  |
| `D:\Codex\2026-10-23\task-5\cl75_driver_v4\stage_b3\evidence\files\acceptance\b7e7505aaaf54087aa1aa77c625496bf\run-1793167860839823478\plan_accept_expect.json` | 3,801 | `246747501db65ca4ad01e4f6c5e065c09df5f1426ccf6db67e1bf7fde6a4f7e2` | 相符 | B-3 报告 §10 |  |
| `D:\Codex\2026-10-23\task-5\cl75_driver_v4\stage_b3\evidence\files\acceptance\b7e7505aaaf54087aa1aa77c625496bf\run-1793167860839823478\plan_accept_verify.json` | 2,201 | `1bdbf7679fe88285b689af7c6f9b84b3bead228e6ccf96748a0001122a9eed1c` | 相符 | B-3 报告 §10 |  |
| `D:\Codex\2026-10-23\task-5\cl75_driver_v4\stage_b3\evidence\files\acceptance\b7e7505aaaf54087aa1aa77c625496bf\run-1793167860839823478\supervisor_receipt_accept_expect.json` | 4,565 | `587aeae47c1d399f36a384860dcc68691f0d883d0f54bfda38d1fdaef7aeaea3` | 相符 | B-3 报告 §10 |  |
| `D:\Codex\2026-10-23\task-5\cl75_driver_v4\stage_b3\evidence\files\acceptance\b7e7505aaaf54087aa1aa77c625496bf\run-1793167860839823478\supervisor_receipt_accept_verify.json` | 5,328 | `bb6caa61faf0b1c59944cb32ad17b40b2473e1be10653b313c9c1cd01fd04ca4` | 相符 | B-3 报告 §10 |  |
| `D:\Codex\2026-10-23\task-5\cl75_driver_v4\stage_b3\evidence\files\acceptance\b7e7505aaaf54087aa1aa77c625496bf\run-1793167860839823478\expected_set.json` | 10,784,923 | `28c539f09a57f9365d3bb68955101edb28d14e704ff17ee1cffbaebb55b680ca` | 相符 | B-3 报告 §10 |  |
| `D:\Codex\2026-10-23\task-5\cl75_driver_v4\stage_b3\evidence\files\acceptance\b7e7505aaaf54087aa1aa77c625496bf\run-1793167860839823478\verification.json` | 33,309 | `43ad5e4262211653831fcc65c2134d130c83cce57f3b92060654fd101102cb93` | 相符 | B-3 报告 §10 |  |
| `D:\Codex\2026-10-23\task-5\cl75_driver_v4\stage_b3\evidence\files\serial_config_v4.json` | 93,139 | `0fb017ff90be8f529b45283915c0c7e8d6a1308428351d98028096a5634d01c3` | 相符 | B-3 报告 §1 | v4 配置 |
| `D:\Codex\2026-10-23\task-5\cl75_driver_v4\serial_driver.py` | 84,076 | `567968a686765a4173adb3b8790b2ba998790c137edfbf161379917ecbcdfdd4` | 相符 | B-3 报告 §1 | v4 驱动，只作比对 |
| `D:\Codex\2026-10-23\task-5\cl75_driver_v4\local_ledgers.py` | 3,847 | `5bbefd804630fb17317ac8af953d51f242658328df33f39a9a78a9e49fc2ed85` | 首次登记 | — | 本地登记簿工具（不部署；本次不运行） |
| `D:\Codex\2026-10-23\task-5\cl74_contract_revision\ACCEPTANCE_LEDGER.jsonl` | 2,412 | `5645758136ac7e27fccc542969e2c5ec5aa616f95615430e93d9d72db5a8c500` | 相符 | B-3 报告附录 A | 本地登记簿；本次只读。相符表示 1 行，尚无 0001 |

## H 契约

| 路径 | 字节 | SHA-256 | 状态 | 期望值来源 | 说明 |
|---|---:|---|---|---|---|
| `D:\Codex\2026-10-23\task-5\cl74_contract_revision\H5_CONTRACT_REVISION_v0_74_APPROVED.md` | 29,847 | `b1022060a1adb66e87be511e8bb704ac4bda384154d34aaae02ff974ccd0f005` | 相符 | 提示 §1 |  |

## I 第 0001 批输入的本地副本

| 路径 | 字节 | SHA-256 | 状态 | 期望值来源 | 说明 |
|---|---:|---|---|---|---|
| `D:\Codex\2026-10-23\task-5\cl76_supplement_6_7\deploy\task_CL76_supplement_v1\inputs\batch1_scene_manifest.json` | 586,625 | `cdc893d8d862e0c0224993ea69060e9d707f1621917e90cb878f1527bc76656d` | 相符 | 配置 sequence[0001].scene_manifest | 服务器路径 code/task_CL75_h5_serial_v4/inputs/batch1_scene_manifest.json |
| `D:\Codex\2026-10-23\task-5\cl76_supplement_6_7\deploy\task_CL76_supplement_v1\inputs\a_ego_exclusions.json` | 3,492,871 | `069876ae391810d09f870e395c4d6a3ddc20057494f9c11a6162c590e464d979` | 相符 | 配置 a_ego_exclusions |  |
| `D:\Codex\2026-10-23\task-5\cl61_h5_contract\stage0\evidence\association\train-s02-batch-0001.cbound.json` | 1,558,498 | `9bdb210eee7f55beab58562a9a1703c501fb7b58114f5b8cdd1541cc7363d965` | 相符 | 配置 sequence[0001].start_tokens |  |
| `D:\Codex\2026-10-23\task-5\task_D_v0_27_production_contract\operations\production_bundle\inputs\355221cd865cfa03fc1959d44a4547501b1d8643c67dc0c5a2a7b20bedcc8fb3\train_anchors_stride_02s_cap500.csv.gz` | 12,751,778 | `355221cd865cfa03fc1959d44a4547501b1d8643c67dc0c5a2a7b20bedcc8fb3` | 相符 | 配置 sequence[0001].a_targets |  |
| `D:\Codex\2026-10-23\task-5\readonly_h5_four_indices_20261027\originals\data\scenarionet\train-s02-batch-0001\dataset_mapping.pkl` | 56,668 | `ddd3190c8f4d74f481e69cc07fd2ebbc8397edb70cf0384b26448f4a48cac30d` | 相符 | 配置 sequence[0001].dataset_mapping |  |
| `D:\Codex\2026-10-23\task-5\cl63_serial_driver\batches_1_5\BATCH1_INPUTS.json` | 2,232 | `595e6111e7bfb876bf050e74438bcbb0da23c67f461f1bb8552a7fff820e5ba9` | 相符 | 配置 sources |  |
| `D:\Codex\2026-10-23\task-5\task_D_v0_27_production_contract\operations\production_bundle\E\code\corrected_target_gate.py` | 10,681 | `dee552547910bbef51bc5eaf9fd0af4edcf87139862304a186fa20021a10d14f` | 相符 | 配置 checker_sha256 | 检查器本地副本 |

## J 只在服务器上、本机无副本（SHA 是记载值，未在本任务核验）

| 项 | 服务器路径 | 记载 SHA-256 | 记载来源 |
|---|---|---|---|
| close_receipt（本批） | `/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0001/run-1793357096154027779/BATCH_RECEIPT.json` | `c8a2e2e08e4bf44a468ed1373bce69beb8943194e3dbad649d78ace16e6af8f1` | CL90 第 23 行路径；第 24 行 base64 解码 SHA 相等（不落盘） |
| WRITE 时检查计划 | `/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0001-autobot-full/checker_plan.json` | `7e71010ca16f0c9d18a8b41f05df88f3c5256b9af2d95d223aaf486e1b7fff22` | CL90 第 34 行全文（10-31 09:27 读） |
| 产物 identities.json | `/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0001-autobot-full/identities.json` | `33374d6d80b8e4d59a6d26a0b16877f5f8001e55f946b90ed4942444c166f237` | checker_plan.json 记载；文件本身未读过 |
| 产物 0.h5 | `/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0001-autobot-full/0.h5` | `0f6540fe243dd08166e2a895f85b325506fcae6a913d11bf77d2d1b64e262486` | checker_plan.json 记载；未与现存文件比对 |
| 批 6 样本 H5（签名参照） | `/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0006/autobot_sample/0.h5` | `98aca37d6712c67d78e04cbe40d8e35174652e7a2c00f58aa67bd5c9fbe994c3` | 配置 |
| 批 6 样本 file_list（签名参照） | `/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0006/autobot_sample/file_list.pkl` | `0efa6ca1495165660564ebe756c265c16c8568f27cc5196ec9d0af6e3a9838a2` | 配置 |
| 1,416 个场景文件 | `由 batch1_scene_manifest.json 逐行给出路径与 SHA` | `（manifest 逐行）` | expected_set.py 第 197 行与检查器第 59 行各核一遍 |

合计本机 62 项：不符 0，首次登记 9。
