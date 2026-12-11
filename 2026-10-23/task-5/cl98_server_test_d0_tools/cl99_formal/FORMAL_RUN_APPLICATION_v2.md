# 正式运行申请 v2（2026-11-04，门 3 待用户签定，启动未授权）

申请一次 `formal-s20261006-main` 首种子主运行，rev10 入口、`--mode train`、`run_phase=formal`、目标 100 epoch。门 3 配置签定与服务器部署／启动授权分别处理；本文件与生成的 stdin 均未执行。状态读取、停止请求、恢复和账本变更各自另批。

依据本轮裁定写定 `load_num_workers=2`、`run_wait_s=1814400`；其他参数沿用 `RULINGS_2026-11-03_1758_formal_values.md`。WK r2 结果只用于按既定规则选档。

## (a) 最终完整配置表：供签门 3

### a1. 启动作业与已裁定值

| 字段 | 最终值 |
|---|---|
| `RUN_MODE` | `"train"` |
| `PARENT` | `null` |
| `run_identity` | `"formal-s20261006-main"` |
| `target_epochs` | `100` |
| `samples` | `705832` |
| `batch` | `128` |
| `expected_steps_per_epoch` | `5515` |
| `expected_tail_samples` | `40` |
| `SSH_TIMEOUT_S` | `900` |
| `SETTLE_S` | `3` |
| `stage` | `"autobot_training"` |
| `reservation_bytes` | `4294967296` |
| `deploy_ceiling_bytes` | `268435456` |
| `floor_bytes` | `4000000000000` |
| `ledger.fixed_overhead_bytes` | `0` |
| `account` | `"thsxw"` |
| `hostname` | `"newslab-server243"` |
| `MPS_NAME` | `"nvidia-cuda-mps-server"` |
| `rng_sources` | `["python","numpy","torch","loader_generator","cuda"]` |
| `decisions.others_on_card_policy` | `"continue_disclose"` |
| `decisions.run_wait_s` | `1814400` |
| `decisions.load_num_workers` | `2` |
| `decisions.gpu_allocator_limit_mib` | `null` |
| `decisions.formal_stage_cap_bytes` | `17179869184` |
| `decisions.memory_constraint_f8_3` | `"无主机内存 cgroup 硬限，内存只作观测，OOM 或非零退出按失败处理"` |
| `paths.cache_path` | `"/mnt/disk1/thsxw/unitraj_av2_v1/data"` |
| `paths.deploy_dir` | `"/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL99_formal"` |
| `paths.interpreter` | `"/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python"` |
| `paths.project_root` | `"/mnt/disk1/thsxw/unitraj_av2_v1"` |
| `paths.socket` | `"/mnt/disk1/thsxw/unitraj_av2_v1/runtime/cross_stage_scheduler_v1/scheduler.sock"` |
| `paths.unitraj_root` | `"/mnt/disk1/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch"` |
| `paths.write_domain` | `"/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL99_formal"` |
| `wait.interval` | `1800` |
| `wait.limit` | `86400` |
| `wait.poll` | `1` |
| `wait.sample` | `5` |
| `caps.file_list` | `67108864` |
| `caps.other` | `2097152` |
| `caps.run_output` | `8388608` |
| `gpu_target.bus_id` | `"00000000:01:00.0"` |
| `gpu_target.index` | `0` |
| `gpu_target.logical` | `0` |
| `gpu_target.name` | `"NVIDIA GeForce RTX 5090"` |
| `gpu_target.order` | `"PCI_BUS_ID"` |
| `gpu_target.proc_root` | `"/proc"` |
| `gpu_target.unattributed_mib` | `1024` |
| `gpu_target.visible` | `"0"` |
| `logind.dropin_dirs[0]` | `"/etc/systemd/logind.conf.d"` |
| `logind.dropin_dirs[1]` | `"/run/systemd/logind.conf.d"` |
| `logind.dropin_dirs[2]` | `"/usr/local/lib/systemd/logind.conf.d"` |
| `logind.dropin_dirs[3]` | `"/usr/lib/systemd/logind.conf.d"` |
| `logind.linger_dir` | `"/var/lib/systemd/linger"` |
| `logind.main` | `"/etc/systemd/logind.conf"` |

`wait.interval=1800` 秒、`wait.limit=86400` 秒用于启动前等卡；`wait.poll=1` 秒用于运行等待轮询，`wait.sample=5` 秒为采样间隔。`run_wait_s=1814400` 秒（21 天）只限制检查等待，不是工期承诺或强制终止；`SSH_TIMEOUT_S=900` 秒只限这一次启动 SSH。上述限制不相互替代。

### a2. 入口配置的全部 63 个字段

表值由当前 stdin 中的模板与 common、run 载荷，按未修改的 `job_formal.py:377–393` 规则展开。较长对象逐子字段列在 a3；两份运行时冻结清单的 SHA 按 a4 所列固定规则生成。本表没有代填虚构 SHA。

