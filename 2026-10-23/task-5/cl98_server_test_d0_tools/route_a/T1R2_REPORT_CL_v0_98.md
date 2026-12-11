# CL v0.98 路线 A T0＋T1（T1R2）执行报告

结论：**T1 返回 9。导入链这次走通了，`natten` 不再挡路，但有 5 条未匹配的环境观察，imports 检查没有通过。** 例外表是空的，没有填任何条目。一次 SSH，不重试、不发信号、不清理，已停。

**runner 本身退出 1，这是本地缺陷，不是服务器结果。** SSH 退出 0，stdout 完整。runner 判定时写取回文件，路径超过 Windows 260 字符上限而崩溃，所以 `attempt_01` 里没有 `T0T1_R2_JUDGEMENT.json`，`files\t0\` 只有 18 个文件。我没有重连，用同一个判定函数对已取回的 `stdout.jsonl` 离线判定，结果退出 9，放在 `offline_judge_01\`。`attempt_01` 保持崩溃时的样子。

依据：`APPROVAL_NOTE_CL_v0_98_T1R2_line_correction.md`（01a025ae…）、`APPROVAL_NOTE_CL_v0_98_T1R2_D0rev.md`（4bfd924d…）。

## 1. 执行

| 项 | 读数 |
|---|---|
| stdin | `f0c319743878487700a0fdbd855791af84f3aebc605b462c3c0fd2ca7c635738`，与批准相符 |
| 本机时间 | 21:41:00–21:41:32（约 32 s，上限 3,600 s） |
| 服务器时钟 | 开始时 21:37:01 CST，比本机慢约 4 分钟 |
| SSH 退出码 | 0，stderr 0 B |
| stdout | 127 行，2,066,743 B，无不可解析行，末行 `done`，`item_errors` 为空 |
| `remote_completion_unknown` | false |
| T1 | PID 2481864，返回 9，未到等待上限 |
| 部署 | `task_CL98_entry_rev4_t1` 新建，11 个文件逐个回读相符；旧部署未动 |
| 账号 / 主机 / `boot_id` | thsxw / newslab-server243 / `7658771b-7493-4a22-b3c4-0ed353b1a808` |
| GPU | 前后都只有其他账号的两个进程（teacup1117），未触碰，这次运行没有出现在列表里 |

## 2. T0

| 项 | 结果 |
|---|---|
| 与 CL92 比对 | 27 项，全部相同 |
| 首读 | 11 项：解析链 6、路由链 2、可选 3 |
| 缺项 | 无，38 个文件全部读完 |
| `.pth` | 恰好 4 个，purelib 346 条目，扫描完整 |
| 回执 | 第 9–20 批 12 份，SHA 全部等于登记值。内容 SHA 缺项仍保留 |

**5 个新增文件：**

| 文件 | 大小 | SHA-256 |
|---|---|---|
| `unitraj/datasets/types.py` | 3,262 B | `ba69838632f0068e486619a5f692c7cf04c2ae57b5d4d17261163fed2a36d850` |
| `unitraj/utils/visualization.py` | 12,685 B | `55b79348239c39584f79ebde3be220ab4757c659ffe7ec919da517e94c97fe80` |
| `unitraj/models/autobot/__init__.py` | 0 B | `e3b0c442…`（空文件） |
| `unitraj/models/base_model/__init__.py` | 0 B | 同上 |
| `unitraj/utils/__init__.py` | 0 B | 同上 |

`types.py`、`visualization.py` 和本地副本只差行尾（本地 CRLF，统一行尾后字节相同）。三个空文件内容为空，所以没有保存文件（`content_saved` 为 false），SHA 和大小都在。

## 3. rc 9 的报告完整性核验（人工）

| 项 | 结果 |
|---|---|
| 输出完整 | stdout 32,669 B（`d25d693b…`），stderr 0 B，都 `complete`，未到上限 |
| JSON 可解析 | 恰好 1 行 JSON，没有其他行 |
| 配置绑定 | `t1_config.json` `c37be1b4…`，启动器记录相同，取回字节 SHA 相同；`status` 为 `T1_IMPORT_CHECK_ONLY` |
| 环境绑定 | 解释器相符，参数只有 `-B`；`PYTHONHASHSEED=20261006`、`CUDA_VISIBLE_DEVICES=""` 在入口首行和启动器记录中一致；CPU、`server_test`，例外表为空 |
| 入口代码 | 配置里 11 个 SHA 与部署文件相同 |
| 绑定完整性 | `sha_problems` 为空；18 个绑定导入文件全部相符 |
| 运行时 API | 只读了静态字符串 `torch.version.cuda`（12.8），没有调用 CUDA 运行时 API |
| 未批准的环境问题 | 明确存在，5 条，见下 |

**完整性核验通过：这份报告可以作为裁定依据。** 这不等于条目已批准，也不是兼容性结论。

## 4. 5 条环境观察（原样，未判断对错）

| # | 类型 | 模块 | 读数 | 文件 SHA |
|---|---|---|---|---|
| 1 | `metadata_missing` | `lightning_fabric` | 版本属性 2.6.6，元数据无；在 purelib 内 | `548300ef35a4c4cfde13441afe22592a90caf89bee6030595bc299d267916835` |
| 2 | `version_attribute_missing` | `metadrive` | 版本属性无，元数据 0.4.3 | `ca707531ce36f05447e5c89f4507398bfcb11c907b8f613f5849212ba3b50524` |
| 3 | `outside_purelib` | `metadrive` | `/mnt/disk1/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/__init__.py` | 同上 |
| 4 | `version_attribute_missing` | `scenarionet` | 版本属性无，元数据 0.0.1 | `9592c51e3ec5da7c28e0739a8489aa5d3308e0259f226c892e7bbfd644319228` |
| 5 | `outside_purelib` | `scenarionet` | `/mnt/disk1/thsxw/unitraj_av2_v1/repos/ScenarioNet/scenarionet/__init__.py` | 同上 |

每条都有路径和 SHA，证据不缺。完整字段在判定文件的 `t1_environment.raw_issues`。

**其他 8 个关键模块没有观察项，版本属性和元数据一致：** numpy 2.2.6、scipy 1.15.3、torch 2.11.0+cu128、pytorch_lightning 2.6.6、h5py 3.16.0（HDF5 2.0.0）、omegaconf 2.3.1、hydra 1.3.7、torchmetrics 1.9.0。

## 5. 路由

| 项 | 结果 |
|---|---|
| `unitraj` | `__file__` 为空，搜索路径恰为绑定目录一条。namespace 修正生效，不再判根外 |
| 两个全量 `__init__.py` | SHA 相符（`0e80f321…`、`b9f44e55…`），记为刻意不执行 |
| 实际加载的 UniTraj 文件 | 10 个，都在绑定内：`autobot_dataset`、`base_dataset`、`common_utils`、`types`、`models.autobot`、`models.autobot.autobot`、`models.base_model`、`models.base_model.base_model`、`utils`、`utils.visualization` |
| 上次的失败点 | `natten` 这条链这次没有执行，也没有报错 |
| 判定项 | 15 项里 12 项为 true；3 项为 false，都是 rc 9 的直接结果：状态不是 `stopped_after_imports`、`not_continuable` 为 true、有环境观察 |

## 6. 本次不能说明的

- **不是 imports 通过。** 空例外表下 T1 没有通过。
- **不代表兼容、可重复或训练正确。** 没有构造模型或数据集，没有读数据，没有 forward。
- **未读到的依赖仍是未知。** `natten`、`torch_scatter`、`torch_cluster`、`waymo_open_dataset` 在这条路由上没被请求，这不说明它们存在，也不说明 T2 之后不需要。
- **`wandb`、`matplotlib`、`PIL`：** 只能从导入没有报错推断它们能导入，导入报告不记录它们的版本和路径。
- **T1 进程的副作用：** 入口未写未预占，但正常 site、`.pth` 和第三方导入的副作用没有检查，工具不做目录普查。
- **`base_dataset` 与 provenance 副本的等价性：** 留到 T3。

## 7. runner 缺陷

`run_t1_r2.py` 第 323 行把服务器路径拼成文件名保存。`route_a\` 比上次深一层，超过 260 字符。上次工具（少一层目录）没有触发。夹具在 WSL 跑，路径短，也没有测到。

**影响：** 只影响本地保存和判定，服务器侧已完成。证据没有丢，全部在 `stdout.jsonl` 里。

**按批准不改已绑定的 runner。** 重新跑也会被 attempt 检查拒绝（退出 4）。若以后复用这种命名，要先修。

## 8. 证据

目录：`route_a\evidence\t0t1_r2\`。确认前的列示：`route_a\evidence\local_scan\t0t1_r2_scan_20261031T133910.710276.json`。

| 文件 | SHA-256 |
|---|---|
| `attempt_01\stdout.jsonl` | `5879decfdc539161268acd026b0318125ab3df119b75e8eb2c5b9a8f7bdea668` |
| `attempt_01\SSH_EXIT.json` | `a7e14b4c360c1c175b0ff831ab43975112a7d5bb27457ab7a43f36beb497c967` |
| `attempt_01\PAYLOAD.json` | `36f7e3c4ffeaf1ff744534216c2f328bb7aecb534ba7a1237db2b23d245eeb3f` |
| `attempt_01\attempt.json` | `d446372f38424306c3818ef48aa3f63becb34f4b995d03bcc8f5e63bbc4e7b3d` |
| `offline_judge_01\T0T1_R2_JUDGEMENT.json` | `034d5b6c6eb7ac2f167ced9b12dc00b3bad48daf02beb407a1d05bc5ca6f37cf` |
| `offline_judge_01\files\t1.stdout` | `d25d693bcee342489b2b3aadcd0718066b72f43f338cb3d84a5a8a6f211371e0` |
| `offline_judge_01\files\t1_config.json` | `c37be1b446ab0e1ac03443e326cdd2945dc6283844ae4e5d68187b8b8d58728f` |

`offline_judge_01\files\` 的文件名很长，在资源管理器里可能打不开，需要用 `\\?\` 前缀的路径。
