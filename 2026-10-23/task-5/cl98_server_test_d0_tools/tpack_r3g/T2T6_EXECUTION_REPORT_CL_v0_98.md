# CL v0.98 T2–T6 服务器执行报告

**结果：整组未完成。** T2、T3 符合预期；`t4-a` 的目标卡检查发现其他账号的 2 个进程，没有启动，整组按批准结束。T4、T5、T6 都没有运行。

依据：`APPROVAL_NOTE_CL_v0_98_T2T6_execution.md`。证据：`evidence\tpack\attempt_01\`。批准范围用完，不续跑、不重试。

## 1. 执行情况

| 项 | 值 |
|---|---|
| SSH | 一次；退出码 0；stderr 0 字节；88 行全部可解析，末行是 `done` |
| 本机时钟 | 2026-11-01 11:09:44 至 11:12:14（约 150 s，远低于 14,400 s 上限） |
| 服务器身份 | `thsxw@newslab-server243`，boot `7658771b-7493-4a22-b3c4-0ed353b1a808` |
| 工具判定 | 退出码 7，停在 `t4-a`，2 步符合预期，共 3 步，取回文件无保存问题 |
| 启动前本机扫描 | VPN 已连接，路由走 VPN，无 SSH 客户端、无指向服务器的进程或连接 |

| 步骤 | 结果 | 返回码 | 耗时（约） |
|---|---|---|---|
| 预检 | 通过 | — | — |
| 部署 14 个文件 | 全部相符，0444 | — | — |
| `t2-trainer`（CPU） | 符合预期 | 0 | 31 s |
| `t3-data`（CPU） | 符合预期 | 0 | 115 s |
| `t4-a`（GPU） | **未启动**，`occupied_other` | 无 | — |
| 其余 7 次 GPU 运行和全部比对 | 未到达 | — | — |

## 2. 停止原因

`t4-a` 的检查结果：

| 项 | 读数 |
|---|---|
| 枚举到的卡 | 只有 1 张：索引 0，总线 `00000000:01:00.0`，`NVIDIA GeForce RTX 5090`，UUID `GPU-504f0769-b94e-4232-054b-4e32ae1ebbbb` |
| 与绑定目标 | 索引、总线、型号相符 |
| 显存 | 13,623 / 32,607 MiB |
| 进程 1 | PID 3709432，uid 1000072，`/mnt/disk1/teacup1117/envs/minddrive/bin/python`，6,046 MiB |
| 进程 2 | PID 3709701，uid 1000072，`/mnt/disk1/teacup1117/carla/CARLA_0.9.15/CarlaUE4/Binaries/Linux/CarlaUE4-Linux-Shipping`，7,325 MiB |

本账号 uid 是 1000090，所以判为其他账号。`t4-a` **没有写配置、没有预占、没有建输出根、没有启动入口。** 没有发任何信号，也没有轮询、重试或换卡。

**本次没有任何 GPU 运行满足启动检查。**

同一路径的进程在 10-31 23:42 的 D0 读数里也有（当时的 PID 是 2510900 和 2511294）。PID 变了，说明进程重启过，但这张卡在两次读数时都被同一路径的程序占用。这些进程是否属于你刚释放占用的那条线，证据里看不出来。uid 和路径都与本账号不同。

## 3. T2、T3 实际证明了什么

**T2（服务器上第一次）：**

- **真实构造：** 真实 `AutoBotEgo` 在 torch 2.11.0+cu128、Lightning 2.6.6 上构造成功。
- **适配器：** 真实 `configure_optimizers()` 经方案 A 成功，`verbose` 问题在服务器上解决了构造这一步。
- **优化器：** `torch.optim.adam.Adam`，`lr=0.00075`，`eps=0.0001`，1 个参数组，状态条目 0。
- **调度器：** 真实 `torch.optim.lr_scheduler.MultiStepLR`，绑在这个优化器上，`milestones=[10,20,30,40,50]`，`gamma=0.5`，`last_epoch=0`。
- **环境表：** 5 条例外全部匹配，没有新问题，没有未使用条目。
- **Trainer：** `precision=32-true`，CPU，`devices=1`，解析无问题。

**T3：**

- **数据集：** 真实构造成功，38,063 个样本。
- **成员：** 与冻结清单集合相同，顺序不同（训练顺序由种子决定），核对通过。
- **绑定：** `artifact_sha256` 是 `5d446292ce0b3f89aeb071783a497c9bae90d4e205fe5d4a69f78838947716fd`，读绑定核对通过；随机打乱记录 1 次，长度 38,063。
- **8 个样本的键：** 依次是 `sample-0-3409-13`、`3430-26`、`3061-2`、`1188-5`、`1314-5`、`3028-15`、`3162-6`、`1968-2`（前缀 `train-s02-batch-0007_`）。

**要明确的一点：T3 没有读过样本张量。** `--stop-after data` 在构造数据集、核成员和绑定后就停，不取批次，`__getitem__` 没有被调用。之前我们一直把 T3 称为“真实读取”，这个说法过宽。它证明的是构造、成员和文件绑定，真实张量读取要到 T4。

**预检的其他收获：**

- **账本：** D0 迁移后的账本服务在 SSH 结束后仍在工作，`status` 可读，两次结算也成功。之前“存活待确认”这一项可以关闭，但这只是本次执行时的读数。
- **`cpu.py` 结构规则：** 两份真实文件都通过（`93354fdda9e4a5868fb4fffec93463ec31766860a206884dde2316d569044370`、`fe76095c841d099b469b91b63c8d19864b4330c97d2084290461ccb61dc38569`）。
- **`nvidia-smi` 查询格式：** 两条查询的真实输出都按预期解析。

## 4. 计费和服务器上的留存

| 运行 | 预占 | 结算 | 状态 |
|---|---|---|---|
| `t2-trainer` | 671,088,640 B | COMMITTED 73,728 B | 令牌 `9699cf48bbe84de4a68b6b224189b09a` |
| `t3-data` | 671,088,640 B | COMMITTED 7,770,112 B | 令牌 `cc43aed3ff8d4abfba855f1ea02683ec` |

- **计费合计：** 7,843,840 B，在 16 GiB 阶段上限内。
- **未新增 HELD：** 本次未启动的运行不新增 HELD。结算值来自两次运行的报告；T3 之后没有再读账本。
- **`973eb53b…` 的既有 HELD：** 预检时仍在，属于别的阶段，没有碰。
- **留在服务器上：** `P/code/task_CL98_entry_rev7_tpack`（代码、配置、冻结文件、日志）和 `P/runtime/task_CL98_tpack/{t2-trainer,t3-data}`。没有清理。

**这组工具不能再次执行。** 部署目录和写域已存在，`t2-trainer`、`t3-data` 身份已用过，本机也已有 `attempt_01`，预检或 runner 都会拒绝。后续怎么走需要新的决定和批准。

## 5. 没有证明的

- **T4–T6 全部：** 真实前向和反向、GPU 确定性、checkpoint 保存和恢复、里程碑、`CUBLAS_WORKSPACE_CONFIG` 和 `CUDA_DEVICE_ORDER` 的实际效果。
- **适配器的调度行为：** 服务器上只验证了构造，没有步进过。
- **T6 判据和 `interval` 的实际行为：** 没有实测。
- **样本张量读取：** 见第 3 节。

这不是通过，也不代表完整 epoch 验收或正式训练批准。

## 6. 绑定（完整值，开工前逐项核对相符）

| 项 | SHA-256 |
|---|---|
| 附言 | `6217f10085d573b166b0eb8f2a102acadc926c1e99ebf861dec23cb3714ef156` |
| 申请 v4 | `3ab4ca4309b774458e1a0051e0339202efe53a04c2e610026ef94d2d5792c8d6` |
| 读写清单 | `c969b5db85303f102d942525a5b3781f9d464e9f7e61b03d6e66131ec39c8c3c` |
| 交付清单 | `cfb9cdf2f809b50372d0c1b7fe64b5ddabece98ba4136a1e977fce086ce59e1a` |
| 五条例外表 | `6660749d44be988cb0a89cb1f3d0b74a0386836864d40c3bd935d0be4aa058b0` |
| stdin | `1b81487d953b4e7a759980f399dfaf99c0a9c97c5299f93b872394d6e5164b24` |
| `run_tpack.py` | `6e9111bd3d63924f30078d1eb6fe36155dfe7406746b6783fd7e27ac9ec839cd` |
| `remote_tpack.py`（服务器身份行回报相同） | `e72ecea42aabbeb88ca8c0e06988898b8bd852b36436bfa6dfc17162b02a1224` |
| `runner_common_cl98.py` | `651a01377a6fa9b584f564a1fcefbcf8d6ce5c83481d07f80c04d11949bf8303` |
| 运行配置模板 | `08aaae9bc265444daa59719becaf064c6b67d5e1977bd8cbdad42e4701b7c013` |
| 底稿 `tpack_r3` 清单 | `1793fa5c1bd33769fb8eafbbce02adbd9b88b20f88249d556b35fc4c51ad247a` |
| `compare_runs.py` | `9b7b89cae402987851f33df12a0b2bcf426bba74669db3a2a59cc420a390e5c5` |
| `entry_budget.py` | `54f8e14aa1e5c7351a5028882a961351ca66ecddae17c3916f1804de0e58fadf` |
| `entry_checkpoint.py` | `6bf8061fcef62ae749fa6b2b8326a9aaae5de8e833fe38f88b54539aef3695bd` |
| `entry_config.py` | `33a4c933aadf12d3718b56d3103c70ed203eae9ade6144030fcce1ea814d7707` |
| `entry_determinism.py` | `62a54dc1960694a686407b3afe1a95d06b3d95ddeaae0b56e3bd4389ddb0ca5e` |
| `entry_env.py` | `9f2eff168408ab4be7d8c76fc34fa4ae418d4111f2946de1a64ff5c5f686c5e9` |
| `entry_launcher.py` | `efbefcc96cc3aa4ac6a0834f7d5eca55dd4a7da724d95f37bcd3b7636a403884` |
| `entry_ledger.py` | `c52d73498ae8632552ec1a6e306e6ea729d85c44f4f29df5fff8a03e81d6c699` |
| `entry_lr_adapter.py` | `eff4a9e86df9388795025dac05560312797f2cf0de7dfcf99b7d625f79c61ba0` |
| `entry_samples.py` | `24295974a598970de1109a2dc9f94d517c6b73841a5a55cc64399cee468f5452` |
| `entry_verification.py` | `69327cf2c473ca2aba8fdcc0f1451dc16e9e2c71a16e7a735abe55c7ab3bc3be` |
| `lineage_check.py` | `71fa2a11b4aea0ebe4d93bf04659a76e2380672a7b9d0ca53589172d3b390f66` |
| `tpack_compare.py` | `5e651fa6a48e5019b8607dea4b29942bddaa9714c6dd43ec7a0837167dfe2fc2` |
| `train_entry.py` | `c8985f7ed85c6e5f29f0d1fad375f5a3cc66ac70a93ab15d2ccb919471a08a55` |

部署时服务器回报的 14 个文件 SHA 都等于上表。运行配置：`t2-trainer` `f9e625061c3a34233136e80163fb63383a2cbf2ea2992cd1b2e88bdf38dee51c`，`t3-data` `ebfcc0712d26a24a5d468130cec27e65ac651a77c24c185b79201617b885d70f`。`stdout.jsonl` `caec5517b52d6aec86ac509d772bc5c06f515dfcec44add6050854d69e1df9b4`。
