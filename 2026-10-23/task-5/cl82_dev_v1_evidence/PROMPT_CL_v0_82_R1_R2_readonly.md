# 执行任务 CL v0.82：dev-v1 证据采集与资格计算（R1 + R2，只读 SSH；不写服务器、不改任何文件、不作任何放行）

状态：DRAFT_FOR_APPROVAL。依据：`CL81_REPORT.md`（d28b627f…）§6 的 R1/R2，按用户 10/29 11:14 三处修正改写；修订 v0.74（b1022060…）；v0.79.1 §4 参照可用性规则；协议 V1.2 §2.3.3；`eligibility_v1_0_1.py`（0de57301…，以执行方实算全 SHA 为准）。启动粘贴行：「批准 CL v0.82：R1 + R2 只读读取」。

## 0. 边界
- 只读：不写服务器任何文件；账本只经 RPC `status`；不启动、不终止任何进程；不向已有终端输入；不 sudo；先 `nvidia-smi`。SSH 只用 `-i` + `BatchMode=yes` + `StrictHostKeyChecking=yes`；远端脚本经 stdin 传入，命令行不带产物路径。
- 本任务产出的是**证据与资格计算结果**。不应用 R14、不接受任何缺失、不验收残留、不裁定 A5。14 项在取得日志后仍可能 UNVERIFIED，这是可接受的证据结果，不为「解锁」补推断。
- **解释器与依赖绑定**（纠正 §6 的 `python3 -B -I -S`）：不用 `-I -S`（会丢 site-packages，h5py / NumPy 不可用）。使用 v4 驱动外壳所用的同一解释器（从绑定配置 0fb017ff… / 阶段 B 部署记录核出路径，写明），只加 `-B`；运行前记录 `sys.executable`、`sys.version`、`numpy.__version__`、`h5py.__version__`、`pickle` 协议与各模块 `__file__`；缺任一依赖即停，**不安装、不升级任何包**。
- **读取方式**（纠正「文件读取用 immutable=1」）：`immutable=1` 只是 SQLite 选项，不用于本任务；日志、JSONL、pickle 以二进制只读方式打开；H5 一律 `h5py.File(path, mode='r')`；读前读后对每个文件做 `stat`（size、mtime、inode）并记录，不一致即停。
- 任何读取对象的 SHA-256 先于内容处理记录；输出 JSON 回传本地新目录 `cl82_dev_v1_evidence\`，每个输出附 SHA。

## R1. dev-v1 native.log 全文、分片覆盖与 H5 身份核查
- 对象：`P/data/h5/dev-v1-autobot-full/native.log`（服务器登记 3,447,955 B，poll_020 09:07:41）、`file_list.pkl`、`provenance.jsonl`、`0.h5` 及该目录下全部 H5 分片；产物 `tree_state` 须等于 `c9257f7b…`（CLOSED_RESIDUAL 残留树），不等即停。
- 分片覆盖：先读 `file_list.pkl` 与 `provenance.jsonl`，证明所读 H5 分片集合覆盖 dev-v1 的全部记录（manifest 2,915 个场景、32,895 条记录），列出每个分片的组数；只按组名前缀计数不够。
- 身份核查：对每个 H5 组读取真实 `scenario_id` 与 `center_objects_id`（及可得的锚点时间戳字段），按 scene_id 汇总记录数；对 14 个 EXCEPTION 场景与 769 个 FILTER_SILENT 场景分别核：该场景记录数、其中 ego 记录数。14 项须为 0 记录。
- 日志全文：记录 `native.log` 的 SHA-256、字节数、行数；对 14 个场景按 scene_id 与 export_name `sd_nuplan_v1.1_<scene_id>.pkl` 全文检索，逐行记录行号与原文、两行之间夹有的全部行（原文）、每种行的出现次数、相邻的 `N/2915 data processed` 进度行行号；对 769 个场景记录任何引用行的计数与行号（预期 0，若非 0 原文登记）；另统计全文中所有 `Warning:` 行按类型的计数（含 `obj_idx … not valid`、`object type … not selected`、其他异常文本）。
- 上下文证据（供待裁定 #2）：记录日志是否带 worker / 进程标识、进度行是否单调递增、是否存在交错迹象；只记录，不判定。
- 输出：`R1_NATIVE_LOG_EVIDENCE.json`、`R1_H5_IDENTITY_BY_SCENE.csv`、`R1_SHARD_COVERAGE.json`；R14 的应用留待裁定，本任务不输出 MAPPED 判定。

## R2. 2,915 个 dev 锚点的 T / R 资格计算（含 783 个缺失项与 2,132 个已有项）
- 范围：全部 2,915 个冻结 dev 锚点（dev manifest `inputs/dev_scene_manifest.json` 31a32838…），不只 783 项——完整 T/R 名单需要已有项的资格证据。逐个场景文件：核 SHA（对 manifest）后以二进制只读方式 `pickle.load`。
- **时间轴绑定（必须先做）**：从绑定的转换配置与写入器配置核出并写明：`starting_frame`、锚点在场景帧序列中的索引（`current_time_index`）、采样间隔（0.1 s）、历史窗长（21 帧含锚点）、评分窗（协议 §2.3.3 的 +0.1–3.0 s 对应帧 index 范围）、未来长 60；逐项附来源文件、SHA、行号。不得把数组「前 21 帧」直接当作历史窗；所有帧索引都由上述绑定推导。
- **T（评分资格）**：按 `eligibility_v1_0_1.ego_evaluation_eligibility`（原函数、原代码，记录其 SHA 与行号）对每个锚点的 ego 计算；输入切片按上一条绑定构造；输出逐项 True/False 与原因码。
- **R（参照可用性）**：按 v0.79.1 §4 的完整规则计算，不是「某处有一对连续有效帧」：R ⊆ T；CV 参照需要 (t0−Δ, t0) 两帧 ego 有效，否则取历史窗内最近的连续有效帧对并登记滞后；K=6 同规则；无任何帧对 → 不可用。逐项输出：属于 T、属于 R、所用帧对、滞后、不可用原因。
- 同时记录每个锚点的 `object_summary[sdc]` 的 `moving_distance` / `valid_length` / `track_length` 与 ego 在锚点步的 `valid`（供过滤确认的交叉核对，只记录不判定）。
- 汇总：T∖H、R∖H 的精确名单与计数（H = dev-v1 已有 ego 记录的 2,132 个锚点，取自 R1 的真实身份核查，不取回执计数）；T 是否 ⊆ 2,915 不在本任务判断范围（见待裁定 #8）。
- 输出：`R2_TIME_AXIS_BINDING.md`、`R2_ELIGIBILITY_2915.csv`（逐项）、`R2_SUMMARY.json`。

## 交付
`cl82_dev_v1_evidence\CL82_REPORT.md`：解释器与依赖记录、读前读后 stat、全部对象 SHA、R1/R2 结果与计数、未决项（逐条待裁定）、停止点；交付后停。本任务不含 R14 应用、过滤缺失接受、残留验收、A5 裁定、任何写入。