| 字段 | 最终值 |
|---|---|
| `accelerator` | `"gpu"` |
| `accumulate_grad_batches` | `1` |
| `approved_environment_exceptions` | 见 a3 的 `approved_environment_exceptions` 完整子字段表 |
| `approved_verification_rule_version` | `"__PENDING_DECISION__"`；本次 train 不使用，仅 resume 使用 |
| `bound_import_sha256` | 见 a3 的 `bound_import_sha256` 完整子字段表 |
| `bound_source_sha256` | 见 a3 的 `bound_source_sha256` 完整子字段表 |
| `budget_failure_retention_reserve_bytes` | `67108864` |
| `budget_log_reserve_bytes` | `1342177280` |
| `budget_recovery_copy_reserve_bytes` | `134217728` |
| `budget_reservation_bytes` | `4294967296` |
| `budget_save_hard_limit_bytes` | `134217728` |
| `budget_verification_reserve_bytes` | `16777216` |
| `cache_path` | `"/mnt/disk1/thsxw/unitraj_av2_v1/data"` |
| `checkpoint_monitor` | `null` |
| `controlled_stop` | `{"control_path":"/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL99_formal/control/formal-s20261006-main.stop_request.json"}` |
| `coverage_declared` | `"__PENDING_DECISION__"`；本次 train 不使用，仅 segment 使用 |
| `debug` | `false` |
| `devices` | `[0]` |
| `drop_last` | `false` |
| `entry_code_sha256` | 见 a3 的 `entry_code_sha256` 完整子字段表 |
| `exp_name` | `"cl99-formal-s20261006"` |
| `first_seed_lineage_sha256` | `null` |
| `float32_matmul_precision` | `"medium"` |
| `formal_run_application` | `{"path":"/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL99_formal/frozen/formal_application.json","sha256":"4e3e74bf7d75dcca5faa9d524a9d9d3c1667bb9807eef5568938e941e65a6971"}` |
| `formal_stage_cap_bytes` | `17179869184` |
| `frozen_h_manifest` | `path=/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL99_formal/frozen/frozen_h_manifest.jsonl`；`sha256` 按 a4 生成并回读绑定 |
| `frozen_root_record` | `path=/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL99_formal/frozen/frozen_roots.json`；`sha256` 按 a4 生成并回读绑定 |
| `gpu_allocator_limit_mib` | `null` |
| `interpreter_path` | `"/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python"` |
| `learning_rate` | `0.00075` |
| `ledger_endpoint` | `{"kind":"unix","path":"/mnt/disk1/thsxw/unitraj_av2_v1/runtime/cross_stage_scheduler_v1/scheduler.sock"}` |
| `load_num_workers` | `2` |
| `logger` | `"none"` |
| `lr_scale_with_batch` | `false` |
| `max_epochs` | `100` |
| `method_yaml` | `{"path":"/mnt/disk1/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch/unitraj/configs/method/autobot.yaml","sha256":"df0d98e9554f4d3b0e923e6f021397a6b6c774e47edfef389af3abd074b4ad82"}` |
| `multistep_lr_adapter` | `"drop_verbose_keyword_v1"` |
| `num_sanity_val_steps` | `0` |
| `output_dir` | `"/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL99_formal/formal-s20261006-main"` |
| `parent_roots` | `"__PENDING_DECISION__"`；本次 train 不使用，仅 resume 使用 |
| `precision` | `"32-true"` |
| `preregistered_recovery_reasons` | `["有证据的基础设施中断","checkpoint 完整性故障","与评分无关的入口／运行错误"]` |
| `profiler` | `"none"` |
| `remove_outliers` | `false` |
| `required_process_env` | `{"CUBLAS_WORKSPACE_CONFIG":":4096:8","CUDA_DEVICE_ORDER":"PCI_BUS_ID","CUDA_VISIBLE_DEVICES":"0","PYTHONHASHSEED":"20261006"}` |
| `run_identity` | `"formal-s20261006-main"` |
| `run_phase` | `"formal"` |
| `seed` | `20261006` |
| `seed_policy` | `{"first":20261006,"required_followups":[20261007,20261008]}` |
| `segment` | `"__PENDING_DECISION__"`；本次 train 不使用，仅 segment 使用 |
| `site_pth_bindings` | 见 a3 的 `site_pth_bindings` 完整子字段表 |
| `stage_name` | `"autobot_training"` |
| `stage_test_cap_bytes` | `17179869184` |
| `strategy` | `"auto"` |
| `test_application` | `"__PENDING_DECISION__"`；本次 train 不使用，formal 使用 formal_run_application 替代，entry_config.py:416–420 明定保持 pending |
| `train_batch_size` | `128` |
| `train_roots` | 见 a3 的 `train_roots` 完整子字段表 |
| `train_shuffle` | `false` |
| `unitraj_root` | `"/mnt/disk1/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch"` |
| `upstream_config_yaml` | `{"path":"/mnt/disk1/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch/unitraj/configs/config.yaml","sha256":"d26a1f3fa61130ccc8af1c6e69730dea730ad329347257bc06dc4325cbbb6b2b"}` |
| `use_cache` | `true` |
| `verification_roots` | `"__PENDING_DECISION__"`；本次 train 不使用，仅 resume 使用 |
| `write_domain` | `"/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL99_formal"` |

上述 6 个本次不使用的 pending 字段是原模板及分支规则的原值，不是未裁定的正式运行参数；不更改模板。第一种子本次只运行 20261006，seed_policy.required_followups 是既有后续种子约束，不授权本次额外运行。

