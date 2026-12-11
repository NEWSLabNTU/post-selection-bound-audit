# 第 6 批索引上限失败：五项只读诊断

结论：已定位为索引静态额度不足。第 6 批的 24 个 recording 均已提交；失败发生在最后一个索引文件写入授权之前，不是 GPU、磁盘 4 TB 底线或场景转换失败。没有修改任何生产代码、计划、账本、HELD 或产物，没有重试/续跑。全部诊断脚本通过新 SSH 的 stdin 执行，服务器未落诊断文件、缓存、tmp 或 pyc。

首轮本机取证 2026-10-24 20:50:49–20:53:10 +08；完整命令 exit 0。原始返回超过工具约 1 MiB 上限而被截断，后续只补取精简摘要及元数据语义核对，没有再次读全部场景哈希。精简取证本机 2026-10-24T21:01:05.1344918+08:00 至 2026-10-24T21:01:14.4829281+08:00，服务器 date 2026-10-24T20:57:14,288238398+08:00；末次核对本机 21:02:33–21:02:37 +08，服务器 date 2026-10-24T20:58:42,889278790+08:00。服务器钟慢约 4 分钟；未修改时钟。

## 1. 逐文件、失败请求与容量原因

所有数字单位为 B。logical 是文件长度；allocated 是 st_blocks×512。内存 logical 不能作为精确 allocated。目录本身另计 4,096 B。

| 批次 | 文件 | 现存 logical | 现存 allocated | 第6批内存 logical |
|---|---|---:|---:|---:|
| 0002 | dataset_summary.pkl | 27,261,618 | 27,262,976 | — |
| 0002 | dataset_mapping.pkl | 257,211 | 258,048 | — |
| 0002 | scene_manifest.json | 1,767,595 | 1,769,472 | — |
| 0002 | conversion_binding.json | 5,978,252 | 5,980,160 | — |
| 0002 | production_manifest.json | 1,804,411 | 1,806,336 | — |
| 0003 | dataset_summary.pkl | 26,630,520 | 26,632,192 | — |
| 0003 | dataset_mapping.pkl | 271,704 | 274,432 | — |
| 0003 | scene_manifest.json | 1,867,147 | 1,867,776 | — |
| 0003 | conversion_binding.json | 6,266,038 | 6,266,880 | — |
| 0003 | production_manifest.json | 1,899,404 | 1,900,544 | — |
| 0004 | dataset_summary.pkl | 23,969,119 | 23,969,792 | — |
| 0004 | dataset_mapping.pkl | 248,620 | 249,856 | — |
| 0004 | scene_manifest.json | 1,708,547 | 1,712,128 | — |
| 0004 | conversion_binding.json | 5,735,800 | 5,738,496 | — |
| 0004 | production_manifest.json | 1,748,388 | 1,748,992 | — |
| 0005 | dataset_summary.pkl | 24,848,758 | 24,850,432 | — |
| 0005 | dataset_mapping.pkl | 248,620 | 249,856 | — |
| 0005 | scene_manifest.json | 1,708,547 | 1,712,128 | — |
| 0005 | conversion_binding.json | 5,731,992 | 5,734,400 | — |
| 0005 | production_manifest.json | 1,746,881 | 1,748,992 | — |
| 0006 | dataset_summary.pkl | 28,859,313 | 28,860,416 | 28,859,313 |
| 0006 | dataset_mapping.pkl | 250,821 | 253,952 | 250,821 |
| 0006 | scene_manifest.json | 1,723,675 | 1,724,416 | 1,723,675 |
| 0006 | conversion_binding.json | 5,934,544 | 5,935,104 | 5,934,544 |
| 0006 | production_manifest.json | 未写入 | 未分配 | 1,760,493 |

| 批次 | anchors | 完整5文件 logical | 现存目录 allocated | reservation | 已用比例 | 对象/anchor | 完整logical/anchor |
|---|---:|---:|---:|---:|---:|---:|---:|
| 0002 | 3622 | 37,069,087 | 37,081,088 | 39,059,456 | 94.935% | 79.66 | 10234.42 |
| 0003 | 3826 | 36,934,813 | 36,945,920 | 41,254,912 | 89.555% | 72.50 | 9653.64 |
| 0004 | 3501 | 33,410,474 | 33,423,360 | 37,761,024 | 88.513% | 70.84 | 9543.12 |
| 0005 | 3501 | 34,284,798 | 34,299,904 | 37,761,024 | 90.834% | 74.12 | 9792.86 |
| 0006 | 3532 | 38,528,846 | 36,777,984（4文件） | 38,092,800 | 96.548% | 89.40 | 10908.51 |

