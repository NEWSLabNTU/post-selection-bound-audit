# CL286 修订 09：全规模真实顺序合成演练设计（P14，只交设计）

写前读钟：2026-11-23T01:21:53.037273+08:00。依据 CL531 P14、修订 09 第 4 节及 CL540 第 2.3.1、2.4 节。候选为 `amendment04_revision09_candidate_r1`，唯一新增于上一候选的改动是 controller 第 208 行。**本设计不是启动、冻结、发行或真值许可；本轮不执行本设计的全规模演练。**

## 1 验证目标与范围

用 2,915 窗、其中 2,455 个正 L 窗的真实已封存预测，代入合成 teacher，经候选本身的 `run_truth_stage` 走 A1/A2/A3、B1/C1 到 B6/C6，以及六次父进程 CL168。角色次序由生产循环决定，不在夹具里重写。每个完整序列恰有 15 个合成角色打开，每角色一次；真实 H5 打开/get 恒为零。保持 1 TB、80 GB、训练运行时 30 分钟规则及科学估计量不变。

完整演练前必须已有审查方对最终候选、夹具、比较代码和全部一次性脚本的 SHA 审核；先用小型替身完整走通。任何比较不符保存首次输出停止，不更换输入、期望或比较方式使其继续。

## 2 输入替换，真实预测保持只读

读取的预测根沿用绑定 `/home/thsxw/cl131/cl286_noise_controls_data`，三颗正式账本和 cache 用冻结绑定的原路径。没有新 forward，不改封存分块、索引、坐标或动作键，不打开确认集、封存集或 dev H5。

合成 teacher 沿用已通过全规模 h 的算法：对目标种子，取循环中的下一颗种子同窗正式 S0 的 Top-1 前 30 帧 xy，mask 全 1。设计实现引用 `cl286_preflight.synthetic_pair`，用目标种子参数逐角色绑定；不能沿用旧 rehearsal_roles 里固定第一颗种子的闭包。

以下必须在新隔离树中由不变的打分/汇总函数生成，并在测量序列前完成身份核对：

| 输入 | 替换内容与核对 |
|---|---|
| 三颗原账本 actions.csv、windows.csv | 用同一合成 teacher 和原预测重打；保持全部动作键、窗序和元数据；不能把历史真实 J0/H 用作合成基线。 |
| 三份 T1_B1 | 从上述合成原账本生成 H 与 Hdel 日等权值；其余 wrapper 所需表结构照原函数。 |
| p12、p13、p23 | 用合成原账本两侧的 actions/windows 经原交叉函数生成；两侧 H 必须来自同批合成输入。 |
| U32 / support_windows | 窗 ID 与 L/k 来自原 metadata；若 U32 包含真实依赖的 H^(32) 数值，则同样用合成原账本按原登记规则生成，不能混用真实 U32。共同支持窗数与 ID 必须逐项等于原 metadata。 |
| bindings、config、manifest 和 fixture 身份记录 | 独立生成明确标为 SYNTHETIC_NOT_RESULTS 的测试绑定，更新上述标量的路径/SHA、测试 WORK/DATA/run 路径；候选源码保持原字节。测试身份不写成生产冻结、v3 或发行记录。 |
| 日志 | 从正式访问日志逐字节复制到隔离 Windows 树；原日志只读，前后整份 SHA 必须相同；编号期望不符即停。 |

写入 DATA 与预测读取 DATA 必须分离：测试 cfg.paths.data 指向新隔离可写 DATA；夹具角色对象的预测读取根 data 指向已绑定的只读真实预测目录，output_data 指向隔离输出。所有新结果、continuation、raw_gains、staging/out 都落在测试根。此映射只能由包外夹具提供，必须单独列出、审查，并以写入审计证明没有落到真实 DATA。禁止用指向真实结果树的可写链接冒充隔离。

## 3 入口与控制端

Windows 用配置钉住的原生解释器和 OpenSSH 密钥认证；真实 SSH 连 241，首条 nvidia-smi。控制端必须实际执行 truth 分支的日志起点、acknowledge_snapshot、轮询、最终 publication；不以手工 append 或直接 run_truth_stage 代替桌面控制链。

包外驱动必须解决两处固定入口：controller.ShortConnections.rpc 构造 `package/cl286_truth.py`；truth.detached_argv 用自己的 __file__ 构造脱离进程入口。拟在测试驱动中只把命令里的入口替换为本任务 fixture driver，保留其余参数、真实 SSH、持久协议、RunSession/FileJournal 和生产 run_truth_stage；driver 负责注入合成 Roles。进程身份检查必须与实际 driver 一致，所有注入点和未覆盖的默认入口行逐条记录。**此适配尚未通过 P2 验证；若不改候选就无法接入，按 P2 停下报告，不把这份设计当作适配已经可用。**