### a3. 对象与列表的完整子字段
#### `approved_environment_exceptions`

| 子字段（列表下标从 0 起） | 最终值 |
|---|---|
| `[0].kind` | `"metadata_missing"` |
| `[0].metadata_version` | `null` |
| `[0].module` | `"lightning_fabric"` |
| `[0].real_path` | `"/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/lightning_fabric/__init__.py"` |
| `[0].sha256` | `"548300ef35a4c4cfde13441afe22592a90caf89bee6030595bc299d267916835"` |
| `[0].version_attribute` | `"2.6.6"` |
| `[1].kind` | `"version_attribute_missing"` |
| `[1].metadata_version` | `"0.4.3"` |
| `[1].module` | `"metadrive"` |
| `[1].real_path` | `"/mnt/disk1/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/__init__.py"` |
| `[1].sha256` | `"ca707531ce36f05447e5c89f4507398bfcb11c907b8f613f5849212ba3b50524"` |
| `[1].version_attribute` | `null` |
| `[2].kind` | `"outside_purelib"` |
| `[2].module` | `"metadrive"` |
| `[2].real_path` | `"/mnt/disk1/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/__init__.py"` |
| `[2].sha256` | `"ca707531ce36f05447e5c89f4507398bfcb11c907b8f613f5849212ba3b50524"` |
| `[3].kind` | `"version_attribute_missing"` |
| `[3].metadata_version` | `"0.0.1"` |
| `[3].module` | `"scenarionet"` |
| `[3].real_path` | `"/mnt/disk1/thsxw/unitraj_av2_v1/repos/ScenarioNet/scenarionet/__init__.py"` |
| `[3].sha256` | `"9592c51e3ec5da7c28e0739a8489aa5d3308e0259f226c892e7bbfd644319228"` |
| `[3].version_attribute` | `null` |
| `[4].kind` | `"outside_purelib"` |
| `[4].module` | `"scenarionet"` |
| `[4].real_path` | `"/mnt/disk1/thsxw/unitraj_av2_v1/repos/ScenarioNet/scenarionet/__init__.py"` |
| `[4].sha256` | `"9592c51e3ec5da7c28e0739a8489aa5d3308e0259f226c892e7bbfd644319228"` |

#### `bound_import_sha256`

| 子字段（列表下标从 0 起） | 最终值 |
|---|---|
| `lightning_fabric/connector.py` | `"20029e057d725d42c0daf57ac16d7ac9c24c8a39f08cdeaa1f28a30817a6452d"` |
| `lightning_fabric/plugins/io/torch_io.py` | `"40c114cad1c1c829f51d4fff9626fb7777875bfc671dd64d1c17681acab9f45c"` |
| `lightning_fabric/plugins/precision/precision.py` | `"80c1b205dbdf888fa3ca6fd45dbb82f096165f91007efed8d2430651aa6897a6"` |
| `lightning_fabric/utilities/data.py` | `"7cb74d78e5ea1ae3753ce7d78f88a833d743dc67c5230f93a5c91753905ffcb9"` |
| `lightning_fabric/utilities/seed.py` | `"0e89e77a8f6a0e1718c84c417bfed22bb8932eb26d89165dd3bf9badb03dee00"` |
| `pytorch_lightning/callbacks/model_checkpoint.py` | `"1762212dfbbe68b67e8d0edc698441c31133d0eae7489518002c4a57416a6798"` |
| `pytorch_lightning/plugins/precision/precision.py` | `"9651372ff90383370474c5d0a8c3d0cbff7c19c7fb50608126e71da2cb731c70"` |
| `pytorch_lightning/strategies/single_device.py` | `"c5448852fb1f7db40b100f295cf55d7b9dbc4f2cfb445d1629f4d44a4be57c48"` |
| `pytorch_lightning/strategies/strategy.py` | `"15878959a9d552a5f15fe9ee0cba7ceac65bbf42ffdeef4bd2b6b42d848c1426"` |
| `pytorch_lightning/trainer/connectors/accelerator_connector.py` | `"ec39fac7ea9597a638d982123cdb442494866728b227ea91b70ce304712c702e"` |
| `pytorch_lightning/trainer/connectors/callback_connector.py` | `"e4f2e44de24ebd017a9ead8dd9c0ca33799d31ae7f8a6d4fb3359cbea888afeb"` |
| `pytorch_lightning/trainer/connectors/checkpoint_connector.py` | `"db5f27d87dca3a8db777dfb2ecfb4bce2e763128d6c53663a0916e92b6b76a80"` |
| `pytorch_lightning/utilities/data.py` | `"9da7c23ff296f47ffcce86698788414d3ed7176460beec1a802d38294af5ad39"` |
| `torch/optim/adam.py` | `"7e5c8482c91b88e355a8bdf1d4b1930e8d961fb99f00c2179946b164a03652b6"` |
| `torch/optim/lr_scheduler.py` | `"e5618b99182cb3fcbf6155e5b6f00fd471a0933272db098c375bdb90a64b2084"` |
| `torch/serialization.py` | `"ce5bc5ca6a8faa2b5aee2c72ff1f1d4b02c2a2d82e96886de74ae9fc436a7f67"` |
| `torch/utils/data/distributed.py` | `"95866f953c4d71f5b9cac5d6dafbea641c14de760cca69a2ddde39ff768d73b2"` |
| `torch/utils/data/sampler.py` | `"817f818a4897f0c12569aa88edb951c3d9912cc20b4a47d62bff3b70cadf1ac5"` |

