# Gate S 最小实验链路可执行性（候选，未批准）

状态：`REVIEW_READY_NOT_GATE_F_PASS_NOT_PILOT_AUTHORIZATION`。本文件只覆盖 15-recording
ScenarioNet pilot；不覆盖全量转换、HDF5、训练、confirmation 或 sealed 数据。

## 已绑定且可直接使用

- 名单：`cache_conversion_pilot_manifest.json`，SHA256
  `0b17905e81d720d6a4df52c75164655c38c7b4f2257c28735f26a4a962142835`；CSV SHA256
  `01aa312ee62441249b93f7c915db050c8803ae71f216bab4cc3c4465ebe3b645`。
- 名单为 15 个 recording：train 每个登记层 2 个、development 每层 1 个；五个抽样登记层
  各 3 个。预算记账仍是 split×city 的十层，且 `H_full=H_pilot` 不变。
  CSV 与 extraction allowlist 机械闭合为 134 个 DB shard、14,833,389,568 个未压缩输入字节；
  这些不是输出预算。
- 单 recording 顺序执行；上游公开入口已绑定到 bounded transaction，禁用原 `_tmp`、直接
  `pickle.dump`、覆盖和多 worker。输出为 `published/<recording>/scenarios/*.pkl`、summary、
  mapping、audit 和 recording manifest；失败保留 staging/reservation 并阻断整个 pilot。
- 逻辑硬限：15×8,000,000,000 = 120,000,000,000 字节；单 scenario 512 MiB，summary
  256 MiB，mapping 64 MiB，manifest/audit/control 各有候选限额。不得截断、跳过或换样本。
- 资源模型：CPU、单进程、零并发 recording、无 GPU/CUDA。每次只物化一个 scenario pickle；
  512 MiB 是序列化文件上限，不是已证明的进程 RAM 上限，因此启动时仍须配置操作系统级
  内存观察/停止阈值，而不能把 512 MiB 当 RAM 保证。

## 实际入口

候选调用链为：逐 recording 从登记 manifest 解析其 DB shard →
`get_nuplan_scenarios(data_root, map_root, logs=[recording_id])` →
`run_scenarionet_converter_recording(...)` → patched
`scenarionet.converter.utils.write_to_directory` → bounded adapter。原生
`scenarionet.convert_nuplan` CLI 仍接受任意目录、默认 8 workers 且直接写输出，**不能**作为
本 pilot 启动命令。

## 当前真正阻断启动的项目（按最小充分性）

1. 用户尚未批准 `BUDGET_SEMANTICS_ERRATUM_DRAFT_V0_1.md`。新模式把原物理写前硬界明确改为
   逻辑写前硬界、低水位门和物理占用观测停止；这不是对原冻结条文的等价解释。
2. 候选已给出可批准初值：`stage_planning_charge_bytes=126,000,000,000`（120 GB 逻辑上限
   加 5% 工程 margin）及 `nonwriter_remaining_peak_bytes=4,294,967,296`（4 GiB）。两者是
   保守经验规划和停止阈值，不是 ext4 worst-case 证明；运行后逐 recording 报告实测，超限整 run
   停止，不自动扩容或换样本。旧 122 GB/2 GB 没有沿用。
3. 已实现 hash-bound `gate_s_production_launcher.py`：机械解析 15 recording/134 shard，固定顺序，
   约束所有 temp/cache/Hydra/writer 路径在项目根目录，单进程，16 GiB RLIMIT_AS，任何失败整 run
   停止。候选要求批准后的配置状态和精确配置哈希；当前不会意外启动真实数据。
4. 服务器只读 preflight 已确认 134/134 shard 及字节、maps root 和专用
   `convert_nuplan` Python 3.9 环境；所需包均可发现。为避免 import 可能产生缓存，本轮只做
   package metadata/spec 检查；实际 import 兼容性仍是批准后、任何 DB 打开前的启动 preflight。
5. 真实 120 GB 级 pilot 会写入共享服务器，超出此前 ≤16 MiB 合成许可；必须单独批准确切
   writer root、CPU/RAM/IO 限额、单进程运行时段和保留/停止规则。

步长、名单、筛选和 DB 内容不是这一步的工程自由度；任何 schema/map 缺失均停止全 run，
不自动修改科研设计。

## 最小审批包

一次批准应仅包含：接受该 Gate S 专用预算语义；批准上述两项 planning charge、canonical plan
SHA256 `2807c00f55c2f4ee83fbff6969453a4cea66c845827d5ca9b48fe52b9f27ccf2`；
批准在 `/mnt/disk1/thsxw/unitraj_av2_v1/` 下一个明确的新 writer root 运行 15 个固定 recording，
单进程 CPU、零 GPU，设置 RAM/IO 停止阈值；允许只读打开这 15 个 train/development DB shard
及所需地图。该批准不延伸到其他 recording、confirmation/sealed、HDF5 或训练。
