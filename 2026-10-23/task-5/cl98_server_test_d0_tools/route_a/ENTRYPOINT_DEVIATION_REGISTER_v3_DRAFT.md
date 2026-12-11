# 入口偏离登记 v3（CL v0.98 路线 A；DRAFT_NOT_FROZEN）

基础：`cl94_ledger_a_entrypoint_rev\ENTRYPOINT_DEVIATION_REGISTER_v2_DRAFT.md`。**v2 和 v1 中未在下面提到的条目保持不变，原件保留。** 登记不等于批准。上游基准仍是 `train.py`（服务器 0deb418f…），没有修改任何上游文件。依据：`APPROVAL_NOTE_CL_v0_98_routeA_D0pre.md`（dc8fa0db…）第一部分。

## 1. 新增

| # | 项目 | 上游 | 入口 rev4 | 依据 |
|---|---|---|---|---|
| D-38 | AutoBot 固定路由 | `unitraj.datasets`、`unitraj.models` 的 `__init__.py` 全量导入，再按 `model_name` 查表 | `load_autobot_route`：只导入 `unitraj.datasets.autobot_dataset` 和 `unitraj.models.autobot.autobot`。`unitraj.datasets`、`unitraj.models` 是只含搜索路径的 package，路径指向绑定的真实源码目录 | 第 1 点 |
| D-39 | 分派与构造 | `__all__[model_name](config=config, is_validation=val)`；`__all__[model_name](config=config)` | 只接受 `autobot`，其他模型名拒绝（退出码 2）。`AutoBotDataset(config=config, is_validation=val)`、`AutoBotEgo(config=config)`。T1、后续测试和正式训练共用这一条 | 第 2 点 |
| D-40 | 被绕过的文件 | 会执行 | `unitraj/datasets/__init__.py`（0e80f321…）、`unitraj/models/__init__.py`（b9f44e55…）**刻意不执行**；导入前核 SHA，不符就停；SHA 和「deliberately not executed」写入导入报告 `autobot_route.bypassed_init` | 第 3 点 |
| D-41 | 实际构造链绑定 | 无 | 导入前：固定 7 个文件须在 `bound_source_sha256` 内且 SHA 相符。导入后：所有已加载的 `unitraj.*` 模块，须来自绑定树内的绑定文件，否则停。实际加载的模块和 SHA 写入 `autobot_route.loaded` | 第 3 点 |
| D-42 | namespace package 判定 | — | `unitraj` 无 `__init__.py`，不再因 `__file__` 为空判根外。核实际搜索路径恰为绑定的 `unitraj` 目录。空路径、多路径、根外路径、指向根外的链接、根初始化文件出现：都停。不伪造 `__file__` | 第 4 点 |

固定 7 个文件：`datasets/autobot_dataset.py`、`datasets/base_dataset.py`、`datasets/common_utils.py`、`datasets/types.py`、`models/autobot/autobot.py`、`models/base_model/base_model.py`、`utils/visualization.py`。

**没有做的：** 没有安装缺失包，没有缺失模块占位，没有通用依赖加载框架。`natten` 等依赖只是不再被导入。路由内任何真实依赖缺失，仍原样报 `ImportError`，进程结束。

## 2. 这条路由证明什么，不证明什么

**证明：** 分派目标、构造参数和上游 autobot 分支一致；运行时实际执行了哪些文件。

**不证明：** 数值、forward 或训练等价。这些仍由既有 T2–T4 检验。

## 3. H5 读取：两份不同的文件

**训练读 H5 使用原生 `base_dataset`（c190bd89…），与 H5 生产时用的 provenance 副本不是同一份文件。等价性留到 T3 核对。** 本修订不判断两者是否等价。

（provenance 副本的做法见 `cl76_supplement_6_7\deploy\task_CL76_supplement_v1\run_full_autobot_h5.py` 第 81–87 行：用 `sys.modules` 桩包按路径加载。）

## 4. 随修订新增的已知限制

| 项 | 内容 | 影响 |
|---|---|---|
| 子进程 | 只含路径的 package 只存在于当前进程。Linux 默认 fork 会继承；若换成 spawn，子进程会重新走全量 `__init__.py`，遇到 `natten` 就失败 | 入口现有路径未使用 spawn，这里没有在服务器上验证，由 T3/T4 的 `load_num_workers` 实际运行检验。失败方式是报错，不是静默换代码 |
| 检查和 import 之间 | SHA 检查与实际 import 之间存在时间差，导入后的再核对能发现持续存在的变化，发现不了「改了又改回」 | 既有限制，同类 |
| 服务器上未读的文件 | `types.py`、`visualization.py` 和三个空 `__init__.py` 从未在服务器读过。本地测试用的是本地副本 | 下一次 T0 作首读。前两个缺失或读不到都停；三个 `__init__.py` 确认不存在时记录并继续，读不到时停 |
| 其他依赖 | natten 不再是 T1 的阻断项，不等于 T1 会通过。`wandb`、`matplotlib`、`PIL` 等在真实链路上的情况，要到下一次 T1 才知道。上次 traceback 只显示 AutoBot 两个类导入先于 natten 完成 | 下一次 T1 的结果决定 |
| 环境例外 | 例外表仍为空。**没有导入报告，就没有可批准的环境例外条目。** 下一次 T1 若返回 9，整份报告带回再裁定 | — |

## 5. 测试的改动（如实登记）

为使用同一路由，测试替身树改成了真实形状：删除 `unitraj/__init__.py`；两个 `__init__.py` 换成真实字节；新增替身 `autobot_dataset.py`、`autobot/autobot.py`、`base_model/base_model.py`；新增 `wandb` 替身；`MetaDriveType` 替身改为任意属性可读。真实文件放在 `tests/real_chain/`。

`test_entry_never_builds_val` 原来禁止入口出现 `is_validation`。路由必须传这个参数，所以改成：只允许出现一次，值是路由自身的参数，唯一调用点传 `val=False`。