#### `bound_source_sha256`

| 子字段（列表下标从 0 起） | 最终值 |
|---|---|
| `unitraj/configs/config.yaml` | `"d26a1f3fa61130ccc8af1c6e69730dea730ad329347257bc06dc4325cbbb6b2b"` |
| `unitraj/configs/method/autobot.yaml` | `"df0d98e9554f4d3b0e923e6f021397a6b6c774e47edfef389af3abd074b4ad82"` |
| `unitraj/datasets/__init__.py` | `"0e80f3215659857ea89608bbacfd5a1917e890d8a0bd28997efea3eaac065485"` |
| `unitraj/datasets/autobot_dataset.py` | `"620f04d3a80dbb66d6c17bd49f2ec09a80d3c735a2034c20392e14e7b8084a41"` |
| `unitraj/datasets/base_dataset.py` | `"c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3"` |
| `unitraj/datasets/common_utils.py` | `"f26f3866d4058beea7f5f139db572ca0cfdda748b6950f6ae546852876ff1e7a"` |
| `unitraj/datasets/types.py` | `"ba69838632f0068e486619a5f692c7cf04c2ae57b5d4d17261163fed2a36d850"` |
| `unitraj/models/__init__.py` | `"b9f44e55ab7cf669c2e82d8c6d28092249593f34503b45c56cb9b4eeacb7e120"` |
| `unitraj/models/autobot/__init__.py` | `"e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"` |
| `unitraj/models/autobot/autobot.py` | `"ab3e1f1ef9b6859536c90eb6d817a854dd25780f3cc9b27f86cf0c22cb24a431"` |
| `unitraj/models/base_model/__init__.py` | `"e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"` |
| `unitraj/models/base_model/base_model.py` | `"86ff41e6f2826fa075c4543ca590658ca7c0792dd1d7b20f5e3424c15fde2e65"` |
| `unitraj/train.py` | `"0deb418f88847c1cddd04e630124f66c94b258787a1009842f6a2ff8d2fa03e3"` |
| `unitraj/utils/__init__.py` | `"e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"` |
| `unitraj/utils/utils.py` | `"a1e36373ad8509ecbf40999323375c9ecc7017962d60b7f7fd197a3d0ad0523a"` |
| `unitraj/utils/visualization.py` | `"55b79348239c39584f79ebde3be220ab4757c659ffe7ec919da517e94c97fe80"` |

#### `entry_code_sha256`

| 子字段（列表下标从 0 起） | 最终值 |
|---|---|
| `entry_budget.py` | `"54f8e14aa1e5c7351a5028882a961351ca66ecddae17c3916f1804de0e58fadf"` |
| `entry_checkpoint.py` | `"c9ab6d4a26f023afb3ddd7f59bc6f078eb9613efb12c69ed9aea8e1036bfe400"` |
| `entry_config.py` | `"64a30feda386013f578d4cc7db5f25b2eacb790ede8699717bd9081865fdc55b"` |
| `entry_determinism.py` | `"62a54dc1960694a686407b3afe1a95d06b3d95ddeaae0b56e3bd4389ddb0ca5e"` |
| `entry_env.py` | `"9f2eff168408ab4be7d8c76fc34fa4ae418d4111f2946de1a64ff5c5f686c5e9"` |
| `entry_launcher.py` | `"efbefcc96cc3aa4ac6a0834f7d5eca55dd4a7da724d95f37bcd3b7636a403884"` |
| `entry_ledger.py` | `"5a3d366c0061167f4e9a29d427cdbc7a1b45238f720b5b658a28ea7a6f518a7c"` |
| `entry_lr_adapter.py` | `"eff4a9e86df9388795025dac05560312797f2cf0de7dfcf99b7d625f79c61ba0"` |
| `entry_samples.py` | `"24295974a598970de1109a2dc9f94d517c6b73841a5a55cc64399cee468f5452"` |
| `entry_stop.py` | `"6dece0b72b716d36dfab7578ee7e75ed32adfe1fff16b031f84888f02fe303c9"` |
| `entry_verification.py` | `"69327cf2c473ca2aba8fdcc0f1451dc16e9e2c71a16e7a735abe55c7ab3bc3be"` |
| `lineage_check.py` | `"71fa2a11b4aea0ebe4d93bf04659a76e2380672a7b9d0ca53589172d3b390f66"` |
| `train_entry.py` | `"4cb72ba63f6a0a5ef1d23b6c959936ef2eb5afe96509bb0301d9d20330ed3329"` |

#### `site_pth_bindings`