被拒的是 `production_manifest.json`，请求在 `production_entry._write_guarded:66` → `LedgerBackedWriterSession.before_chunk:58–64` → `BoundedRPC.authorize_write:84–98`。原文：`EXTENSION_REQUIRED: request at least 512000 additional bytes before writing`，随后 `DispatchRejected: write would exceed bound reservation ceiling`。

计算逐项闭合：

- 第6批 anchors=3,532；logical ceiling=max(16MiB,2×(24,576+5,376×3,532))=38,025,216。
- 初始 reservation=maximum reservation=ceil4KiB(38,025,216)+65,536=38,092,800。
- 已写4文件 logical=36,768,353；allocated 加目录=36,777,984。
- 第5文件 payload=1,760,493；next-write=ceil4KiB(payload)+65,536=1,826,816。
- 请求总额=36,777,984+1,826,816=38,604,800；差额=512,000，与实际异常完全一致。
- 完整5文件 logical=38,528,846，比原 logical ceiling 多503,630。最终 allocated 尚未产生，不能精确声称会是某个取整合计。

初始和最大额度相同，由 D adapter 明确设定；C 虽有“先 extend 再写”的接口，但本请求高于绑定最大值，所以没有调用追加。第2批索引已用94.935%，说明早期额度就较紧；这不是自动追加未被执行的偶然传输错误。

索引预占时项目投影256,843,304,960 < scenes cap900,000,000,000；扣在途和本次预占后的磁盘投影8,310,248,071,168 > 4,000,000,000,000。失败发生在 reservation 检查，不能写成磁盘耗尽或项目 cap 超限。

对象数口径是 metadata.object_summary 条目数，包含场景各对象，不等于 A 合格训练目标数。第6批315,771个对象摘要、平均89.403/anchor；前四批均值70.836–79.658。每个场景独立序列化 metadata 的字节与对象数 Pearson r 分别为 0.999861、0.999806、0.999841、0.999848、0.999884。独立序列化有 pickle memo 固定开销，不可将其简单累加当聚合 summary 长度。实际 summary占第6批完整索引74.903%左右；源代码每 recording 已保存一份 metadata，批索引再次汇总，scene条目还分别存在 scene_manifest 与 production_manifest，binding包含原目标列表。因此用仅 anchors 的常数没有控制对象密度与可变字段长度，足以解释本批超限。相关性支持此解释，不代表唯一因果或未来硬上界。

## 2. 纯内存重建与24 recording/场景闭合

执行前静态核 `RecordingDispatcher._aggregate:301–342`：只读 recording manifest/summary/mapping 与场景文件，返回5个字节串；未调用 dispatch/convert/写函数。通过 AST 仅加载该方法和 identity/encoded，避免导入生产入口。只读 audit hook禁止 writable open、mkdir、rename、remove、子进程、socket连接；SQLite只允许mode=ro。所有会话先nvidia-smi，CPU线程1，Python -B。

首轮完整运行成功（exit0，20:53:10本机），原方法逐场景校验 SHA 后才会返回。它覆盖3,532场景，24recording顺序/各子名单SHA/重复身份与export/summary-mapping顺序/scene-start_token映射均未触发拒绝。stdout截断发生在工具取回阶段，故首轮逐场景明细未完整保存；保留 FIRST_PASS_CAPTURE_STATUS.json说明这一证据限制。精简补取使用已记录manifest digest完成同一方法的序列化，没有再声称现场重新hash。digest集合SHA为 `c774b4bb3613ce06c07961ddc383c03881d03c632ab00fcac77fefe1da1c5079`。

另一次窄检查将 runtime identity顺序与冻结 formal identities逐项核对：3,532/3,532、唯一3,532，顺序一致；identity文件SHA `7355fe9799664621c100b3cb44918c58d66a586e815df2a97e8f5b6a0ac60d30`；formal plan SHA `ce6cd0d19ee4b1bfcdaaaf8a600392c3ca42ba0d4df1cc0389913befc2e1e7a4`；C执行视图SHA `99edacd3e56f8914e1ee520453ea378d87054f035295adeeafbce7213ea64522`。C视图是由批准计划派生的适配器视图，不是顶层批准计划被替换。

已有 mapping、scene_manifest、conversion_binding 的内存重建SHA逐字节一致。summary长度均28,859,313，但pickle SHA不同；递归比较所有dict/list/tuple/set、numpy dtype/shape/数值后差异0，且metadata含set字段（如number_summary.object_types），其枚举顺序影响pickle字节。故summary仅证明内容一致、长度一致，不能宣称字节哈希一致。缺失production_manifest内存SHA `da000f509151b1122cc0111d6aac99277fb511829e1df2c6604c099a6ab77ee1`，只存在内存，未发布/未计为已提交。

