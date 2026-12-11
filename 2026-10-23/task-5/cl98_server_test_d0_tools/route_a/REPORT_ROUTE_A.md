# CL v0.98 路线 A 本地窄修订：交付报告

状态：**可审查的本地候选，只在本机做。** 这部分工作没有连接服务器。新部署目录和下一次 T1 都未批准。D0 第 2 步未批准。

依据：`APPROVAL_NOTE_CL_v0_98_routeA_D0pre.md`（dc8fa0db…）第一部分。

**当前部署和证据都没动：** `rev3`、`run_t0t1.py`、`remote_t0t1.py`、`runner_common_cl98.py`、`d0\` 未改。T0T1 清单 89 项、D0 清单 17 项复核全部相符。修订另存在 `route_a\`。

## 1. 改了什么

入口只改两个文件，其余 9 个部署文件与 rev3 字节相同。差异：`DIFF_rev3_to_rev4_src.diff`。

| 附言要求 | 实现 |
|---|---|
| 1. 专用路由，绕过全量初始化，搜索路径只指向绑定目录 | `train_entry.py` `load_autobot_route`、`install_route_packages` |
| 2. 只接受 autobot，构造参数同上游；所有流程共用 | `only_autobot`；`AutoBotDataset(config=config, is_validation=val)`、`AutoBotEgo(config=config)`；`load_runtime` 是唯一入口 |
| 3. 保留两个 `__init__.py` 的 SHA 证据并注明刻意不执行，绑定实际构造链 | 导入前核 SHA；导入报告 `autobot_route` 记 `bypassed_init`（`deliberately not executed`）、`chain`、`loaded` |
| 4. 修正 namespace package 判定 | `entry_env.py` `unitraj_package_problem`、`package_path_problem`；不设 `__file__` |
| 5. 补反例 | `rev4\tests\test_autobot_route.py`，`route_a\tests\test_t1r2.py` 的 `route` 组 |

下一次 T1 的工具另存为 `run_t1_r2.py`、`remote_t1_r2.py`，从上次的工具复制，差异见两个 `DIFF_t0t1_to_r2_*.diff`。

**没有做：** 没有安装任何包，没有缺失模块占位，没有通用依赖加载框架。

## 2. 附言之外我作的决定（请审）

1. **多读 5 个文件。** 路由实际会执行 `types.py`、`visualization.py` 和三个 `__init__.py`，这些从未在服务器读过。附言说不必为这次修订专门读服务器，所以我没有读，放进下一次 T0 作首读。前两个缺失或读不到就停在 T1 之前。三个 `__init__.py` 确认不存在时记录并继续，读不到时停。
2. **导入后再核一次实际加载的模块。** 附言要求绑定实际构造链。固定清单之外的文件如果被加载（比如上面三个 `__init__.py`），导入后这一步能发现，并要求它在绑定内。
3. **sys.path 上有重复条目也算多路径，直接停。** 比如 `PYTHONPATH` 已含绑定根时。这比严格需要的更保守，但失败方式是明确拒绝。
4. **回执继续读一遍。** T0 流程不改，差异最小。第 9–20 批内容 SHA 缺项仍保留，不扩展处理。

## 3. 测试结果

| 范围 | 结果 | 文件 |
|---|---|---|
| rev4 全部单元测试（Windows，替身第三方包） | 538 项，通过，跳过 6 项 | `test_results\rev4_unittest.txt` |
| T0＋T1 夹具（WSL，私有 tmpfs 和 PID 命名空间，真实远端脚本、启动器、入口） | 91 项，0 失败 | `test_results\remote_fixture_tests.json` |
| runner（桩 SSH） | 43 项，0 失败 | `test_results\runner_tests.json` |
| 变异：路由 | 21 条，拦住 21 条，对照组干净 | `test_results\mutation_route.json` |
| 变异：T0＋T1 远端（WSL） | 36 条，拦住 36 条，对照组干净 | `test_results\mutation_t1r2.json` |
| 变异：runner | 8 条，拦住 8 条，对照组干净 | `test_results\mutation_t1r2_runner.json` |
| 变异：T1 最小路径 A1 | 12 条，拦住 12 条，对照组干净 | `test_results\mutation_t1r2_a1.json` |

**附言要求的反例：**

| 反例 | 怎么测 | 结果 |
|---|---|---|
| 全量初始化文件不得执行 | 两个 `__init__.py` 写哨兵文件。走路由：哨兵不存在。同一棵树普通 import（对照）：哨兵出现 | 通过 |
| 其他模型拒绝 | `wayformer`、`MTR`、`forecast`、`MAE`、`EMP`、`SMART`、`AUTOBOT`、空串，数据集和模型都拒绝，退出码 2 | 通过 |
| 真实依赖缺失仍报 ImportError | 链上文件 `import natten`，或删掉 `wandb`：rc 1，真实报错信息原样 | 通过 |
| 路径或 SHA 不符停止 | 被绕过文件改动或缺失；链上文件改动、未绑定或缺失；链外模块被加载；根 `__init__.py` 出现且不执行；空路径、无路径、多路径、根外路径；package 目录变成指向根外的链接 | 通过 |

**这次用了真实文件：** 上次的夹具用假 `unitraj`，碰不到真实导入链，这是 natten 没被提前发现的原因。这次 `tests\real_chain\` 放的是 T0 取回的真实字节（SHA 有测试核对），加本地副本的 `types.py`、`visualization.py`：

- 真实 `AutoBotDataset`、`AutoBotEgo` 走路由加载成功，加载的正好是预期的 10 个文件，没有 SMART、FMAE、MTR、EMP、Wayformer，`natten` 没被请求。
- 真实 `AutoBotEgo(config=config)` 用真实 yaml 的值构造成功（未做 forward）。
- 经真实启动器跑到导入报告。

**测试过程中查出的问题：**

- **链接缺口（已修）：** WSL 夹具发现，绑定根内的 `unitraj` 目录如果是指向根外的链接，判定不会拦住，因为两边路径解析到同一处。Windows 上不能建链接，这条用例在 Windows 被跳过，靠 WSL 才暴露。已修，并补了 T0 之后才换成链接的用例。
- **两条变异没拦住（已补）：** 路由清单、被绕过 SHA 与 CL92 的比对，第一轮没有测试会失败。已补测试，重跑后拦住。

**跳过的 6 项：** 2 项是路由的链接用例，Windows 不能建链接，同样的场景在 WSL 夹具里测了。另 4 项是 rev3 副本原有的 POSIX 专用用例。

## 4. 没有覆盖的

- **服务器上的真实环境。** 第三方包除 torch、numpy、scipy、matplotlib、PIL 外都是替身，版本也与服务器不同（本地 Python 3.9、torch 2.8 CPU；服务器 Python 3.10、torch 2.11）。真实 Lightning、h5py、metadrive 走这条链的结果未知。
- **下一次 T1 会不会通过。** natten 不再挡路，不等于没有别的缺口。可能返回 0、9 或 1。
- **数值、forward、训练等价。** 留给 T2–T4。
- **`base_dataset` 与 H5 生产时的 provenance 副本的等价性。** 不是同一份文件，留到 T3。
- **没有重跑：** rev3 的整套 `mutation_check.py` 和 3 个 `wsl_*` 脚本（launcher、环境问题、landlock）。入口其余文件字节未变；路由和启动器的衔接由上面的夹具覆盖。
- **SSH 真实断开、服务器上的副作用。** 同上次。

## 5. 交付物

| 文件 | 内容 |
|---|---|
| `ENTRYPOINT_DEVIATION_REGISTER_v3_DRAFT.md` | 偏离登记 D-38 至 D-42、已知限制、H5 两份文件的注明 |
| `READ_WRITE_LIST_T1R2.md` | 部署清单（提议目录 `task_CL98_entry_rev4_t1`）、新增读取、写域 |
| `T1R2_EXECUTION_REQUEST_DRAFT.md` | 下一次 T1 的申请草稿，未批准 |
| `run_t1_r2.py`、`remote_t1_r2.py` | runner 与远端脚本 |
| `FINAL_SHA_ROUTE_A.txt`、`DELIVERY_MANIFEST_ROUTE_A.sha256` | stdin、工具 SHA 和全部文件清单 |