| 子字段（列表下标从 0 起） | 最终值 |
|---|---|
| `files.__editable__.metadrive_simulator-0.4.3.pth` | `"86a1330a188f0fd6b2e5dcbd22cf89f5ce51de77e8cbdcdeda20bed3f0079b97"` |
| `files.__editable__.scenarionet-0.0.1.pth` | `"95ac7af33b6c43de554f70b98cc78a02294eb8fdc58b6ddd542243b02e4cd138"` |
| `files._cuda_bindings_redirector.pth` | `"28d86507e791da835cf8b9dd21fe98b579b77b3ca27e3ad27bae6239bc94f769"` |
| `files.distutils-precedence.pth` | `"2638ce9e2500e572a5e0de7faed6661eb569d1b696fcba07b0dd223da5f5d224"` |
| `purelib` | `"/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages"` |

#### `train_roots`

| 子字段（列表下标从 0 起） | 最终值 |
|---|---|
| `[0].artifact_sha256` | `"0f6540fe243dd08166e2a895f85b325506fcae6a913d11bf77d2d1b64e262486"` |
| `[0].h5_dir` | `"/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0001-autobot-full"` |
| `[0].h_count` | `15772` |
| `[0].max_data_num` | `null` |
| `[0].root_id` | `"train-s02-batch-0001-autobot-full"` |
| `[0].starting_frame` | `0` |
| `[0].train_data_path` | `"data/train-s02-batch-0001-autobot-full/h5"` |
| `[1].artifact_sha256` | `"38ed09cc00e794cb1986c3a13587528a871bcabbe222d9012940e562da60a947"` |
| `[1].h5_dir` | `"/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0002-autobot-full"` |
| `[1].h_count` | `37292` |
| `[1].max_data_num` | `null` |
| `[1].root_id` | `"train-s02-batch-0002-autobot-full"` |
| `[1].starting_frame` | `0` |
| `[1].train_data_path` | `"data/train-s02-batch-0002-autobot-full/h5"` |
| `[2].artifact_sha256` | `"60718cd2d57408239337ff39e9febc63224de95c7ab81712c61fdfb0965ebcaf"` |
| `[2].h5_dir` | `"/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0003-autobot-full-r2"` |
| `[2].h_count` | `37194` |
| `[2].max_data_num` | `null` |
| `[2].root_id` | `"train-s02-batch-0003-autobot-full-r2"` |
| `[2].starting_frame` | `0` |
| `[2].train_data_path` | `"data/train-s02-batch-0003-autobot-full-r2/h5"` |
| `[3].artifact_sha256` | `"19e8ae355554d9c5b461841056af5414a744f1b5f8453eaca19989483d9920e8"` |
| `[3].h5_dir` | `"/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0004-autobot-full"` |
| `[3].h_count` | `33900` |
| `[3].max_data_num` | `null` |
| `[3].root_id` | `"train-s02-batch-0004-autobot-full"` |
| `[3].starting_frame` | `0` |
| `[3].train_data_path` | `"data/train-s02-batch-0004-autobot-full/h5"` |
| `[4].artifact_sha256` | `"12e6bf9a6784efe83833bba313e19f2e6c03fbc1331ccb97f70f9908d5881b5d"` |
| `[4].h5_dir` | `"/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0005-autobot-full"` |
| `[4].h_count` | `34287` |
| `[4].max_data_num` | `null` |
| `[4].root_id` | `"train-s02-batch-0005-autobot-full"` |
| `[4].starting_frame` | `0` |
| `[4].train_data_path` | `"data/train-s02-batch-0005-autobot-full/h5"` |
| `[5].artifact_sha256` | `"6949ea9a724f3640162f4eeff399ef47fbe067e3d43e87109a670fed048aca1f"` |
| `[5].h5_dir` | `"/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0006-autobot-full-r2"` |
| `[5].h_count` | `41600` |
| `[5].max_data_num` | `null` |
| `[5].root_id` | `"train-s02-batch-0006-autobot-full-r2"` |
| `[5].starting_frame` | `0` |
| `[5].train_data_path` | `"data/train-s02-batch-0006-autobot-full-r2/h5"` |
| `[6].artifact_sha256` | `"5d446292ce0b3f89aeb071783a497c9bae90d4e205fe5d4a69f78838947716fd"` |
| `[6].h5_dir` | `"/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0007-autobot-full"` |
| `[6].h_count` | `38063` |
| `[6].max_data_num` | `null` |
| `[6].root_id` | `"train-s02-batch-0007-autobot-full"` |
| `[6].starting_frame` | `0` |
| `[6].train_data_path` | `"data/train-s02-batch-0007-autobot-full/h5"` |
| `[7].artifact_sha256` | `"1ed3a76415789c4c9e6076250f359c291c4a6f20c70e3a0e84342df97b208e68"` |
| `[7].h5_dir` | `"/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0008-autobot-full"` |
| `[7].h_count` | `33590` |
| `[7].max_data_num` | `null` |
| `[7].root_id` | `"train-s02-batch-0008-autobot-full"` |
| `[7].starting_frame` | `0` |
| `[7].train_data_path` | `"data/train-s02-batch-0008-autobot-full/h5"` |
| `[8].artifact_sha256` | `"2dcb76cd108caaabe79b2d69d59cb43ae702c12b23105cf011223aa3adb8af15"` |
| `[8].h5_dir` | `"/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0009-autobot-full"` |
| `[8].h_count` | `35485` |
| `[8].max_data_num` | `null` |
| `[8].root_id` | `"train-s02-batch-0009-autobot-full"` |
| `[8].starting_frame` | `0` |
| `[8].train_data_path` | `"data/train-s02-batch-0009-autobot-full/h5"` |
| `[9].artifact_sha256` | `"1a20998144a0f8da93486a31efb8d4d97c2810f0175deac5c60c45ab71635936"` |
| `[9].h5_dir` | `"/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0010-autobot-full"` |
| `[9].h_count` | `35179` |
| `[9].max_data_num` | `null` |
| `[9].root_id` | `"train-s02-batch-0010-autobot-full"` |
| `[9].starting_frame` | `0` |
| `[9].train_data_path` | `"data/train-s02-batch-0010-autobot-full/h5"` |
| `[10].artifact_sha256` | `"9355374a45d41a55bd33e9bd799b2451373ebba80c93b90cc7417bcc161c41e3"` |
| `[10].h5_dir` | `"/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0011-autobot-full"` |
| `[10].h_count` | `34902` |
| `[10].max_data_num` | `null` |
| `[10].root_id` | `"train-s02-batch-0011-autobot-full"` |
| `[10].starting_frame` | `0` |
| `[10].train_data_path` | `"data/train-s02-batch-0011-autobot-full/h5"` |
| `[11].artifact_sha256` | `"a3a46426b2e636afa3afaa61926c0dc4628d69678d913f10b8c8028d9c30d335"` |
| `[11].h5_dir` | `"/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0012-autobot-full"` |
| `[11].h_count` | `35005` |
| `[11].max_data_num` | `null` |
| `[11].root_id` | `"train-s02-batch-0012-autobot-full"` |
| `[11].starting_frame` | `0` |
| `[11].train_data_path` | `"data/train-s02-batch-0012-autobot-full/h5"` |
| `[12].artifact_sha256` | `"fec0a79cb911902fba6881650ded54025b76cc541f78bf15a2fce6b376511d08"` |
| `[12].h5_dir` | `"/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0013-autobot-full"` |
| `[12].h_count` | `33947` |
| `[12].max_data_num` | `null` |
| `[12].root_id` | `"train-s02-batch-0013-autobot-full"` |
| `[12].starting_frame` | `0` |
| `[12].train_data_path` | `"data/train-s02-batch-0013-autobot-full/h5"` |
| `[13].artifact_sha256` | `"45c39bd1c8f052c40b7cd025c346efb2dfa7ae3b23bcc258ab836a0a0fed1699"` |
| `[13].h5_dir` | `"/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0014-autobot-full"` |
| `[13].h_count` | `35426` |
| `[13].max_data_num` | `null` |
| `[13].root_id` | `"train-s02-batch-0014-autobot-full"` |
| `[13].starting_frame` | `0` |
| `[13].train_data_path` | `"data/train-s02-batch-0014-autobot-full/h5"` |
| `[14].artifact_sha256` | `"d38b6bbf30b4f2e5a80585b23cc323f1cc23b80a4df2e0290f8d9919dd6ec426"` |
| `[14].h5_dir` | `"/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0015-autobot-full"` |
| `[14].h_count` | `43764` |
| `[14].max_data_num` | `null` |
| `[14].root_id` | `"train-s02-batch-0015-autobot-full"` |
| `[14].starting_frame` | `0` |
| `[14].train_data_path` | `"data/train-s02-batch-0015-autobot-full/h5"` |
| `[15].artifact_sha256` | `"2a1ab746d405d59e9707f5b43d71a12387b2762c9e9bf77b8e9dcaff9e60f80d"` |
| `[15].h5_dir` | `"/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0016-autobot-full"` |
| `[15].h_count` | `31464` |
| `[15].max_data_num` | `null` |
| `[15].root_id` | `"train-s02-batch-0016-autobot-full"` |
| `[15].starting_frame` | `0` |
| `[15].train_data_path` | `"data/train-s02-batch-0016-autobot-full/h5"` |
| `[16].artifact_sha256` | `"28bcd6ca64537fa3f3d6a2142aaf1d5adac68f517b90bb34b04491df4f85885b"` |
| `[16].h5_dir` | `"/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0017-autobot-full"` |
| `[16].h_count` | `42567` |
| `[16].max_data_num` | `null` |
| `[16].root_id` | `"train-s02-batch-0017-autobot-full"` |
| `[16].starting_frame` | `0` |
| `[16].train_data_path` | `"data/train-s02-batch-0017-autobot-full/h5"` |
| `[17].artifact_sha256` | `"94e1e48cf90cd4e1413ecfa5fba0962e13a45a51eed778a9610e82a618c7812d"` |
| `[17].h5_dir` | `"/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0018-autobot-full"` |
| `[17].h_count` | `37754` |
| `[17].max_data_num` | `null` |
| `[17].root_id` | `"train-s02-batch-0018-autobot-full"` |
| `[17].starting_frame` | `0` |
| `[17].train_data_path` | `"data/train-s02-batch-0018-autobot-full/h5"` |
| `[18].artifact_sha256` | `"fbc77d8e5537520bab9b34bdfceb6a215d780034481aa07c6ee44ede267f8a2c"` |
| `[18].h5_dir` | `"/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0019-autobot-full"` |
| `[18].h_count` | `37185` |
| `[18].max_data_num` | `null` |
| `[18].root_id` | `"train-s02-batch-0019-autobot-full"` |
| `[18].starting_frame` | `0` |
| `[18].train_data_path` | `"data/train-s02-batch-0019-autobot-full/h5"` |
| `[19].artifact_sha256` | `"7d5f4be2715490cf938d573eddbf6d867988a0c0148c319fcd9a8fe435398d37"` |
| `[19].h5_dir` | `"/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0020-autobot-full"` |
| `[19].h_count` | `31456` |
| `[19].max_data_num` | `null` |
| `[19].root_id` | `"train-s02-batch-0020-autobot-full"` |
| `[19].starting_frame` | `0` |
| `[19].train_data_path` | `"data/train-s02-batch-0020-autobot-full/h5"` |