## 3. recording额度是否也薄

账本现存事件逐 recording 汇总共120项，明细在 COMPACT_SERVER_RAW.json 的 recording_usage（原始整数精度保留）；COMPACT_SERVER_EVIDENCE.json 为排版方便的结构化副本，纳秒级大整数以RAW为准。初始额取reservation_created，最终额取reservation行，追加取reservation_extended；最大实际量同时查最终actual及全部write_authorized.actual，写前需求峰值查 actual+next。

| 批次 | recordings | 实际峰值/初始=最终额度范围 | 写前需求/最终额度最高 | 追加次数 | 实际比例最高recording |
|---|---:|---:|---:|---:|---|
| 0002 | 24 | 29.575%–75.817% | 75.823% | 0 | 2021.08.18.08.10.40_veh-51 |
| 0003 | 21 | 19.068%–77.174% | 77.181% | 0 | 2021.08.30.07.18.25_veh-51 |
| 0004 | 26 | 25.964%–76.782% | 76.794% | 0 | 2021.09.02.07.47.07_veh-51 |
| 0005 | 25 | 24.523%–80.061% | 80.068% | 0 | 2021.09.08.03.13.47_veh-51 |
| 0006 | 24 | 21.924%–73.322% | 73.329% | 0 | 2021.09.10.03.54.15_veh-51 |

120笔均COMMITTED，初始=最终，追加0；观测最高实际80.061%，写前需求80.068%。现有范围内未发现与索引同样贴边的场景额度，不能外推剩余14批必定够用。当前静态最大额度仍是运行硬闸；以实测max+margin做planning可以讨论，但不能宣称它已构成对未来数据的数学上界。

## 4. 复用选项与最小恢复边界

现有生产 CLI 拒绝已存在run namespace（production_cli:382–384）；C拒绝已存在output（recording_dispatcher:159–160），然后固定先执行所有recording再聚合index；没有index-only入口。ledger task_id UNIQUE，reserve每次INSERT新token而非幂等回执；同batch/rec task_id重复申请会拒绝。仅查源码和已有记录，没有生产试验。

优先候选是专用index-only恢复：复用24笔COMMITTED recording及3,532现有场景；精确绑定顺序/名单/manifest/hash/commit；新索引root/task/预占经现有唯一RPC，成功后生成真实dispatch回执，并接冻结本批AutoBot样本门控。旧半成品索引必须原样保留计费，旧HELD处理单独审批，不手改为COMMITTED，不自动增加例外。既有主程序还需明确受验收的恢复/续接入口，不能把手工补一个索引等同完整运行已恢复。

整批重跑的代价是再次转换3,532场景、新task/root、重复产物及再次计费；现有24笔recording提交已计13,609,668,608 B，重跑不会自动替代或抵消这笔占用。不能以“代码改得少”作为更安全的比较依据。原命令直接重启必被已有目录/唯一task_id挡住。最小待批实施范围是索引容量与index-only恢复/回执衔接的局部实现和隔离验证；实际close、生产恢复及后续续跑仍未获本轮授权。

## 5. writer原始身份与退出证据

原始 `train-s02-batch-0006/dispatch.launch.json` 记录writer PID **2265273**、start_ticks **631826320**（field22），argv指向实际 `D/c_dispatch_adapter.py`；request SHA `1f1d24ae72f74bffc284ffb697f4a5986b9acf09de868b5fc5acd3adc7b0da52`。C失败报告自报同一pair及 `SYNCHRONOUS_IN_DISPATCHER_PROCESS`。这不是父controller PID1805121。

`dispatch.exit.json` exit1、timed_out=false、retry=false，finished_unix_ns=1792843812160649200；本次/proc该PID不存在。父bound_io同步wait后才写exit，barrier使用exec保留PID/ticks。索引聚合/5文件写入均同步在该writer中，无单独索引子worker。之前SDK阶段的所有历史后代不能仅凭当前PID不存在与源码直接调用绝对排除；未做未来关闭所需全量引用/后代/2秒稳定预检。这些必须留待另批close前现场重新核验。

现仍只有旧1GiB HELD和本次index HELD（actual36,777,984，reserved38,092,800），没有关闭或状态更改。controller仍已退出；batch6无AutoBot gate，batch7以后未派发。

## 完整代码绑定

顶层批准计划SHA：`29da9469d2c5a2eeb44a07ae7df4442cb6b20f6d25a7bb65455f6f736a5f2c47`。以下实际服务器文件均逐完整SHA匹配冻结计划；含当前服务端代码与配置。

