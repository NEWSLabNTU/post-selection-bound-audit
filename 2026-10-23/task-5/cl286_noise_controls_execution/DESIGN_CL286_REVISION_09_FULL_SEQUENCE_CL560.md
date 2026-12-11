# CL286 P14 新版设计：N 全规模、F1/F2 小夹具（CL560，待审草稿）

写前读钟：2026-11-23T10:47:02.873977+08:00。依据 CL560 第 3、5 节。原设计 `DESIGN_CL286_REVISION_09_FULL_SEQUENCE_CL540.md` 保留。本文件及附件不是启动、发行、冻结、正式预检或真值许可。

**交付状态：设计及脚本草稿已保存；打包失败后停止，尚未完成语法检查，不能按可启动包验收。** 本地 `package_p14_draft.py` 首次执行在候选目录文件数断言 `len(candidate_files)==18` 处失败，尚未复制候选、生成上传器或批准模板，也未执行 compile。失败脚本和首次输出原样保留；没有更改断言、重试打包、导入或执行 P14 草稿。修复/重新打包须先处理此停止报告。下文是待审的实施设计，不是执行结果。

## 1 范围与不变项

| 序列 | 规模 | 同一生产循环 | writer 注入 |
|---|---|---|---|
| N | 2,915 窗，其中正 L 2,455 窗，真实已封存预测、合成 teacher | A1/A2/A3、B1/C1 至 B6/C6；15 角色、6 次父进程 CL168 | 无；三个 A 均须 written |
| F1 | 原确定性小夹具：7 窗、6 个正 L 窗 | 同样 15 角色、6 次父进程 CL168 | A1 部分写入后 ENOSPC；A2 concatenate MemoryError；A3 rename OSError |
| F2 | 与 F1 同一小夹具定义 | 同样 15 角色、6 次父进程 CL168 | A1 writer 容量不足；A2/A3 必须 written |

不修改候选的科学函数、计数、门槛、15 角色预算、每角色只开一次、服务器 1 TB、桌面 80 GB、训练运行时 epoch 超过 30 分钟停本任务的规则。三个独立合成序列共 45 次合成角色打开，不代表正式真值预算增加。没有真实 HDF5 打开或真实标签 get；三颗合成原账本的准备另记为准备工作，不冒充 15 角色的一部分。

全部进入同一份 09 r1 生产源码。外部夹具只调整 teacher、输出根、入口和明确列出的故障/观测点。脚本目前未通过静态检查或实际运行，不能称为已验证适配。

## 2 N 的输入、隔离和 synthetic U32

预测只读根仍为绑定的 `/home/thsxw/cl131/cl286_noise_controls_data`；原正式账本、cache、封存清单使用原绑定。没有 forward。新写入根拟为 `/home/thsxw/cl131/cl286_noise_controls_execution/cl560_p14_01/cases/N`，其中 cfg.paths.data 是该树的 data；FullRoles.data 指向只读预测根、output_data 指向隔离 data。原设计中的生产输入身份校验仍要执行，不以旧核验替代。

teacher 对每个目标种子，取循环中下一颗种子同窗正式 S0 的 Top-1 前 30 帧 xy，mask 全 1；引用候选 `cl286_preflight.synthetic_pair`。每个角色及原账本准备都先选定目标种子，不沿用固定第一颗种子的旧闭包。

三颗 originals 的 actions/windows 用原打分函数及上述 teacher 重新生成；T1/H/Hdel、p12/p13/p23 全部从同批合成原账本生成。逐窗比较原 metadata 的 ID、vehicle_day、recording_id、L、n_occ，不混入历史真实 J0/H。新的 expected 清单、config 输入摘要、binding 清单与测试身份同步生成。测试签名只标为 SYNTHETIC P14 FIXTURE，不是生产冻结。

U32 采用登记的数学采样规则：L>=32 的共同支持窗，均匀不放回选 32 个候选，含所有占用槽位，200 次重复取非负最大 gain 后平均，再按日等权汇总。草稿预先声明 synthetic-only RNG：SHA256(seed + NUL + window_id + NUL + `P14_SYNTHETIC_U32_v1`) 的前 8 字节按 little-endian 作为 np.default_rng 的 seed。