20 个 train_roots 的顺序与 T8_ROOTS_FINAL.json 完全相同，h_count 合计 705832；每根 max_data_num=null、starting_frame=0。这里只展开本地冻结配置元数据，不读取 H5、file_list.pkl 或样本。

### a4. 冻结文件与 stdin 绑定

| 字段 | 最终值 |
|---|---|
| `stdin_formal.py.SHA-256` | `"91fcfb1f49a43fe131254f76ae60b9abf6760385acbde95c712401e3384cfdbd"` |
| `stdin_formal.py.bytes` | `711941` |
| `formal_application.json.SHA-256` | `"4e3e74bf7d75dcca5faa9d524a9d9d3c1667bb9807eef5568938e941e65a6971"` |
| `formal_application.json.schema` | `"cl99-formal-run-application-v1"` |
| `job_payload.json.SHA-256` | `"847e810e462870c06cabdd811b4337bffe6a1883fb849de03c611b373916d35f"` |
| `frozen_h_manifest.sha256` | 启动时原脚本 read_frozen 生成内容，再以排他写入后的回读 SHA-256 填入 job.json.frozen_sha |
| `frozen_root_record.sha256` | 启动时原脚本 read_frozen 生成内容，再以排他写入后的回读 SHA-256 填入 job.json.frozen_sha |

