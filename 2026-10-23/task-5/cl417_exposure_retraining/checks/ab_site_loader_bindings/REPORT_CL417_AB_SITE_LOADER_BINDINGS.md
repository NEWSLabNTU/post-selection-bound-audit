# CL417 场地、合成 H5 与影子包交付
Tier 1 - 本地夹具和证据可以重建。场地或数据绑定错误会使后续单次演练失去证明力。
Action: none

**CPU 缓存读取验证通过，现场和生产维持 HOLD。** 一份合成 H5 在候选绑定的原始缓存读取、shuffle、成员校验和批处理方法上得到 128 条 CPU 首批记录。四个单项反例均命中预先冻结的判据。影子源码、实验室入口、原生观察器和关联检查器已入包，现场序列和场地绑定待确认。[C01][C03][C06][C07][C08][C09]

## 第 0 步与读取边界

派发摘要与委派值、CLAIMS 回执一致，回执末行 `RESULT: PASS`。接受的本地复审、原方案、输入清单与所列 SHA 匹配。按点名源码逐个读取或查 SHA。v5r3 候选 M_X start 的嵌入 payload 与部署摘要核对一致，实际缓存路径的三个上游源码 SHA 相符，程序复制后再次查 SHA。没有打开正式 H5、正式清单、阈值保护资料或签名密钥。[C01][C02][C03][C04][C05][C06][C07][C12]

## 场地核实和人工确认项

已绑定的场地资料为原方案和离线复审，内容给出了必要条件，但未给出获准节点、时段、实验室账号、设备或退出操作者。现有错卡记录仅作拒绝分支证据，241 仅作候选历史对照。本轮没有场地查询、预约或远端请求。原裁定要求单独绑定 A 的真实卡门和 B 的进程内设备映射。[C01][C03][C04][C10]

| 一次确认项 | 请提供可放入场地回执的最小信息 | 覆盖或阻断 |
|---|---|---|
| 节点与时段 | 实验室 Linux 主机或 VM 名称、明确获准起止时间及时区、来源与取样时间、专用账户和退出/核验人 | 缺任一项，单次现场执行待核。当前空闲不足以证明未来使用权。 |
| 卡与运行栈 | GPU 型号、物理 UUID、BDF、索引、总显存、MPS 和计算 PID/属主的读法，外层 NVML PID 与进程命名空间的对应。驱动、内核、Python、torch、CUDA、Lightning、h5py 和绑定依赖的版本及来源 | A 要真实卡门可比，B 要把进程内 CUDA 逻辑设备与实卡相连。设备索引、BDF、容量或 PID 视角不同的情况单列，B 的结果不关闭 A。 |
| 隔离和空间 | PID/挂载/网络命名空间、专用 cgroup、只读源及夹具和可写输出的真实路径，输出文件系统可用字节和观察时间，独立宿主证据盘可用字节，退出/核验途径 | A1/A3 和全部现场回执仍待证。无法确保超时后能查清分离进程时，保持 HOLD。 |
| 完整加载器与影子应用 | 候选摘要对应的 `datasets/types.py`、`utils/visualization.py`、配置 YAML、导入/PTH 绑定、经许可的影子应用和 H5 冻结依据 | B 的真实模型首批和完整 Linux 加载路径待证。位于旧本地测试树的两份源码与候选 pin 不符。[C07][C16][C17] |

场地的时间、操作者和可用空间均尚无现场读数。按原方案，墙钟 60 分钟，其中 CPU 预检 15 分钟，单卡时段 45 分钟。单卡时段分配卡等待 10 分钟、start 30 分钟、watcher 复查 2 分钟、取证 1 分钟、退出 2 分钟。写入预算 6 GiB，包括运行 4 GiB、夹具 1 GiB、宿主回执 1 GiB，宿主额度内留 256 MiB 给退出证据。候选 start 另算**实际运行输出文件系统的可用空间**，扣 4,294,967,296 字节后至少剩 150,000,000,000 字节，所以开始时需至少 154,294,967,296 字节。若审批后的 120 秒观察窗口和短合成 epoch 无法共存，A3 保留待证。[C03][C05][C08][C10][C12]

## CPU 已实测边界与验收

运行使用 Windows Python 3.9.13、NumPy 2.0.2、torch 2.8.0+cpu、h5py 3.13.0/HDF5 1.14.6。原生 Windows 缺 h5py，从官方 PyPI 取得 wheel 后在本包的临时依赖目录离线安装。WSL 前置探查返回权限拒绝，本轮用 Windows CPU 环境完成独立验证。轮子及两份安装记录都有摘要。[C06][C07][C08][C13]