**此 RNG 是待审的合成实现选择，未核得历史 CL155 RNG 源码，不能称为逐字节复现 CL155。** 不改变生产 U32 算法或旧真实 U32；未来放行必须明确接受这项合成输入选择。原 metadata 的共同支持窗 ID/数量仍逐项核对，N 的 P32 必须非空。尚未生成任何 N 原账本或 U32。

## 3 故障序列与比较基准

F1/F2 使用原 `fixture_distinct_scorers.py` 的 make_inputs(success, 7, 6) 定义；无需全规模生成。N 的合成 teacher 和小夹具 teacher 不同，因此不能直接把 F1/F2 科学报告与 N 比较。

小夹具的正常基准预先指定为已保存的 `/home/thsxw/cl131/cl286_noise_controls_execution/cl558_p2_01`。F1/F2 的每个 A 约简载荷须与这份正常基准逐字节相同。该基准来自修订 08，其科学路径与 09 r1 的对照见本次报告；本方案不把旧基准当作 09 raw writer 正常分支的证据。额外正常小序列未加入计划。

最终 JSON 报告先要求顶层键集合相同，科学字段（search、retest、day_index_sha256、search_rule、retest_rule、three_seed_point_means）全部精确相等；仅预先豁免 `source_identities` 和 `accesses` 中身份/路径/时间/raw 元数据。accesses 的 role、seed、epsilon、opens、gets、closes、unique_windows、planned_windows、status 另逐项精确比较。每项 raw 状态、原因、大小、摘要及残留由独立比较断言核对，不能通过元数据豁免掩盖。

| 故障 | 注入位置 | 保持的期望 |
|---|---|---|
| ENOSPC | writer 自己的临时文件 write 先写入半个 buffer、flush、fsync，确认 0<actual<requested 后抛 ENOSPC | completed、not_written、原因 OSError；已写字节>0；目标文件和该角色临时文件均无残留；约简载荷不变；后续角色全部完成 |
| MemoryError | 仅 persist_raw_gains 调用期间替换 np.concatenate | completed、not_written、原因 MemoryError；实际 raw 写入 0；无残留；约简及后续结果不变 |
| rename OSError | 仅 writer 的 os.rename | completed、not_written、原因 OSError；已写临时文件被原 writer 清理；不得删除别的文件 |
| 空间不足 | 仅 writer 的 shutil.disk_usage 返回 free==原 cfg.free_bytes，使 free-pending<threshold | completed、not_written、准确容量原因、实际 raw 写入 0；不改变 cfg 或别的容量检查 |

注入在 finally 恢复，不覆盖 search/scoring 或后续角色；原 writer 的异常处理本身仍由候选执行。

## 4 N 的 raw 文件和资源测量

每个 A 的 NPZ 必须 written；SHA、文件大小、receipt 路径及基于 run/freeze/binding 的目录令牌一致。只允许 gains/offsets 与 UTF-8 ID/说明键；gains=float64，offsets=int64，IDs 按正 L 窗 UTF-8 顺序，offset 单调、起点 0、终点等于 draws，各窗跨度 k×L，seed/role/幅度/身份/schema/单位全部核对。

全部 3×8×2,455 个正 L 切片调用原 AN.reduce_draws，与约简载荷中的 P、mean、worst、P32、n 逐项 `==`。零 L 窗的零扩展/None/n=0 同样检查；N 要求非空 P32，N1/N1b 使用各自原掩码。不存在抽样通过替代全量比较。

writer 包外包装拟记录每个 A 的实际 write 返回字节数、目标最终字节数、写出前/后文件系统 free、elapsed、VmRSS 采样及 VmHWM。为区分 search 历史峰值，草稿在本角色进程内于 writer 前向 `/proc/self/clear_refs` 写 `5`，重置自身 RSS high-water 统计，再记录 writer 后 VmHWM。此操作只用于本任务合成子进程的记账；不改训练、MPS、系统参数，不清理页面。保护钩子仅对该确切自身路径及 os.devnull 加例外。保留重置前历史峰值，测量窗口包括存活的 search buffers 和观测开销。

