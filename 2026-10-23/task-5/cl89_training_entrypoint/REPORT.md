# CL v0.89 报告：训练入口与训练外壳本地实现（只本地）

状态：**可审查、可测试的实现候选，不是生产可用的入口。** 全部产出 DRAFT_NOT_FROZEN。不批准训练，不冻结配置，不放行任何门。

**一句话结论：** 入口、lineage、比对、预算守卫和 Landlock 候选都已实现，156 个本地测试和 8 个 WSL 测试全部通过，范围限于替身和夹具。真实 Lightning、真实 H5、GPU 都没有碰。现在入口在 `test` 以外的模式一律拒绝运行，因为账本适配未闭合，37 个字段也仍待裁定。

## 1. 需要你先看的四件事

1. **账本：现有三个阶段都表示不了训练输出。** 绑定版账本第 219–220 行要求阶段上限逐值等于登记值，所以新增阶段要改绑定代码。这要你在第 5 节的选项里裁定，并且阻塞第 7 节「服务器测试」起的所有写入步骤。
2. **学习率里程碑的恢复风险。** 本机 Lightning 2.1.4 源码（只作旁证）显示，epoch 末 checkpoint 保存时调度器还没走这一步。恢复时若丢一步，第 10/20/30/40/50 epoch 的里程碑会全部错后一个 epoch，而且不报错。入口现在遇到错位会停止，这只把静默错误变成停止，并没有修复。真实行为要靠 `SERVER_TEST_PLAN.md` 第 6 步确认。
3. **读 H5 有一条不建布局的路径（选项，未采用）：** `cache_path=<P>/data` + `train_data_path=<占位>/<batch>/h5` + `use_cache=True`。路径是拼出来的，`data_path` 只是占位串，语义上不好看，要你接受。前提 `h5_path` 等于产物路径，本地源码如此，服务器文件未读。详见偏离登记第 3 节。
4. **未用 `ModelCheckpoint`，这是我的实现选择，请审。** 我用公开的 `Checkpoint` 基类子类实现每 epoch 发布，原因和代价见偏离登记 #5。裁定要的是 `monitor=None`、每 epoch 保存、不按 dev 淘汰，行为上满足；但 `monitor=None` 是这个类自己的属性，没有传给 Lightning。

## 2. 依据核对