机器申请仍用既有 schema v1；本 v2 是供用户审阅的申请文本版本。机器申请、作业载荷和部署源码都包含在 stdin_formal.py 内；FINAL_SHA_FORMAL.txt 登记同一 stdin SHA。

冻结清单规则：`remote_formal_start.py:493–529` 在获批启动时按绑定的根顺序读取各根 file_list.pkl，仅提取键与 h5 路径，核 count、键格式、跨根唯一性、h5 路径及 file_list SHA。每根按键排序，以 canonical_row 写 `{root_id,artifact_sha256,h5_name,record_key}` 加换行形成 frozen_h_manifest.jsonl；冻结根记录按同一根顺序写 `{root_id,artifact_sha256,h5_name,file_list_sha256,acceptance}`。`remote_formal_start.py:637–639` 排他写入并回读两份文件，SHA 写入 job.json.frozen_sha，`job_formal.py:383–385` 将其填进入口配置。本轮不执行该步骤，不读取真实训练数据；这两项是获批启动时的生成字段，未在本地得到内容 SHA。

### a5. 裁定与输入依据的完整 SHA-256

| 本地依据文件（相对 task-5） | SHA-256 |
|---|---|
| `plan_2026-10-31_first_training/freeze_candidate/TRAINING_DATA_FREEZE_RECORD_v1_SIGNED.md` | `"ea217f1d46034db3407d9548f6585bebe639621eb64a4f283a37793e32a81416"` |
| `cl98_server_test_d0_tools/tpack_t8r2/T8_ROOTS_FINAL.json` | `"8b6c1a8ad9ce68eb6e216540193e2c8782286b1a6facf4fe9f67251c971a0f67"` |
| `cl98_server_test_d0_tools/tpack_t7r1/APPROVED_ENVIRONMENT_EXCEPTIONS.json` | `"6660749d44be988cb0a89cb1f3d0b74a0386836864d40c3bd935d0be4aa058b0"` |
| `cl98_server_test_d0_tools/route_a/evidence/t0t1_r2/offline_judge_01/files/t1_config.json` | `"c37be1b446ab0e1ac03443e326cdd2945dc6283844ae4e5d68187b8b8d58728f"` |
| `plan_2026-10-31_first_training/PRETRAINING_DECISION_PACK_v6.md` | `"8f85178c5010a77652b6f910bba9d12834141c09ee0945ad9fe2e13ae49a60ae"` |
| `plan_2026-10-31_first_training/RULINGS_2026-11-02_1423_stop_F1facts.md` | `"fbcf92157f1e0bcb4ad395111eef3ac17b3313aeb27c0a727b4ba45505dcd334"` |
| `plan_2026-10-31_first_training/RULINGS_2026-11-02_1410_decision_pack_v1.md` | `"9c4fc84cc090c74da2ae581ab2eb49cdbd9a2a87763ae7547bf4c0aa14ecfe8d"` |
| `plan_2026-10-31_first_training/RULINGS_2026-11-03_1758_formal_values.md` | `"90d61588ef09f95fd1a9908c709f31ac6c10f7ede8da571dd655ddfd34f2d46d"` |
| `plan_2026-10-31_first_training/RULINGS_2026-11-02_0940_v0_revision.md` | `"3dc613374993d50bde6f4808a026bded67071642d4257ec19533d1b7b61d3e3a"` |
| `cl98_server_test_d0_tools/PROMPT_CL_v0_99_FORMAL_local_DRAFT.md` | `"789a5e25a9f51d40c56eba8d56749db738132e813be437d234e0ed423eae22e9"` |
| `cl98_server_test_d0_tools/tpack_wk_r2/STATUS_READ_01_REPORT_WK_r2_CL_v0_98.md` | `"8dbc0df21183020052c6d41acbbaa010f32dda781f49a1e9b9e05888c9cd43ba"` |