| 路径（项目根相对） | SHA-256 |
|---|---|
| code/task_D_continuation_v0_27/D/production_cli.py | `9081154a8837774c3b457833ce6a2659f921af8b1692fc9b8945719f5ff8ee35` |
| code/task_D_continuation_v0_27/D/bind_runtime_rows.py | `950e3c03f4a2c5f767bd12bc0aba5445204fb4af17ce01abab3637e0c29afa73` |
| code/task_D_continuation_v0_27/D/bound_io.py | `b288cd357ee08bce8923137177df4147651cf06f75034ce45fbeba1db9824d06` |
| code/task_D_continuation_v0_27/D/budget_forecast.py | `51f7f726ddd1239c0366547e523e769b9b4997a36b194340a7fd3397dc5daf0d` |
| code/task_D_continuation_v0_27/D/c_dispatch_adapter.py | `9472e9b5eb53d6985b146a35f2600f94d998f6ec72ee5a7023fdb55545ce1e35` |
| code/task_D_continuation_v0_27/D/completed_batch_proof.py | `d4907a14daca568beefa4d086d02fe1f769d28984299486069ad06d99165a2e5` |
| code/task_D_continuation_v0_27/D/e_writer_adapter.py | `3ac951f8e14fe35700e8efc0ddc6592d85a231dc367c72be0e13b100a968a2a4` |
| code/task_D_continuation_v0_27/D/launch_barrier.py | `38a1b5faab673992964cc044b05a4b3300dab6aa17e32b40bf80c29b4ddd5c48` |
| code/task_D_continuation_v0_27/D/rpc_accounting.py | `aeeef91d12016cff0b5519eb2715ac980a70c9ddcd930d9e2cc05ad44b46c5c7` |
| code/task_C_cross_stage_ledger_v1_2/cross_stage_ledger.py | `81af76204a029a9087e50259e3514367269a92a02352af6714000d22322e0d8f` |
| code/task_C_cross_stage_ledger_v1_2/ledger_client.py | `b048aabe884bdafe7c627fd6a7977b5b8f7bd74296b0bc255b14cc11296b2805` |
| code/task_C_cross_stage_ledger_v1_2/native_h5_ledger_adapter.py | `0498b6ed63dfb80bb3317f3769d9ed7bd8c636a50cf78c8d6d2b07663e675ffd` |
| code/task_C_cross_stage_ledger_v1_2/production_entry.py | `f5da443db96b39416d1387d872a4a529ebeb7db0a10cd0bdd5be2b2d592d1b67` |
| configs/task_C_cross_stage_ledger_v1_0/production.json | `1fea061fd6537ea27f01a47fafac49291ede93b0faae82860f2a567474e7d7a3` |
| code/task_D_continuation_v0_27/C/anchor_81_adapter.py | `96e58bc6dfe763e1cc7248b102b98a2611af11a254264979bab3958139b60076` |
| code/task_D_continuation_v0_27/C/anchor_backward_velocity_adapter.py | `d1f1f2fb269384ff6dd8eec9b7f577f984f62192f5cb98ea663c61f103b3d7b7` |
| code/task_D_continuation_v0_27/C/cross_stage_ledger.py | `81af76204a029a9087e50259e3514367269a92a02352af6714000d22322e0d8f` |
| code/task_D_continuation_v0_27/C/ledger_client.py | `b048aabe884bdafe7c627fd6a7977b5b8f7bd74296b0bc255b14cc11296b2805` |
| code/task_D_continuation_v0_27/C/main_controller_held_exception.py | `c3d503b49f34e57f286cbcef574e6ed7b3e155d7641cffc52faaedfacd6b0a49` |
| code/task_D_continuation_v0_27/C/native_h5_ledger_adapter.py | `c70d0df0879d7b7d90347f4d670fb773a33d8f13e884fe31b1f772f0233a0031` |
| code/task_D_continuation_v0_27/C/production_entry.py | `754519197da97907cee8fbaad0a785f900732b02b62064961fe1f6b9fb37f9e4` |
| code/task_D_continuation_v0_27/C/recording_dispatcher.py | `394ccd7f47cc99f177ea3eca74f036ebdda070d97215cc3e20cc73ac645ff829` |
| code/task_D_continuation_v0_27/C/reservation_semantics_v1.py | `7c6935403f60cc34eec04b7536b8b7b90cb5a7f7b0ff918a6945e56d29c12cfe` |

本报告及JSON保存在本机新目录；没有生成批准文件或修改计划。SSH诊断工作已结束。