- **附言** 6a8b4b26…、**提示** 968bf26f…：全 SHA 相符。两份都在 `D:\Codex\2026-10-23\task-5\cl89_training_entrypoint\`；启动指令写的是相对路径，会话工作目录在别处，是定位后核的。
- **提示 §1 全部依据**（6 份裁定、7 份审查清单、7 份上游源码、`base_dataset.py`、账本清单、`ledger_client.py`、`shared_budget.py`，以及 `sources` 列的协议、冻结规格、读取配置等）：全部相符。中途停过一次，恢复时对附言、提示和 6 份裁定重核，仍相符。协议实际目录是 `冻结实验协议与数据边界`。
- **附注的 Landlock 证据**（`supervisor.py` 4c741ed7… 第 102–103、264 行；`CL87_REPORT.md` 第 234、268 行；`poll_001.json`）：已核，与附注一致。
- **裁定冲突：未发现。** 提示内部的差异都已由附言解决，见 `ENTRYPOINT_SPEC.md` §0。
- **一处更正：** 写对照表时读的账本服务端副本（e1c1b551…）不是绑定版本。核对阶段改读绑定版 81af7620…（`SERIAL_CONFIG_C2R_v4_1_B.json` 第 162 行）。

**边界核对（交付前实查）：** 只在 `cl89_training_entrypoint\` 下新建文件。`cl89` 之外比附言新的文件只有 `cl88_1_c2r_tools\evidence\polls\poll_004–007.json`，来自另一处的 C-2 轮询，本任务没有写。UniTraj、`base_dataset.py`、协议目录无变化。没有连服务器，没有安装包，没有用 GPU，没有产生 `__pycache__`。WSL 测试的临时文件在 WSL `/tmp`，已清理（WSL 内 `/tmp/cl89_ll_*` 剩 0 个）。Windows 上的测试临时文件在本会话 scratchpad。

**Wayformer 环境的 pytorch-lightning 2.1.4 只读了源码，没有 import。** 它的 torch 1.12.1 可能在 `Trainer` 初始化时碰 CUDA，这越过「不用 CUDA」的边界，所以没有用它跑。代价是：没有任何真实 Lightning 版本跑过这个入口。

## 3. 裁定 → 实现 → 测试（摘要）

完整表见 `ENTRYPOINT_SPEC.md`，`test_spec_refs.py` 机械核对表里的每个测试名、文件和函数都存在（这个检查抓到过两处写错的函数名）。

| 裁定 | 实现 | 闭合状态 |
|---|---|---|
| 主链（附言 15–16） | 沿 `prev_same_branch` 回溯，只在分支首行跨 `resume_origin` 并核连接处；运行中查前缀，冻结才查 1–100；含 40→30→100 测试 | 逻辑：纯逻辑通过 |
| 环境变量白名单（附言 19） | 21 个预先列明的变量，未设置记 `unset`，不读其它键 | 逻辑：纯逻辑通过 |
| 种子（附言 22） | 只接受三个锁定值；其它种子须给 20261006 的 lineage SHA | 逻辑：纯逻辑通过 |
| 递归比较（附言 26） | 键、类型、数组 / 张量、标量逐位；未知类型算不同，不跳过 | 逻辑：纯逻辑通过 |
| 恢复方案（附言 27） | `RESUME_STATE_PLAN.md`：清单、sampler、generator、worker 各自的方式 | 替身通过；**实际闭合靠服务器恢复测试** |
| 曝光表（附言 28） | 步骤开始时记录，分 rank 落盘，单独汇总；预取不计 | 替身通过 |
| 预算（附言 31–32） | 保存前查预占和全局、写入时硬限与复查、保存后分逻辑 / 分配字节；不接账本，正式运行拒绝 | 夹具通过；**真实接入未闭合** |
| 无验证、无 dev（1357） | 只建训练集，`fit` 不传验证，sanity 为 0，配置出现验证路径即拒绝 | 替身 + 静态检查通过；**访问证据须服务器** |
| checkpoint 与恢复（1357、1409、1417） | 写完核 SHA 才发布并记 lineage；恢复只认已登记、路径 + SHA + 身份 | 替身通过；**Lightning 版本待核** |
| 严格确定性（1403） | 严格模式，不降级，运行前后回读 | CPU 真实 torch 通过；**CUDA 须服务器** |
| 身份清单（1403） | 根 + 产物 + 键；固定序列化；逐根比；真实 `get_data_list` 第 528 行 trace | 真实 `base_dataset.py` 源码 + 替身依赖通过；**真实 H5 未读** |
| Landlock（1409、1417） | 候选，未接入、未部署；白名单校验、干净启动检查、运行时取 ABI | WSL 合成哨兵通过；**服务器未测** |

## 4. 测试结果

全部为「在替身 / 夹具上通过」。输出：`evidence\local_test_output.txt`、`evidence\wsl_landlock_sentinel.out.txt`、`evidence\mutation_check.json`。

| 类型 | 文件 | 数量 | 结果 |
|---|---|---|---|
| 纯逻辑 | `test_lineage.py` 23、`test_samples_config_budget.py` 46、`test_compare.py` 19、`test_static_checks.py` 6、`test_landlock_candidate.py` 7、`test_spec_refs.py` 4 | 105 | 通过 |
| 替身 | `test_flow_standin.py`（替身 Lightning / OmegaConf / h5py，真实 `base_dataset.py` 源码，CPU torch 2.8.0） | 42 | 通过 |
| 夹具（工具） | `test_server_env_read.py`（ssh 全部注入，未连接） | 9 | 通过 |
| WSL | `wsl_landlock_sentinel.py`，合成哨兵 | 8 | 通过 |

**测试是否抓错：** `tests\mutation_check.py` 逐个注入 31 个故障。第一轮漏了 1 个：入口没有真正调用 shuffle trace 的校验时，后面的成员核对会以同样退出码拦下，测试看不出区别。补测试后第二轮 31 个全部抓到。这说明测试对这些故障有效，不说明没有别的缺陷。

**WSL 读数（只属本机）：** 内核 6.18.33.2-microsoft-standard-WSL2，**Landlock ABI 7**。哨兵：先可读 → 受限进程 errno 13 → 限制外仍可读；白名单内对照可读。多余 fd、多余线程、共同父目录都被拒绝。还实测了你指出的边界：施加前打开的 fd 在规则下仍可读，重新打开被拒。

**与服务器的差异：** 服务器 Landlock ABI 4，来源为 10/30 两次运行时探测（`CL87_REPORT.md` 第 234、268 行；`poll_001.json`）；服务器重启或更换内核后须重测。内核 6.8.0-136。WSL 通过不代表服务器。拒绝事件能否被记录：只知道 worker 自己能拿到 errno；ABI 4 低于文档列出审计控制的 ABI 7；`thsxw` 账号读不到系统日志和 dmesg（CL87）。服务器上的记录途径未测。证据组合称「候选证据组合」，**不是全程访问审计**。

**未覆盖：** 真实 H5 读取；任何真实 Lightning 版本（含 `Checkpoint`、`CheckpointIO`、钩子顺序、`train_dataloader`、`lr_scheduler_configs`）；真实 YAML / OmegaConf；真实 AutoBot 模型；GPU、CUDA RNG；确定性算子的真实报错（替身是人为抛错）；多 worker；DDP 实跑（替身只跑 1 rank）；SIGTERM；Landlock 下的真实训练；替身恢复时补调度器步是替身自己的选择，不是证据。

## 5. 账本核对结论与需要裁定的选项

详见 `LEDGER_FIT_REVIEW.md`。现有阶段不能表示训练输出；`commit` 一次预留对应一个产物路径，回滚分支没有对应状态；磁盘门可以直接对应「实时全局空间」。

| 选项 | 要点 | 主要代价 |
|---|---|---|
| A 新增阶段 + 一次预留 | 整个输出目录一次提交 | 改绑定代码并重部署；运行中全额占额度 |
| B 新增阶段 + 每 epoch 一次预留 | 逐个 checkpoint 有记录 | 同样改绑定代码；预留行多 |
| C 账本外独立额度 | 不动账本 | 不满足协议第 121 行字面要求；账本四门看不到这部分 |
| D 走 `external_inflight` 过渡 | 不改守护进程 | 账本里没有训练输出；该字段语义未细查 |

没有实现任何一项，也没有把输出记到 `autobot_h5`。

## 6. 偏离登记 v1 摘要

详见 `ENTRYPOINT_DEVIATION_REGISTER_v1_DRAFT.md`。CL80 #1–#14 逐条写了机制。已有裁定方向的：#5（方向）、#6、D-17 严格确定性、D-18 不建验证集。新增 D-15 至 D-26。登记不等于批准。值得留意的是 D-20（恢复绑定的 hash 组成只见草稿，我按最严处理）和 D-26（曝光表全量体积不小，要计入日志预算）。

## 7. 仍待裁定项

`RUN_CONFIG_TEMPLATE.json` 42 个字段里 5 个已裁定，37 个是待裁定标记，入口拒绝。

**阻塞服务器测试：**
- 账本适配（第 5 节），或获批的测试专用预算后端（也要新代码）。
- `output_dir` / `write_domain`（#1）；各预算字段（数值）。
- `upstream_config_yaml`、`method_yaml`、`unitraj_root`、`bound_source_sha256`、`required_process_env`：待服务器读取后填，其中 `required_process_env` 还要按版本核定。
- 环境只读读取本身：变体 A 还是 B（是否允许 `import torch`），在 C-2 结束后另批。

**阻塞 GPU 试跑：**
- `devices`、`strategy`、`train_shuffle`（#5、#25）；`debug`、`accelerator`（#4）；`precision`、`float32_matmul_precision`（#22）；`logger`（#21）；`profiler`（偏离 #8）；`multistep_lr_adapter`（#23）。
- `use_cache`、`cache_path`、`train_roots`（#7、#9、#10、#11、#12）；`segment`、`coverage_declared`（验收段的范围）。
- 非目标模型依赖的占位范围（偏离 #10）。

**阻塞正式训练：**
- `frozen_h_manifest` 与各根 |H|（训练集冻结）；`train_batch_size`（#15，试跑产出）；`learning_rate`、`lr_scale_with_batch`（#14）；`load_num_workers`（#6）；`drop_last`（#25）。
- `preregistered_recovery_reasons`（1417 第 19 行要求预先规定，内容未定）；恢复 hash 组成（D-20）；是否采用 Landlock 候选及白名单（D-23）。
- 四道门与配置冻结本身。

种子不再整体待核：沿用「20261006 先行，另两种子为必补项」，这不是批准现在训练；每次运行用哪个种子由批准写定。

## 8. 服务器读取工具（未运行）

| 文件 | SHA-256 |
|---|---|
| `server_env_read\stdin_metadata_only.py`（不 import torch） | `1a455037f921c953d1f78fd10ec0efdcdb0e711835caa00ff164127844222efa` |
| `server_env_read\stdin_import_torch.py`（允许 import torch） | `164adab40d6d9a8a8c8f5f2fa68e4ec3bcb60675c5d7ac8a90e6ef656964e410` |

工具未运行。C-2 轮询仍在写文件，按你的决定，这次读取要等它结束后另批。批准行 `批准 CL v0.89：服务器环境只读读取` 是工具里预设的文字，实际批准时要一致。步骤见 `SERVER_ENV_READ_PLAN.md`、`SERVER_TEST_PLAN.md`。

## 9. 全部新文件及其 SHA

共 60 个，不含本报告自身。附言和提示是输入，不是本任务新建。

| 文件 | 字节 | SHA-256 |
|---|---|---|
| `APPROVAL_NOTE_CL_v0_89.md` | 7395 | `6a8b4b26256d5f8ac98b6cb11127978a87576ed8106ebdbf75e6845255b31605` |
| `ENTRYPOINT_DEVIATION_REGISTER_v1_DRAFT.md` | 8467 | `153c3cd77614d2568a9920336b86257906e6945f40b2983f06d3c2795fa79b34` |
| `ENTRYPOINT_SPEC.md` | 25622 | `6c7bba6f0717a904584e891311f14aed35d888127f8bb850b47297359e20bf22` |
| `LEDGER_FIT_REVIEW.md` | 6259 | `079bad9ad2c6c35041cf3678a60213fc2dd8b1b58d9e6bea626c3e4a41349eae` |
| `PROMPT_CL_v0_89_training_entrypoint_local.md` | 17564 | `968bf26fd3bc5040585d177a78f7ae0c85fc8f32576d3bda3f5e17721483ca6c` |
| `RESUME_STATE_PLAN.md` | 6037 | `82c97682ced19f3106c31988f3543327c3bfc48f22bec8f3ce50214e9478423c` |
| `RUN_CONFIG_TEMPLATE.json` | 15469 | `f4d2a4ead001eaf1a6532ede389fb457de902245628e94e9ec367b4db9b7b619` |
| `SERVER_ENV_READ_PLAN.md` | 3655 | `a1a20c052efb57415fa7cebc2d48325aa20b30103a97acc8e788aba75633f8ef` |
| `SERVER_TEST_PLAN.md` | 7371 | `6700fa56fb4d598b1687708555d747aff8fae224bbd995e49ae5f4110f4adee0` |
| `compare_runs.py` | 11003 | `bb2380ab962156d1919f2b150e16cda9d9728a5e2583e3dcc75b227a9c6606b7` |
| `entry_budget.py` | 9523 | `3c01537491af61454fc82be32fa9f30c3e1925533087bea44a4092010cb12ec8` |
| `entry_checkpoint.py` | 11570 | `197402441059206256ba87c8fa40acca9a5a57cc94650ef9bb36d53d9b1fe21d` |
| `entry_config.py` | 21611 | `aced8f94b9f187529877ef668dba6fa7c4738115ac54a7c0e8c96cce29adb067` |
| `entry_determinism.py` | 5931 | `b03962bba78a412718a7873a122594c3bedadb47693c4db7294d8b8f40b815ee` |
| `entry_samples.py` | 11044 | `1898f60a06f187aa41f9431a4d7f75ace3813c0655d3957b1f96a99b68929cbe` |
| `landlock_shell_candidate.py` | 8949 | `7533297d59b44c651ae344b257fef9d2be28d6cc1fdc4a6cc55bfc2a706fdd34` |
| `lineage_check.py` | 18761 | `6a509a4eee8601452bfde583cc75fe062e501cf5efddde2c9b24d55ee51d9baf` |
| `train_entry.py` | 24148 | `7eac31966348de7bdd67fb1e31887943140e6e47a335965fb4f6e6d5a816aab8` |
| `evidence\local_test_output.txt` | 53795 | `257ae75f6a29e9dbff265749826e546edd86d5788945a012458bd6f16b7c980f` |
| `evidence\mutation_check.json` | 5728 | `7d6711f73ce95880b39fa4363f0cceb916dda9267b55c96dc99d04c78e433c60` |
| `evidence\wsl_landlock_sentinel.out.txt` | 1244 | `75f543b0dc4eec5d7fbd5a5b4fa6d5c381ce0be994e803a82c4bb33756ea4b10` |
| `server_env_read\READ_PLAN.json` | 5197 | `40fe630a048d105adda5d54ea85ff1c80faba6cdb02a6b1cf78d2de54e8b78bd` |
| `server_env_read\remote_env_read.py` | 4407 | `cc02220f64c146eae21d05906f0fd4e728179cbd0981352a16746d0243ec6d09` |
| `server_env_read\run_env_read.py` | 7900 | `20c6da97b1316d4c7f1dfd51978f6b7be96106bce217a28b58f08cc5ab47a963` |
| `server_env_read\stdin_import_torch.py` | 9503 | `164adab40d6d9a8a8c8f5f2fa68e4ec3bcb60675c5d7ac8a90e6ef656964e410` |
| `server_env_read\stdin_metadata_only.py` | 9504 | `1a455037f921c953d1f78fd10ec0efdcdb0e711835caa00ff164127844222efa` |
| `tests\fixture_factory.py` | 7341 | `03c2a9f06d0164ee35d2d3bddbda68de7e1650a8a6d2b36538378c64ac757e63` |
| `tests\mutation_check.py` | 8245 | `4d425444545c27f4748c4d0f36f5e1e85cec06eb8706268fe3a48ec066ed97ef` |
| `tests\test_compare.py` | 10243 | `d9dca33367b67bdb53e5d8b8a5a0378d1e454d9baa11dff8cb02723f17632c2e` |
| `tests\test_flow_standin.py` | 26476 | `a61db9f7f41bd44d51d28fa06925a3b6c6ed454d89ba5225cfa0266d89138355` |
| `tests\test_landlock_candidate.py` | 3042 | `5ad9c0e7c9c0bc9d2e017d1b90791dd3000e5b7c8a796d6edefe0cfb6e1dfe64` |
| `tests\test_lineage.py` | 9688 | `cf7c27dd51dcb25471087739d1924824f43d5b8ea70c2df04ee4a8e4e9ba3fc0` |
| `tests\test_samples_config_budget.py` | 19147 | `2df642fe6226b2f3abbf20b3b170de2a27f5ee71c68c8c52d45a7bcbcb73b340` |
| `tests\test_server_env_read.py` | 8188 | `d21f6648c16b759231d9af9c2b3826a3a26e6a6624523429e0294ace77580c5c` |
| `tests\test_spec_refs.py` | 3335 | `e16ac218022e6448a0bc7533e3a3cb1004c6c069f7784019d93abd9ef580e5ea` |
| `tests\test_static_checks.py` | 4624 | `fe530c7a9a5704cfbc4ac72135598c62acf21c9ab87bf948030fb2be659aec87` |
| `tests\unitraj_probe.py` | 367 | `52a77165149a37b6c6abeaaabdc085485ed6f8d8eaaf1a0a8f74a85950dfca4a` |
| `tests\wsl_landlock_sentinel.py` | 8252 | `8fb9ac0746fa36443c98160476331097d7ee0bf9cc4e46cb36619453a4372f1b` |
| `tests\standins\README.txt` | 436 | `921717bba744924535a1337bdec229247adabcd59b1fe50bd482b5b4f3911059` |
| `tests\standins\h5py\__init__.py` | 872 | `1390d26732f3949901bec23bfe099f7ba7e290b15028d454d1e6a8f4e8cf6a93` |
| `tests\standins\hydra\__init__.py` | 229 | `c69b264e01e6b8a741f23a664ab50f4c3fd86a0b26c100dbbbb829a04db4172b` |
| `tests\standins\metadrive\__init__.py` | 16 | `030dc1c21e2be29dd5d9496a723a39361af7821681f2378cf572dfefea4dfca7` |
| `tests\standins\metadrive\scenario\__init__.py` | 16 | `030dc1c21e2be29dd5d9496a723a39361af7821681f2378cf572dfefea4dfca7` |
| `tests\standins\metadrive\scenario\scenario_description.py` | 48 | `420f851fed2ebdb2a131158ff42ce0b93c967b881a15f15fd8bfb4bacb2fb8e5` |
| `tests\standins\omegaconf\__init__.py` | 1036 | `2268268568886a2ee1ecc6e0dbd291b69f4529123309d733c7b8a0583b5e2f6c` |
| `tests\standins\pytorch_lightning\__init__.py` | 7953 | `2d062bcbfbf097ce34043d23fe6f08e0ac6cb841d08e3ad1cff1a243b09a132d` |
| `tests\standins\pytorch_lightning\callbacks.py` | 114 | `ae88c3b3b62562f0e73488917cbb098139bd8398ef135d5cd93fb9fd9f585346` |
| `tests\standins\pytorch_lightning\loggers.py` | 160 | `50f25d0aeec39c4796ef0a0425e46a8e94647ab47ab175a2d3941ae77c368873` |
| `tests\standins\pytorch_lightning\plugins\__init__.py` | 77 | `9cd6fcf4f39b89119cadd53b152c27f2e2ebb721c3872f1f2ff47b04a5646e84` |
| `tests\standins\pytorch_lightning\plugins\io.py` | 80 | `f67c8463e901f09f5c065ced00fbd5458f8c5d11840e7b075e463d3e529c772a` |
| `tests\standins\scenarionet\__init__.py` | 16 | `030dc1c21e2be29dd5d9496a723a39361af7821681f2378cf572dfefea4dfca7` |
| `tests\standins\scenarionet\common_utils.py` | 249 | `c106dbbe43b5a8c061253f933f8e9614c2761f683fe93805090b7e879507d7b4` |
| `tests\standins\tqdm\__init__.py` | 53 | `3d5fe0be8860891093553d04261cc57134e2d08ae7bdd537f740e65bcd4694ad` |
| `tests\standins\unitraj\__init__.py` | 16 | `030dc1c21e2be29dd5d9496a723a39361af7821681f2378cf572dfefea4dfca7` |
| `tests\standins\unitraj\datasets\__init__.py` | 899 | `afe3ac5671fa73eb8125b49897de4d717938be463550870eb7465109dfc64f47` |
| `tests\standins\unitraj\datasets\common_utils.py` | 347 | `2f2ca1210ef050d94b2030141478e664581628811c46870bda6462ae5991f2b8` |
| `tests\standins\unitraj\datasets\types.py` | 52 | `9bf861e1de51d0532bdfaf4edfab25a2f969bdc990cdfdc0aace692cda05f395` |
| `tests\standins\unitraj\models\__init__.py` | 1344 | `0dd59c483bdf79ce582fc4ee48a14816289341603f5f6a3780e20af4347b9049` |
| `tests\standins\unitraj\utils\__init__.py` | 16 | `030dc1c21e2be29dd5d9496a723a39361af7821681f2378cf572dfefea4dfca7` |
| `tests\standins\unitraj\utils\visualization.py` | 74 | `b13ee6d0a269f52e4ba6607ed7ac0bd806fdf29b04adc8a144ab28a253df2fb2` |