WK 报告是本轮 workers 裁定的来源；未修改现有 runner 的 BINDINGS 列表。部署的 rev10 导入闭包 13 个文件的完整 SHA 已逐项列在 a3 的 entry_code_sha256，与 FINAL_SHA_FORMAL.txt 一致。

## (b) 已裁定的全部披露

1. **测试与正式共用 autobot_training 阶段。** 额度 17179869184 B（16 GiB）；能否容纳本次 4 GiB 预占，以正式启动时的实时账本为准，启动工具和作业各核一次。T8 时约 13.87 GiB 的余量是旧快照，WK r2 的结算读数也不是正式启动时的余量。本轮不读实时账本、不改账本。
2. **2.62 GiB 只是主运行根的估算，不是所有占用的合计或上界。** 主根约 2813850000 B，包括 100 份 checkpoint 与根内日志；每次运行预占 4294967296 B，其中日志子预留 1342177280 B 已包含在 4 GiB 内，不另加。其余占用分列如下。

| 另列项目 | 口径 |
|---|---|
| 作业日志 | 部署目录的 job/rows.jsonl、job/stderr.txt、logs/*.stdout 与 logs/*.stderr 随运行时长增长；不包含在 2.62 GiB 内，也不在训练根预占内；本轮不以短测推算其总量。 |
| 历史 HELD | 独立占用，以启动时实时账本核算；不包含在 2.62 GiB 内。失败时本次整笔 4 GiB 预占也保持 HELD，不因进程退出自动当作已释放。 |
| 恢复分支 | 每次另批、新身份、新根、新预占；估算每个新增约 143 MB 一次性部分加剩余 epoch × 约 26.7 MB，若回退到更早 checkpoint 还须计重复 epoch；不包含在主根 2.62 GiB 内。 |

3. **affected_epochs 只映射前 200 次他人上卡观测。** 每次观测仍逐行记入作业日志，映射不是全部受影响 epoch 的完整清单；采样失败只说明那一刻没有读数，不等于没有共卡。
4. **A 的读回只支持这一轮的数据顺序和 checkpoint 状态。** 它不能证明 100 epoch、workers>0 的 rev10 train 流程，也不能证明真实 Lightning 下的受控停止。formal train 与 T8 segment 的恒等子集在 train_shuffle=false 下的相同索引访问，是源码规则和本地替身／夹具测试所支持的范围，不能扩大成上述真实长跑证明。WK r2 对其自身短测流程的证据也不能补作这项证明。
5. **停止请求可能失效。** 现有设计仅在保存、SHA 回读、lineage 与记账完成后的完整 epoch 边界读取有效请求；源码顺序与本地替身测试支持该设计，真实 Lightning 的受控停止尚未实测。请求若失效不能保证按请求停下，不能即时停止或处置卡死。停止请求是另批的服务器写入；本申请不放置请求，也不授予恢复。
6. **等待时限不是强制终止。** run_wait_s=1814400 到时只结束检查等待，不发信号，训练可能继续；SSH 超时或退出也不能证明远端作业已结束。状态不明不第二次启动。
7. **WK 选档结果只能支持 workers>0 快于 0。** 正反顺序的缓存／顺序效应很大，2、4、8 档之间分不出高下；2 是按既定规则选中的档位，不能表述为确定最快。依据 WK r2 报告第 54–71 行。
8. **工期不从短测外推，以第一个 epoch 的实测为准。** 本申请不依据 WK 的短窗口吞吐或 T8 的一轮短测承诺 100 epoch 完成时间；运行检查时限也不是预计工期。
9. **共卡、内存和结束后查卡沿用 17:58 裁定。** others_on_card_policy=continue_disclose；F10 分配器上限为 null；没有主机内存 cgroup 硬限，内存只作观测，OOM／非零退出按失败处理。启动前仍要求空闲卡；结束后仅本作业进程树残留判 own_process→stopped_card，同账号其他进程和其他账号进程按所选策略披露，会话无法读取时按本作业残留处理。

本轮核对范围：本机 WSL Ubuntu-22.04 的真实 /proc，原函数未改、文件读取未替换；结果见 REPORT_CL_v0_99_FORMAL.md 第 9 节。stdin 的构建、绑定 SHA、语法及配置表来源在本机做静态核对，未执行 stdin，未运行真实训练。本申请保留原有真实 Lightning、100 epoch 正式训练及停止行为的证据边界。

门 3：待用户签定上述完整配置与披露。服务器启动授权：未授予。本次交付后停止。
