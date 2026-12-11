# CL v0.98 路线 A 下一次 T0＋T1：部署清单、路径、读取上限、写域（提议，未批准）

与 `READ_WRITE_LIST_T0T1.md`（d9db40a5…）相同的部分不重复。下面只列变化。路径简写同原清单：`P` = `/mnt/disk1/thsxw/unitraj_av2_v1`；`UR` = `P/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch`。

## 变化

| 项 | 上次 | 下一次（提议） |
|---|---|---|
| 部署目录 | `P/code/task_CL98_entry_rev3_t1`（保留不动） | `D2` = `P/code/task_CL98_entry_rev4_t1`，必须不存在 |
| 入口代码 | `rev3\src` | `route_a\rev4\src`，只有 `train_entry.py` 和 `entry_env.py` 变化，其余字节相同 |
| 读取组 `route_chain`（新） | — | `UR/unitraj/datasets/types.py`、`UR/unitraj/utils/visualization.py`。**首读。** 缺失或读不到都停在 T1 之前 |
| 读取组 `route_chain_optional`（新） | — | `UR/unitraj/models/autobot/__init__.py`、`UR/unitraj/models/base_model/__init__.py`、`UR/unitraj/utils/__init__.py`。**首读。** 确认不存在时记录并继续；存在就绑定；读不到时停 |
| 批准行 | `批准 CL v0.98：T0＋T1 服务器执行` | `批准 CL v0.98：路线 A T0＋T1 服务器执行` |
| 本机证据 | `evidence\t0t1\` | `route_a\evidence\t0t1_r2\` |

其余读取（`.pth`、11 个源码、12 份闭合清单、6 份解析链、第 9–20 批回执）、等待上限（SSH 3,600 s，T1 1,800 s）、读取上限、T1 环境变量（`PYTHONHASHSEED=20261006`、`CUDA_VISIBLE_DEVICES=""`）、空的例外表都和上次相同。

**回执照旧读一遍：** 这样 T0 流程不用改，差异最小。它们和 T1 判定无关，第 9–20 批内容 SHA 缺项继续保留，不扩展处理。

## 服务器写入（全部在 `D2` 内，排他创建，不覆盖、不删除）

| 路径 | 写入者 | 权限 |
|---|---|---|
| `D2/` | 远端脚本 | 0755 |
| `D2/` 下入口文件（见下表） | 远端脚本，逐个回读核 SHA | 0444 |
| `D2/t1/`、`D2/t1/t1_config.json` | 远端脚本 | 0755、0444 |
| `D2/t1/t1.stdout`、`D2/t1/t1.stderr` | T1 进程的输出 | 0644 |

**旧部署 `task_CL98_entry_rev3_t1` 和它的 T1 输出不动。** 入口本身不写文件、不预占、不建训练运行根、不连账本。T1 在正常 site 下运行，`.pth` 和第三方导入可能有副作用，不保证整个进程绝对无写入。

## 部署文件（SHA）

| 文件 | SHA-256 | 相对 rev3 |
|---|---|---|
| `entry_budget.py` | `54f8e14aa1e5c7351a5028882a961351ca66ecddae17c3916f1804de0e58fadf` | 相同 |
| `entry_checkpoint.py` | `6bf8061fcef62ae749fa6b2b8326a9aaae5de8e833fe38f88b54539aef3695bd` | 相同 |
| `entry_config.py` | `3378f811878717fc4aa0c9c92c02c8568df2b83aaa8932db21745deaabbffe18` | 相同 |
| `entry_determinism.py` | `62a54dc1960694a686407b3afe1a95d06b3d95ddeaae0b56e3bd4389ddb0ca5e` | 相同 |
| `entry_env.py` | `9f2eff168408ab4be7d8c76fc34fa4ae418d4111f2946de1a64ff5c5f686c5e9` | **已改** |
| `entry_launcher.py` | `efbefcc96cc3aa4ac6a0834f7d5eca55dd4a7da724d95f37bcd3b7636a403884` | 相同 |
| `entry_ledger.py` | `c52d73498ae8632552ec1a6e306e6ea729d85c44f4f29df5fff8a03e81d6c699` | 相同 |
| `entry_samples.py` | `24295974a598970de1109a2dc9f94d517c6b73841a5a55cc64399cee468f5452` | 相同 |
| `entry_verification.py` | `69327cf2c473ca2aba8fdcc0f1451dc16e9e2c71a16e7a735abe55c7ab3bc3be` | 相同 |
| `lineage_check.py` | `71fa2a11b4aea0ebe4d93bf04659a76e2380672a7b9d0ca53589172d3b390f66` | 相同 |
| `train_entry.py` | `f5fe2d229e1a6342fb9256e5df7619df78c7bc7ce9d08628559a13a426a37230` | **已改** |

## 不做

不连账本、不训练、不读数据、不主动初始化 CUDA、不停服、不用 sudo、不发信号、不重试、不清理、不碰其他用户进程、不安装任何包、不处置 `973eb53b…`。