所有角色仍用 spawn；h5py.File 和生产 H5Truth 设置拒绝哨兵，审计系统调用中任何真实 H5 open 或真值 get 都导致停止。只查询/控制本任务自己的进程，不碰 MPS、训练进程或系统设置。进程命令只含本任务路径/模块名，不冒名其他守护入口。

## 4 正常序列 N：15 角色、三份 raw 文件全写成

正常完整序列要求三颗 A 角色 raw_gains 都为 written，路径/大小/SHA 与实际文件相符；NPZ 不压缩，只包含各份额 gains/offsets、UTF-8 IDs 和说明，无坐标、逐帧误差或逐模态量。令牌算法与 continuation 相同；续跑不得改写已完成 A 的文件（SHA、bytes、mtime_ns 均核对）。

每个正 L 窗、每个份额逐片段核对：float64 顺序、int64 offsets、长度等于 k×L、窗 ID 与 UTF-8 顺序、份额方法/幅度/seed/冻结绑定身份。全文件的 offsets 末值、每份额 draws 和所有窗口跨度一致，不仅抽样。

对全部 3×8×2,455 个正 L 切片调用原 `AN.reduce_draws`，P、mean、worst、P32、n 与各 A 的约简载荷逐项 `==`，不设容差。另核 L=0 窗的零扩展/None/n=0；对 L>=32 的共同支持明确计数，要求这些窗的 P32 非空并逐项相等。N1 与 N1b 的 P32 子集选择保留各自原算法，不用同一个掩码替代。真实规模写成是本例的必过条件；任何 not_written 都不能当作正常序列通过。

最终标量报告需完成所有三种子、两幅度、日等权/区间/读法与登记句子；它只是合成报告，不解释为研究结论。报告阶段不再调用合成 truth get。

## 5 故障序列 F1/F2：四种注入，各一例

为了兼顾真实顺序和费用，拟用两个额外完整序列容纳四例，而不是四个各自完整序列：

| 序列/角色 | writer 内唯一注入 | 必过期望 |
|---|---|---|
| F1/A1 | 临时文件 write 抛 ENOSPC OSError | completed；not_written 原因准确；约简文件完好；目的地无残留原始收益文件；后续角色完成。 |
| F1/A2 | concatenate 抛 MemoryError | 同上；只在 writer 拼接注入，不改变 search 的计算或访问。 |
| F1/A3 | rename 抛 OSError | 同上；自己创建的临时文件清理，其他文件不删除。 |
| F2/A1 | writer 内 disk_usage 返回不足量，使 free−pending<free_bytes | 同上；不修改生产 cfg.free_bytes，不让其他容量检查看到假值。 |

F1/F2 每个序列仍由生产循环走完 15 个角色和六次父 CL168。故障角色之外的 A 文件必须 written。失败与正常序列的约简载荷逐字节相同；报告按预先声明的路径、身份、时间、raw 状态元数据豁免后逐字节相同，科学字段和计数不得豁免。四个注入在 try/finally 后恢复，不能渗入后续角色。

三个序列总计 45 个**合成**角色打开，真实真值访问仍为 0；每一完整序列都保持 15 角色预算，不改变生产预算。本设计不要求额外硬杀；先前硬退出的局限已记录。任何需要更改此覆盖方案的决定由审查方在启动派发里明确。

## 6 与 P2/P3/P7 合并的覆盖

N 序列可在 C1（第 5 角色）回执后注入缩短的 ack 截止、暂不应答，得到真实 FileJournal ack_timeout，再用同一 run ID、同一测试身份 --continue：前五个角色由落盘结果恢复、打开计数仍各 1，后十个角色及六次 CL168 完成。缩短只在夹具传输配置里显式声明；不修改正式 24 小时规则。不要重开 A1 或另起 run ID。

P2 的正式日志副本应记录 47–61 及成功发布，并逐轮逐字节复核；外来字节、超过 2 秒锁占用两个反例另用新的副本和已保存的合成 envelope，必须走相同控制端应答路径。反例不应为获得相同回执而重跑昂贵全规模角色；也不能把它们算作全规模正例。P2 的小型真实 SSH 验证需先通过。

N/F1/F2 的最终汇总自然覆盖 P7 的 2,915 窗路径，但 CL523 当前独立 P7 可以先用已有合成标量完成，不能等这份未批准的设计启动后才算补证完成。

## 7 与正式真值运行相比未执行的代码/行为

