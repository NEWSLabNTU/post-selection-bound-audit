# CL286 CL562 → CL563：F1/F2 小夹具、逐次收益规模与设计更正

写前读钟：{{STAMP}}。本轮先收到 CL562（`5f8e9e0e8c1491ae745fcc732baf550cc843033f35b7cc2aec488f87ba3e585f`），F1/F2 运行期间收到替代裁定 CL563（`747231c2a901bf67207ceb91958e252684c192043a6f3cfb129cac4e1e5d0eed`）。两份均核对摘要；脚本逐字比较第 2、3 节相同。CL563 明确已开始的 CL562 可继续，所以没有重签运行身份、修改正在用的脚本或重启角色。

**{{STATUS}}** N 未准备或运行；没有发行、冻结、正式预检或真值启动。此次结果来自合成小夹具，不是论文的开发集科学结果，也不宣布最终候选必需验证已达到 3/3。

## 1 打包与不可变身份

旧失败脚本、旧空 `p14_payload` 目录、CL560 报告/设计原样保留。新包在 `amendment04_revision09_cl562_small/p14_small_payload_cl562`，候选根仍是 `amendment04_revision09_candidate_r1/amendment04`。与第一批 SHA256SUMS 中该子树的 16 条逐个比较相对路径和摘要，原始 stdout 印观察值及预期值；不以“改成 16”这一个数量断言代替身份核对。

新打包只做一次，随后 compile 源码但不导入或执行候选。逐文件编译记录见 SMALL_STATIC_COMPILE.json；打包前/后脚本摘要相同。候选原件 16 文件在最终交付核对中仍逐字节相同。

{{PACKAGE}}

新远端根 `/home/thsxw/cl131/cl286_noise_controls_execution/cl562_p14_small_01`；Windows 两根为本任务下 `p14f1c562_01`、`p14f2c562_01`。全规模教师、原账本准备、U32、N 接续路径均不在小包执行范围。真实 H5/HDF5、正式日志及 `/home/thsxw/cl131/cl286_noise_controls_data/` 下文件受保护钩子拒绝；只在本轮新根写入。候选配置原件不动；派生的测试 config 只存在新 fixture 内，设置测试输出根、身份及既定小规模输入，不能把这份派生配置称为生产 config 原字节。

## 2 授权、时段和资源

打包/编译通过后依据 CL562 §3.2 保存批准文件，钉住裁定、payload manifest、上传器、原生驱动和锁持有器摘要。`small_fixture_during_cl308_authorized=true` 只表示 CL308 期间可跑本次小夹具，**没有设置 `cl308_window_released`、没有声称 CL308 已结束**。training_watch 整段与候选 config 原值相同。

{{APPROVAL}}

首次 SSH 为 nvidia-smi；只读查询与随后小包驱动各自的首条 SSH 都保留此输出。所有服务端 Python 入口使用线程 1、nice 19、ionice BE7。首次准备阶段观察 free=4,463,039,270,912 字节，最低要求仍为 1,000,000,000,000；没有调低容量线。桌面要求仍为 80,000,000,000。没有 sudo，没有给其他进程发信号，没有清理既有服务器文件。

只清理由本轮 writer 自己新建的故障临时文件，这是已批准的故障处理期望；不把这一行为隐瞒成“任何文件都未删除”。`/proc/self/clear_refs=5` 只作用于各合成 A 子进程自身 RSS 记账，保留重置前 HWM 和重置后观测；未修改训练或系统配置。

## 3 两个完整小序列

{{CASE_TABLE}}

两个序列分别由原生 Windows CT.main 的 truth 分支、真实 SSH、RunSession/FileJournal、生产 run_truth_stage 驱动，不直接手工追加回执或跳过控制端。每序列实际 spawn 顺序为 A1/A2/A3、B1/C1 到 B6/C6；15 个角色全部 completed，opens/closes 各 1；A gets/unique_windows 各 6，B/C 各 7；6 次父事务；副本日志第 47–61 条；publication 一次。正式日志只读复制，前后 SHA 不变。

没有再跑 P2/P3/P5/P6/P7/P9/P12/P13，没有增加正常小序列或应答超时测试；N 的 C1 接续仍等待单独 N 运行。旧证据的接受范围以 CL563 第 1 节为准，未扩大到旧测试没有执行的 09 新增行。

两序列的 A 约简载荷在服务端与保留的 cl558_p2_01 正常小夹具逐字节比较。科学 JSON 所有顶层字段除预声明的 source_identities/accesses 元数据外精确相等；accesses 中 role/seed/epsilon/opens/gets/closes/unique_windows/planned_windows/status 另逐项相等。最终本地审计再次从已存输出与原 P2 报告得出相同观察，不重跑服务器。

### 原始写出、注入与资源

{{RAW_TABLE}}

F1/A1 先实际写入 5,978/11,956 字节并 flush/fsync 后抛 ENOSPC；原 writer 清理自己的临时文件，目标及角色临时文件无残留。F1/A2 在 writer concatenate 抛 MemoryError，raw 写入 0；F1/A3 在完整临时文件写出后 rename 抛 OSError；三个 A 均 completed/not_written，后续 12 个角色完成。

F2/A1 仅 writer 内容量判定看到注入值，实际 raw 写入 0，cfg.free_bytes 未改。F2/A2、A3 各 written；每文件全部 8×6=48 个正 L 切片（共 96 个）由原 AN.reduce_draws 重算，P、mean、worst、P32、n 精确相等，另核零 L 窗的零扩展。P32 在这些小夹具中为空，不把它们当成 N 的非空 P32 验证。