实际调用为 `python -I -B cpu_probe.py`。读取候选内容限 SHA、点名元数据和源码。AST 从经摘要校验的 `base_dataset.py` 保留缓存路径八个原方法，保留原 `AutoBotDataset` 构造器、`is_ddp`、入口 `per_device_batch/build_loader`、原 `entry_samples` 与 `entry_determinism`。使用真实 h5py、NumPy 和 CPU torch DataLoader。训练入口模块、场景加载和模型构造均未运行。选择此局部路径是因为完整依赖链两份源码摘要不符，且完整正式配置和相应 Linux 环境未绑定。[C06][C07][C08][C12][C14]

| 性质、源依据 | 已冻结正例与反例 | 实测结果 |
|---|---|---|
| 索引与 H5 读取。BaseDataset 的 get_data_list、_get_file、__getitem__，候选 shuffle trace | 128 个字符串组名与 `file_list.pkl` 一一对应。单改一个访问组名为不存在 | 正例绑定一轮 128 项 shuffle 和 128 条样本。反例原始 H5 读取报 `KeyError`。[C06][C07][C08][C12] |
| H5 键及首批。BaseDataset 的 collate_fn 和入口 build_loader | 组内十个字段；单删一个样本的 `center_objects_type` | 正例一批 128，索引 0–127，采样值按组名核对。反例在原 collate 报 `KeyError`。[C06][C07][C08][C12] |
| 训练成员。`entry_samples.build_manifest/check_membership` | 清单从生成的预期组键独立建立。单改冻结清单一项组名 | 正例零缺项、额外项和重复项。反例同时识别缺项与额外项。[C06][C07][C08][C12] |
| 文件及依据。`entry_samples.check_read_binding` | 原规则比较真实 H5、pickle 索引和接受依据 SHA。单改冻结 H5 SHA | 正例通过文件字节绑定。反例识别 H5 字节不一致。[C06][C07][C08][C12] |

首批的 H5 单样本规格由生成器定义。浮点 `obj_trajs` 为 `[2,4,29]`、`map_polylines` 为 `[2,3,7]`、`center_gt_trajs` 为 `[2,4]`，均 float32。对应掩码依次为 `[2,4]`、`[2,3]`、`[2]`，均 bool。`track_index_to_predict`、`center_objects_type`、`center_gt_final_valid_idx` 为 int64 标量，`scenario_id` 在 H5 中为 S16 标量，批处理后为已解码字符串列表。首批张量附加轴长 128，跟踪索引来自原 IdentityTrackingDataset。缓存布局是一根一份 `0.h5` 和 `file_list.pkl`，组名即 record key。沿用候选的 batch 128、seed/data_order_seed 20261007、缓存开、train_shuffle 关、drop_last 关；本地 workers 0，候选为 4。以上形状为本轮合成配置，未测正式模型语义、额外字段、四 worker、POSIX 前缀映射、CUDA、Lightning 或初始化/首次前向。[C03][C06][C07][C08][C12]

原入口在数据集建立后检验 shuffle、清单 SHA、成员及文件绑定。正式分支另由 entry_config 要求绑定应用，entry_ledger 的 `load_formal_application` 检查 SHA、schema、阶段/空间上限和唯一运行身份行的逐字段一致。候选部署还绑定签署的 freeze addendum 原件摘要。CPU 夹具的 `synthetic_basis.json` 是本地数据说明，`production_authority=null`；本轮只验了本地清单和接受依据的字节关系，签署件与正式应用保持现场待核。既未生成正式签名，也未绕开正式分支校验。[C06][C07][C08][C12][C15]

## 影子包与原生证据

- `bundle_inventory.json` 对 34 个逐一命名的交付文件记录相对路径、字节、SHA 和来源，包括原生材料、原程序副本、合成 H5、索引、核对脚本和原始记录。Windows 索引含本地绝对路径。换场地需重新生成并绑定合成 H5/索引和冻结清单。当前配置 `site_lock.pending.json` 没有执行授权，实际场地锁、受审的 `control/shadow_sequence.sh`、影子 watcher/start、应用/payload/job、签署依据和完整导入链尚缺。本包提供这些动态件的契约，未填占位摘要。[C01][C03][C07][C09][C10]
- `shadow/start_shadow.py`、`shadow/observe_native.py`、`shadow/check_native.py` 和共享验证程序经过静态语法解析，运行次数为零。入口未来需绑定实验室批准及其 SHA、同一节点和账号、命名空间、cgroup、时段、文件系统与影子序列摘要。独占建立并持久化 `attempt_started.json` 后才可能调用受审序列，此时即消费尝试。输出缺失或分离进程状态未知时保留账和原状，独立核查，避免重试。退出由场地操作者负责，wrapper 返回码不能证明已无进程。[C01][C03][C09][C10][C11]
- 原生观察器按点名路径取 watcher、job、预算及首批记录，关联尝试账、PID/NSpid、两次 start ticks、UID、argv、cgroup、原始驱动 UUID/PID 行和初态文件 SHA。当前实现可核单个 UUID 可见值与 `cuda:0`、同一入口外层 PID 的对应。实际场地须证实 NVML 与 NSpid 的视角一致，并审定候选若仅暴露整数编号时如何提供独立映射。原生关联检查器覆盖身份不符和回执遗失，遗失归 UNKNOWN，本轮用例只登记；完整 A/B 现场判定仍按原阈值和原证据顺序。[C03][C04][C09][C10][C11]