- `cl286_runtime.Access.identity` 的真实 H5 get_vfd_handle/fstat/pread 摘要分支不执行；走 synthetic_identity，摘要是夹具身份，不宣称对开发 H5 实测。
- 生产 H5Truth 的 __init__/get 不执行，改由本任务合成 factory/get；真实标签坐标、mask、H5 映射延迟均未测。
- `cl286_truth.run_truth_stage` 中 `create_roles is Roles` 的生产路径/解释器/split 身份分支因显式夹具 creator 不执行；测试驱动应单独断言实际隔离根、生产解释器与绑定代码身份，不把替身断言写成正式分支覆盖。
- controller 的 RPC 默认入口、truth.detached_argv 默认入口需包外适配；其余 truth 模式的真实 SSH、RunSession、FileJournal、receipt/ack、角色顺序和报告路径仍要走生产函数。具体行锚点见附件 JSON；实现时再列确切注入 diff。
- 实际正式日志 append 和正式 REPORT_CL286 发布不执行；执行的是正式日志逐字节副本与隔离报告目录上的相同函数。
- 不执行前向、生产安装、正式冻结、正式 preflight a–j；需要的输入完整性核对在演练开始前单列，不把此前旧身份的预检当成新冻结的通过。

## 8 估时、磁盘与共享资源

估算原始来源：修订 07 最终报告的完整规模 h 实测，源 SHA 与从原表解析的数值在 P14_DESIGN_EVIDENCE.json。没有从 7 窗夹具线性外推。

| Observed role | Seconds | Peak RSS bytes | Written bytes |
|---|---|---|---|
| A1 | 4426.680803 | 201945088 | 9453032 |
| B1 | 1142.571756 | 1802125312 | 475243793 |
| C1 | 1622.428781 | 201945088 | 1680265 |
| CL168 | 48.548643 | 201945088 | 2432026 |
| baseline | 636.532992 | 1794871296 | 475238629 |

Derived estimates (not measurements):

```json
{
  "one_full_sequence_seconds": 30161.337489,
  "three_baselines_seconds": 1909.5989760000002,
  "one_sequence_output_bytes_excluding_raw": 2904495600,
  "three_sequences_seconds_plus_one_baseline_generation": 92393.611443,
  "three_sequences_output_bytes_excluding_raw": 10139202687,
  "raw_gains_bytes_formula": "8 shares * sum_over_positive_windows(n_occ * L_w) * 8 bytes + offsets, IDs, ZIP headers, JSON; measured only after approval"
}
```


因此单个完整序列算力/IO时间参考约 8.38 小时，三颗基线参考约 0.53 小时；三序列加一次基线约 25.66 小时。这些是旧负载下的合成测量外推，不含新身份的输入散列、完整 raw 核对、日志等待、故障包装、共享机器排队及不确定的全规模汇总开销。建议排程窗口 36–60 小时（规划估计，不是保证）；若全量输入核验像旧 a 步约 3.22 小时/次，三次会再加约 9.65 小时。应优先只读复用已核验的不可变预测与合成原账本，不能跳过当前绑定所要求的检查。

旧输出外推三序列加三颗原账本约 10.14 GB，另加 raw NPZ。每颗 raw 负载精确公式是 8×Σ(k_w L_w)×8 字节，加 8 份 offsets、ID/说明与 ZIP 头；建议阶段前从元数据脚本计算精确值，不能直接以“约 105 MB”替代空间检查。独立审计、CSV 副本、trace 与停止历史建议预留 20–50 GB 新增工作空间（估算）。原始预测不复制整份；副本方案若需要真实复制，应重新计入体积并送审。

旧 B1/baseline 峰值 RSS 约 1.8 GB，新 raw 拼接和未压缩内存缓冲可能同时持有 chunks、合并数组与 NPZ buffer，按每 A 的 payload 额外预留约 3 倍及元数据；父进程汇总还需新实测，不能用子进程 RSS 替代。容量下限仍是服务器 1 TB、桌面 80 GB，且预期写量要留在下限以上。

与 CL308 第二波、CL417 M_X 共用 241 的 CPU、内存、/home 文件系统及其缓存/IO 队列；若绑定账本/代码在 /mnt/evo，也共用该盘读取带宽。虽然不启动 GPU 前向，外部绑定依赖可能初始化 GPU 设备，既有审计曾记录设备接口打开；需记录而不能声称完全零设备接触。线程 1、nice 19、ionice BE7、串行运行三个序列；训练优先，不改 MPS/系统设置。运行前由审查方安排窗口；训练正在运行且 epoch 超过 30 分钟时沿用原停本任务规则，不动训练。

## 9 将来交付与启动门

实施后每个序列交：精确候选/驱动/比较脚本 SHA、配置差异、合成源与不可变预测身份、访问与进程审计、实际顺序、全部分片/约简严格比较、raw written/not_written、正式日志前后 SHA、副本每轮核对、各阶段时间/RSS/写盘量、所有故障原始输出和停止记录。

这份文件交设计，不启动。需另行派发明确最终候选/脚本 SHA、隔离目录、共享资源时段及是否采用 N/F1/F2 三序列方案；没有该派发不得将本设计作为运行命令。