**该 Linux 功能尚未在 241 验证；草稿若无法写入，必须原样失败停止，不能悄悄把采样下界当作峰值。** 5 ms VmRSS 采样保留作为辅助，不冒充精确峰值。free 的差值可能含同盘其他任务活动，不能把它等同 raw 文件字节。字节数以 stream 返回量与文件 stat 双重核对。

raw 负载估算公式保持 `8 shares × Σ(k_w×L_w) × 8 bytes + 8 组 offsets + IDs/JSON/ZIP 开销`，目前没有 N 的实际数据。若实测内存峰值或写入量接近上限，必须提交审查方重新判断，不能沿用本次缩小故障规模的理由自动放行。

## 5 Windows、SSH、接续与负例

Windows 驱动使用绑定原生 Python 和 OpenSSH。未来首次 SSH 为 nvidia-smi；随后只在单独放行窗口内上传/准备/依次运行 N、F1、F2。程序校验各脚本和 payload manifest SHA、明确的 approved=true/CL308 已结束标记、not-before/expiry，以及当次适用的训练 timing/end_record 绑定。交付时不存在批准状态；本轮未创建任何远端 P14 根。

控制端走真实 CT.main truth 分支、RunSession/FileJournal、轮询、ack 和 publication。包外适配仅把 RPC/脱离入口替换为 p14_entry.py，保留参数。正式日志只读，逐字节复制到独立 Windows 树，起始编号 46、完成 47–61；前后正式日志摘要不变。若未来正式日志已经变化，不静默采用新起点，须先裁定。

N 在 C1 第五份回执暂不应答，包外把这一个 generation 的 ack 截止缩为 2 秒。第一 CT.main 应返回 1，terminal=ack_timeout，前五角色均已完成；这是预声明的被测结果，不是编排失败。随后同一 run ID 的 --continue 应完成到 15 角色，generation=2；前五载荷相同、实际 spawn 序列无重复。三颗 A raw 文件接续前后的路径、SHA、bytes、mtime_ns 不变。F1/F2 不做此次传输中断。

N 完成后用已保存 envelope 和额外隔离副本验证外来字节/4 秒原生锁占用两个负例：走原 acknowledge_snapshot，两者均零 ack RPC；不为负例重开角色。最终 publication 只出现一次。

三序列各自保存 raw stdout/stderr/rc、命令、脚本前后摘要及快照。任一独立脚本非零或断言不符即保存首次输出，停在当前项，不推进下一序列、不修改比较方式后自动重跑。编排活跃时不并发运行独立报告辅助脚本；出现外部 STOP_AFTER_CURRENT 标记也不开始下一项。VPN 断线按原控制端协议先检查同一身份，不能从 A 重新开始。

## 6 未覆盖与必须保留的残余

- **全规模下大临时文件写到一半后的清理没有实测。** F1 的部分写入清理只在小夹具发生。
- **真实内存不足导致系统终止进程的情况没有模拟。** Python MemoryError 不证明真实 OOM kill 的处置。
- 不执行真实 H5Truth 构造/get 或 HDF5 identity 分支、真实标签延迟和映射；synthetic_identity 仅是夹具身份。
- run_truth_stage 的默认 create_roles is Roles 路径/解释器/split 分支、默认 RPC/脱离入口由外部适配替代，不记作默认分支已测。
- 不 append 正式日志、不发布正式 REPORT、不安装候选、不冻结、不跑正式 preflight a–j。
- 当前脚本还存在未经执行验证的整合风险，尤其合成 U32 的输入结构、基线表/绑定生成、训练监视绑定、RSS reset 权限和全量比较资源消耗。静态检查都尚未完成，不是“准备就绪”。

## 7 排程与启动前剩余事项

沿用旧设计已保存的全规模 h 计时外推：N 主序列约 30,161 秒（8.38 小时），三颗原账本约 1,910 秒（0.53 小时）；F1/F2 各参考小夹具数分钟至约 30 分钟，保守合计 0.2–1 小时。全量身份核对、raw 比较、生成合成 U32、日志/共享 I/O 等另计；如果全量输入摘要耗时像旧 a，单次约 3.22 小时。建议待审运行窗口参考 14–24 小时，但不是保证，也没有本轮负载实测。按旧外推省去 F1/F2 全规模约 16.8 小时。