## 前提和操作扫描

前提为派发、原方案、离线复审、点名候选与上游 loader 源、CPU 夹具和原始回执。背景为历史 241 环境读数与错卡记录；工具为本地 PowerShell、Python、HDF5 wheel 和记录脚本。源码读到缓存读取、入口数据绑定和正式应用拒绝分支，未打开生产数据及未点名依赖。按精确路径检查输出目录无冲突后，仅在新目录写入包、依赖和验证记录。范围自派发核对至交付冻结。新增 SSH、场地预约、GPU 作业、部署/启动入口执行、尝试标志、生产原件写入及删除均为零。既有 poll4 独立运行，C 留在 M_Y 节点。[C01][C02][C06][C07][C09][C11][C13]

```claims
C01 | sha | DISPATCH_CL417_AB_SITE_LOADER_BINDINGS_r2.md | 4d7886ce37e3396504d0518e601720e6e6c0ffebf81109368d0ec3a28ec0da21
C02 | output | CLAIMS_DISPATCH_CL417_AB_SITE_LOADER_BINDINGS_r2.txt | regex ^RESULT: PASS$ | exactly 1
C03 | sha | cl417_exposure_retraining/checks/20261124_v3_ab_plan/PLAN_CL417_V3_AB_REHEARSAL_r2.md | c26d53670947a67c8a7ef2fb15890e618777447a933aec21b4ec3fb0be6e1ec6
C04 | sha | GATE_CL417_AB_LOCAL_OFFLINE_REVIEW.md | bd1e00c8119a938609dd78b5db45b8061734c15699c59482f309249fbfffb884
C05 | sha | cl613_cl417_cl612_gate/codex_repair_20261124/package_final/scripts/00000000_04_00.0/cl417-mx-s20261007-v3/start_241.sh | 06ecde0dd250890df2f48910a9ce98534f0616edb0d1236d271dbdcc4926356b
C06 | sha | cl417_exposure_retraining/checks/ab_site_loader_bindings/cpu_cases.json | 290cdaee6d799576a1a9ce180f3d7ebdd4beddc886ad487ebe7c0f5d41a2de2f
C07 | sha | cl417_exposure_retraining/checks/ab_site_loader_bindings/records/cpu_probe.txt | e73f2ba91655d6d91161dd29c5ad43aeebf6333080d0c100f220fb4752eb7d28
C08 | output | cl417_exposure_retraining/checks/ab_site_loader_bindings/records/cpu_probe.txt | regex ^CPU_CACHE_PROBE_RESULT cases=5 failed=0 scope=cache_methods_membership_and_first_batch$ | exactly 1
C09 | sha | cl417_exposure_retraining/checks/ab_site_loader_bindings/bundle_inventory.json | 043cb68852e5e3493008e389cbfc22d2d489c6b2305f92a123dd0627f4022207
C10 | sha | cl417_exposure_retraining/checks/ab_site_loader_bindings/shadow/site_lock.pending.json | 175299bf40cc4c2631ddf06059f11f6552b40946b9065a0c709429e387808b7c
C11 | output | cl417_exposure_retraining/checks/ab_site_loader_bindings/records/inventory_local.txt | regex ^BUNDLE_STATIC_INVENTORY files=34 native_python_parsed=4 native_executed=0$ | exactly 1
C12 | sha | cl417_exposure_retraining/checks/ab_site_loader_bindings/cpu_probe.py | 14f05dd7730e410d5b1356b2331c73090b9649bef950649cfc530300f8ad4c2f
C13 | sha | cl417_exposure_retraining/checks/ab_site_loader_bindings/offline_deps/h5py-3.13.0-cp39-cp39-win_amd64.whl | 9c82ece71ed1c2b807b6628e3933bc6eae57ea21dac207dca3470e3ceaaf437c
C14 | sha | cl612_cl417_measured_init_refit/ANSWER_CL612_Q1_SOURCES.md | 3c2d985820bc7e541b792d733e5b791c65d185220d5586563a868aeb643533be
C15 | sha | cl417_exposure_retraining/entry_rev11_cl612_r3/src/entry_ledger.py | 5a3d366c0061167f4e9a29d427cdbc7a1b45238f720b5b658a28ea7a6f518a7c
C16 | sha | cl117_port_entry/rev11/tests/real_chain/unitraj/datasets/types.py | 6ab562bb841f0f269d14da7b1c3b165d235ee89fa852e82e6dcdc8e2ec9075a8
C17 | sha | cl117_port_entry/rev11/tests/real_chain/unitraj/utils/visualization.py | e0dce6a1beaf2f5ac12cf3e2407b4a29a2254ea19367ecbb27366cf8fe5e1db4
```