资源列是 writer 窗口的 VmHWM（保留 search buffers，包含观测开销），不是 N 峰值外推；free 差值可能含同盘其他活动，不当作本角色写入量。actual_stream_bytes 是 write 返回值总和，F2 written 文件还与 stat/receipt 字节及 SHA 核对。每个 A 的原始 raw_resources.json 都单独收集并与 comparator 所载值一致。

### 拒绝计数与范围

{{DENIED}}

控制端/各次 SSH 的 stderr 与远端合并 run.log 分别列明。预期均为 P14_DENIED 0 行；保护钩子未禁用。真实 HDF5 打开数按保护钩子、拒绝哨兵及合成 factory 的执行边界记录为 0，不把 synthetic_identity 冒充真实 H5 身份实测。已绑定程序按原设计导入 cl131、评分、描述和 vendor 代码，其读取范围由原绑定决定；本轮未自行递归遍历外部任务目录。

## 4 第 208 行的三种文字

下列六行从实际隔离日志副本摘取，包含一基行号与来源；不是用新构造字符串替代日志证据。两条 written 行核对路径、字节数、SHA；四条 not_written 行核对原因。

{{PRODUCT_LINES}}

第三种文字只做一次本机纯函数调用：用 F2 已保存的 A1 回执，删除 raw_gains 字段，调用 09 r1 的 receipt_text；此调用不连服务器、不打开角色。其原始观察、精确预期及源码摘要如下。其他用 receipt_text 对照现有日志的调用均有 raw_gains，不属于这个缺失字段用例。

{{PURE}}

这些结果为 09 r1 新增 raw 收集/写出/错误返回及日志文本提供小规模运行证据。没有逐行 tracing，不因此声称写出函数全部保护性分支、正式默认入口或真实 HDF5 分支均被覆盖。

## 5 N 的原始收益尺寸：只读三列

{{RAW_SIZE}}

查询只使用 window_id、L_w、n_occ，读取 CSV 的结构并投影这三列，不读取/使用分数值，不打开预测或 HDF5。每 A 的收益数组本身为 105,471,744 字节；加 offsets、ID、metadata 和未压缩 NPY/ZIP 格式后为 105,760,269 字节，三个 A 合计 317,280,807 字节。真实身份摘要换成等长 64 位 ASCII 字符不改变预计长度。

NPZ 模型在服务器 NumPy 2.2.6 的内存小样本上观察/预期均为 278 字节。上述完整尺寸是按现有 writer 的格式计算，**不是 N 文件实测**；没有为估算分配全规模收益数组或生成 N 文件。

CL562 还曾要求查固定 PID/训练文件元数据；查询在收到 CL563 前已完成，CL563 明确做了也无妨。原始结果保留，未再次查询：

{{TRAINING}}

不读取这两份训练文件内容，不从 mtime 推断训练结束时刻，不把固定 PID 不存在扩展成“241 没有训练”。CL563 对历史训练已结束的事实及规则范围另有裁定。

## 6 设计更正与保留的限制

新版 N 设计：{{DESIGN_LINK}}，SHA-256 `{{DESIGN_SHA}}`。明确 30 分钟规则原本只保护预检 h 对应的第三颗种子训练；那次训练已结束，代码实现没有缺口，也没有待裁定的主序列监视问题。N 草稿只在原账本准备调用该检查，15 个角色主序列不调用；不再声称 N 受其保护。

CL308/CL417 优先依靠单独的排程和资源约束，N 等 CL308 结束后由审查方定时段。合成 U32 RNG 已由 CL563 接受，仍标为合成。N 包与小包分开，其脚本仍需定稿并按 SHA 审阅。

残余没有改变：全规模大临时文件写到一半后的清理没有实测；真实 OOM 导致系统杀进程未模拟。小夹具资源峰值不证明 N 资源余量充足。本轮完成后停在交付，不自行推进 N、发行、冻结、正式预检或真值。

## 7 自行解决的工具问题

只有一次：只读查询的 Windows CreateProcess 在启动 query SSH 前返回 WinError 206。首条 nvidia-smi 已返回 0；失败 query 的 stdout/stderr 当时为空，完整异常保留在 readonly.supervisor.stderr.txt。

保存的诊断打印：原命令 41,752 UTF-16 单位，其中 config 参数 22,952、binding 参数 18,504；超过 Windows 32,767 限制。将**同一完整 cfg/binding** 从命令参数移入另存的 stdin 脚本，没有删减参数、查询列或预期；新旧脚本与 diff、原因记录保留，仅读取查询重试一次，rc=0。这不是规避服务端权限/保护钩子：失败发生在本机创建进程之前，服务器 query 未启动。

小夹具打包、准备、F1、F2、比较本身均没有重试。没有静默更改失败预期或比较范围，没有自动审批拒绝。所有本轮脚本前后摘要及最终审计均在 records 中。

{{TOOL_ISSUE}}

## 8 完整证据与工具调用

{{AUDIT_SUMMARY}}

本轮未使用子代理；不存在未记录的代理工具调用范围。源码变更 diff 覆盖旧草稿至新包：共同保护/批准、仅小规模 Roles、移除 N 相关准备/运行分支、比较观察值输出、Windows F-only 驱动及文本用例；未改的 entry/writer/锁持有器也列出原/新 SHA，文本相同时注明。旧失败打包器与新打包器 diff 单独保留。

{{SCAN_SUMMARY}}

### 文件与摘要索引

{{INDEX}}

### 命中的原始工具调用

词法匹配包含写入本次新文件的脚本、被测 writer 清理代码和只读检索文本，不等于实际删除/终止命令数量。下面保留自上次交付以来全部命中原文；未抽样省略。

{{SCAN_RAW}}