旧输出估算 N 序列约 2.90 GB、三颗原账本约 1.43 GB，另加 raw、合成 U32、审计及小夹具输出；不得把估算替代 1 TB/80 GB 容量检查。训练优先，线程 1、nice 19、ionice BE7，三序列串行；训练监视沿用原 5 秒/30 分钟规则，未来批准文件必须提供当前有效同协议绑定。

| 剩余事项 | 参考时间 | 是否另需放行 |
|---|---|---|
| 处理本次打包失败、另存修正版并完成静态交付 | 约 0.5–1.5 小时，取决于审查裁定 | 本次已按失败停下；先由审查处理停止报告 |
| 审核候选、全部草稿 SHA、合成 U32、RSS 观测点与当前训练绑定 | 人工时间不能代估 | 是 |
| 确认 CL308 第二波封存/验收已结束，裁定 241 启动窗口 | 外部进度未知 | 是，未结束前不得启动 |
| 在已批准窗口执行准备和 N/F1/F2 | 上述 14–24 小时规划值 | 需要明确启动许可；执行中无错误则按同份许可接续 |
| 汇总原始输出、审查是否达到最终候选必需验证 3/3 | 整理约 0.5–1.5 小时；审查时间未知 | 结果验收由审查方决定，不能由脚本自行宣布正式放行 |
| 发行/冻结/正式预检/真值阶段 | 不在此次估时范围 | 必须另行裁定 |

## 8 草稿文件和 SHA

所有下列文件都是新文件。失败的 package_p14_draft.py 也原样交付；其上传器模板代码在该文件内，但 `p14_upload.py` 并未生成。`p14_payload` 仅为空目录；没有批准模板、payload manifest 或通过的静态检查结果。不得按缺失文件补造成功记录。

| Path | SHA-256 |
|---|---|
| [p14_capture.py](D:/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_revision09_cl560/p14_draft/p14_capture.py) | `b9a86a452c0389803fe160ad301ddfc91a7ee247a6f6d66c04403dfd3332baf0` |
| [p14_common.py](D:/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_revision09_cl560/p14_draft/p14_common.py) | `3758a929b64846c7d18aa2e0987850dea0da4a51a46d46210ebe8b0ff4903c8b` |
| [p14_compare.py](D:/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_revision09_cl560/p14_draft/p14_compare.py) | `0ad9103b4aac9ab4e3cfed234b84ef9fcc66eb86980fcfab5e7bd92b2484f441` |
| [p14_entry.py](D:/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_revision09_cl560/p14_draft/p14_entry.py) | `fef91537e5cfa9f98cc4a3972e5840058d746f6eeedf46a9c366a659cbb167c3` |
| [p14_prepare_remote.py](D:/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_revision09_cl560/p14_draft/p14_prepare_remote.py) | `30c5096d79a25adf36ff18469eff8ba02177f9f5437bc352564840827c3bd554` |
| [p14_roles.py](D:/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_revision09_cl560/p14_draft/p14_roles.py) | `4d72621bd862026174eeff28fa9cb1450926f1cdb96444882fe90f7dd8cf8e86` |
| [p14_runtime.py](D:/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_revision09_cl560/p14_draft/p14_runtime.py) | `1c964c2cd6050364fc72cb271e7463d299a56cc420a223607635abccb7309575` |
| [p14_writer.py](D:/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_revision09_cl560/p14_draft/p14_writer.py) | `7f597cc0e675fb8da98cbdb54943a64d204bddba42faea154f8588897552c7ec` |
| [p14_lock_holder.py](D:/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_revision09_cl560/p14_lock_holder.py) | `e7e8003f3ba8e4c893de04a1043ecd23e492438f46920414e14af4a468f8a447` |
| [p14_native_driver.py](D:/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_revision09_cl560/p14_native_driver.py) | `f76a02273fb0002ba4cf46d73e9580c48323ed9fbf9f444c4e57fb6aa8f9012d` |
| [package_p14_draft.py](D:/Codex/2026-10-23/task-5/cl286_noise_controls_execution/amendment04_revision09_cl560/package_p14_draft.py) | `e11fae1e09931557fb510121c53413da1962efa46e74207062e0e29891260933` |


完整一次性脚本及证据索引、首次失败输出、工具调用扫描见配套 CL560 报告及总 SHA256SUMS。
