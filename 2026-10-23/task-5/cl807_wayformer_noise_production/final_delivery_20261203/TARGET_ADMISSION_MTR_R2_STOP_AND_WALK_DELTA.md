# CL807 06 MTR 控制绑定候选、目标入场拒绝与 WALK 差异回执

Tier 2 - 未解释的守卫拒绝若被重试掩盖，会误放行生产或误判训练受扰；保留第一次拒绝、原始计时和控制候选，停在准入审查。
Action: none

收件：直接接收本交付的协调审查会话。本回执是与先前只读现场回执分开的第二份目标候选回执。依据新补充件当前摘要和相邻 v5 PASS；该补充明确只批准准备，并非生产批准件。[C01]

## 1 当前结论

**当前候选不能作为已经通过准入的生产入口交付。** 原包装器第 1964 号在台北时间 22:39:21–22:39:24 返回 1：候选的 admission-probe 触发原 1.10 比较。没有生产提交、模型前向或训练干预；原调用的 plan 后续命令因 set -eu 未执行。拒绝后未重复 admission-probe、未换基线、未改代码或阈值。[C02][C03]

后续第 1965、1966 号只读取得同一 MTR timing 文件的已存在行和时钟，用于解释此次失败，没有重新进行入场。生产目的地仍不存在，GPU0 没有计算进程；MTR PID 632320 仍在 GPU1。[C04]

## 2 MTR 实际绑定和已有证据的复用

实际 MTR 为 cl829-mtr-nuplan-s20261006-a0002，PID 632320，启动 ticks 278703683；run_id 为 bb2dada56e5546769cbf5c08950e2de9。其 GPU1 UUID、完整命令行、配置摘要、实际训练入口摘要、RUN_LINEAGE 的 run_start、timing 文件的 device/inode 均记录在绑定中。[C05]

实际 timing 源：/tmp3/thsxw_mtr_formal/runs/cl829-mtr-nuplan-s20261006-a0002/runs/bb2dada56e5546769cbf5c08950e2de9/timing_rank0.jsonl，device 2080、inode 83100216。首次身份探测于 22:30:23 读得 60 行、中位 batch_s 0.7678148921113461 秒、末轮字段 7、源新鲜度约 0.365 秒。这是该次观测，不是 #1964 遗失的实际基线。[C05]

实际计时生产者与本机 entry_r3/train_entry.py 的摘要一致；生产者在训练 batch 起止记录 batch_s，结束前取 loss.detach().cpu。可以使用原数值字段和已有比较函数，不需要读取 checkpoint 载荷或修改 MTR 程序。[C05][C06]

原 Wayformer 13 项门/两个范围、真实正幅演练、存取、生产候选 R1 的既有证据全部保留，不因新增训练保护绑定而重算。当前变更不证明任何新科学结果。[C07]

## 3 最小候选和 WALK 增量

| 交付 | 本机文件 | 目标准备目录中的对应文件 |
|---|---|---|
| 生产候选 r2 | code/run_cl807_production_mtr_r2.py [C08] | /tmp3/thsxw_wf/cl807/s06_admission_prep/run_cl807_production_mtr_r2.py |
| 控制模块 | code/cl807_mtr_control_r1.py [C09] | 同目录 cl807_mtr_control_r1.py |
| MTR 身份绑定 | MTR_WATCH_BINDING_S06_r2.json [C10] | 同目录同名 |
| 未放行模板 | PRODUCTION_RELEASE_TEMPLATE_CL807_S06_MTR_r2.json [C11] | 同目录同名，仍为 DRAFT_NOT_RELEASED |
| 完整控制差异 | records/PRODUCTION_MTR_CONTROL_R1_TO_R2.diff [C12] | 本机保留 |

四个目标文件先按本机摘要验证相同，再执行 #1964。没有改原 staging R1、原 WAVE、原代码包或既有门、账本、演练产物。[C02]

WALK 的原生产步骤不变，仅增加/替换下列运行控制绑定：[C12]

1. 入口从已交付 R1 改为此 r2 候选；另绑定控制模块及 MTR watch 摘要，输出头附这两个控制摘要。未批准模板依旧不能提交生产。[C08][C11]
2. 真正 parent 在导入源数值包前采集当前 MTR 的新鲜 60 步基线，在目的地 records/MTR_BASELINE.json 固定保存；各份额和同一 parent 的续跑复用该基线，避免重取后逐份漂移。绑定 JSON 的旧观测基线只用于来源记录，不直接当未来启动基线。[C13][C14]
3. GPU 上下文先执行原 MIG 身份/占用、证书互斥、Wayformer 训练状态与任务盘护栏，再将监测对象绑定到上述 MTR 文件及固定基线，沿用原 monitor、timing_window、guard_decision、两秒间隔和 1.10 阈值。模型加载及后续前向使用原函数。[C09][C15]
4. 每次采样核 PID 启动身份、命令行、GPU 对应关系，计时 reader 核 device/inode 与新鲜度；身份改变、流失鲜或超线时只停止本 CL807 子进程，由原父层失败传播停止后续份额，不触碰 MTR。[C09]
5. 原 .before 回执仍记录原 Wayformer 检查；MTR 的实际基线和初次比较另写对应 .mtr_admission 回执，后续 GPU 测量回执使用重绑定后的基线。这两种记录不能混读。[C09]

原 worker 的 share_worker AST 与 R1 完全相同。MTR 控制模块按冻结来源摘要提取原函数及常数，不复制后改公式。本机 11 项核对包括 1.10 等号不超线、严格大于超线、缺后续行、错进程身份、错 inode、非有限值和流失鲜，未调用 GPU 或训练进程。[C16]

这些本机结果不是目标准入通过证明。完整“固定 parent 基线”生命周期及新模块附着方式属于新增控制绑定，需协调审查接受；目标上当前观测到的是下面的拒绝。[C16][C02]

## 4 第一次拒绝与极少后续批次的解释

候选在 capture 取得新鲜 60 行基线后睡眠原两秒，再从该基线的 end_offset 之后读计时。原 timing_window 对这些后续行取最多 60 行，原比较路径并不要求后续已经累积到 60 行。拒绝发生在返回数据打印之前，因此没有保存当时的 baseline、sample、行数和精确 ratio；这是本候选的日志缺项，不能用 22:30 的较早基线替代。[C09][C17]

离线解释使用 #1964 元数据的秒级起止时间，以及第 1966 号保存的同一 inode 的 890 个历史原始行，未产生新的入场或修改比较。假设主机时间戳可与服务器 wall/perf 映射对应、期间没有时钟跳变，枚举得到六组可能窗口，其中两组能产生首次记录的超线：[C18]

| 可能的 60 行基线末批次（epoch 7） | 后续末批次 | 后续行数 | 基线中位秒 | 后续中位秒 | 比值 |
|---|---|---:|---:|---:|---:|
| 8093 | 8095 | 2 | 0.7672236692160368 | 0.8634090612176806 | 1.1253681238743947 |
| 8094 | 8096 | 2 | 0.7687644332181662 | 0.8649116451852024 | 1.125067195895821 |

上表是可能重建，不是已实测确定的原窗口。缺少首次现场边界及精确原比值，无法在两组之间确切定位；不能把任一组写成 #1964 的实际值。现有证据支持“两秒后可能只比较了两行”，不能支持“已观测到完整后续 60 行仍慢于基线 10%”。[C18]

这次在零次 GPU 前向的探测中失败，不能据此归因于 CL807 正幅前向拖慢 MTR，也不能据此宣布基线有效或可以忽略失败。原函数的行为和首次拒绝都应保留。[C02][C18]

## 5 对原准入条款的判断与待处置项

按补充 04 及本次 admission review，另一项登记训练正在运行时应重绑定测量后接受审查；现有 MTR 身份和时间流足以完成这种控制绑定。原科学计算与 1.10 未变，但这次实际守卫拒绝尚未闭合，当前保持 HOLD，不提交 06。[C01][C19][C02]

请协调审查处置“基线之后不足 60 批时是否进行判定”与固定 parent 基线的适用性，并确认首次失败缺失窗口的证据限制。若要求改采样就绪条件或日志，须另绑定候选及变化，不能把它称为本次已通过，也不能循环取新基线直到通过。此回执没有自行等待、放宽、跳过守卫或增加新的探测测试。[N01][C02][C18]

## 6 前提和动作范围

第一份现场回执单独保留。此后实际目标动作：#1961 只读配置运行身份；#1962 只读 lineage/timing 及原比较；#1963 仅在补充允许的 s06_admission_prep 新建目录；SFTP 放四个候选文件；#1964 首次入场探测失败；#1965/1966 只读诊断历史 timing。没有生产、模型、训练干预或受保护数据访问。[C01][C02][C04][C05]

本机内容检索在新补充允许的 CL829 目录内，首次过宽匹配到了 checkpoint tensor-digest 元数据的文本并产生很大输出，没有打开 checkpoint 二进制载荷；随后缩到明确的 entry_r3 源。第一次猜测的本机 entry 路径不存在，改读列出的同摘要文件；这些检索不是目标 admission 重试。诊断首版 180 行不含完整可能基线，扩为同一已绑定文件既有字节边界起的历史行，以保留全部解释范围。[C06][C04]

父层命令扫描覆盖本会话保存的协调请求首次出现至 #1966 输出，25 次调用，没有进程信号或删除移动关键词命中。扫描不覆盖包装器内部，也不把 TemporaryDirectory 对本机新夹具的清理当作 shell 命令；包装器内部以逐号请求脚本核对。端点之后仅生成本回执和执行本地提交检查。[C20]

闭合角色：前提为两份补充、现场读数、当前 MTR 运行和计时身份、首次拒绝及历史计时、候选字节；工具为构建、11 项本机测试、目标探测和离线解释脚本；背景为原已完成门和 WALK。未读 MTR checkpoint 载荷，未改变任何训练或科学判据。当前回执不声明生产准入通过。[C01][C07]

```claims
C01 | sha | cl807_wayformer_noise_production/SUPPLEMENT_S06_PRODUCTION_ADMISSION_REVIEW.md | 6ddeb7b03a7caa8b71806558c6b98536417cb4ceee61dea00b26c7cbc7d8a337
C02 | sha | cl807_wayformer_noise_production/records/CL807_S06_MTR_TARGET_ADMISSION_RAW.txt | ee86f34f940ae4d9fdd783d19b420058f884123a812053b4358be75fd345a05b
C03 | exec | cl807_wayformer_noise_production/records/probe_s06_mtr_candidate_142.sh | 203739ca012f5698d4918901d0e4967fa4e0d1e3435cb08031beaa387dce1a4b
C04 | sha | cl807_wayformer_noise_production/records/CL807_MTR_POST_REFUSAL_DIAG_R2_RAW.txt | f557292c125c3c94f6f72254f5db7398aeee577bf10244f71355f8802d2d1d9b
C05 | sha | cl807_wayformer_noise_production/records/CL807_MTR_BASELINE_PROBE_RAW.txt | ffb39fb54b8f1291fccbf6ebfdc7576198464e019db4fcad9e8f10faf3ec6a0c
C06 | sha | cl829_mtr_formal_training_entry/exec/entry_r3/train_entry.py | 1bfdeee05e7ff1ac2f9b9ab89977a7dd54bf848157305bf6c1c6102a5d7c41c0
C07 | sha | cl807_wayformer_noise_production/final_delivery_20261203/REPORT_CL807_FINAL_DELIVERY_20261203.md | 7513cf0b331f103fbe2caa4a95d6701e82e8858bf0b5aed5da9cbd13375f6cc8
C08 | exec | cl807_wayformer_noise_production/code/run_cl807_production_mtr_r2.py | 490dac7602460a5f9175df1c69b3d56fc6ea1d21917de1538778597d28843d13
C09 | exec | cl807_wayformer_noise_production/code/cl807_mtr_control_r1.py | d914f2503f6d48eacd819c6ef38ae38e56afa4e39cf8408c884a89e8263c8ab0
C10 | sha | cl807_wayformer_noise_production/MTR_WATCH_BINDING_S06_r2.json | 619ee3b0c2f68121bc756e53e2241444b52cfa55a28a3c69369579e795719614
C11 | sha | cl807_wayformer_noise_production/PRODUCTION_RELEASE_TEMPLATE_CL807_S06_MTR_r2.json | 159395f5407aa20898a86b4f5b99ba5361c0a2b66ae2e19022ae2562c6c67537
C12 | sha | cl807_wayformer_noise_production/records/PRODUCTION_MTR_CONTROL_R1_TO_R2.diff | dda7c9eb6d9797971664c8f3c20932970e40d801a46a9ba817c39e815b2414d6
C13 | line | cl807_wayformer_noise_production/code/run_cl807_production_mtr_r2.py | 50 | contains "parent_baseline=control.capture"
C14 | line | cl807_wayformer_noise_production/code/run_cl807_production_mtr_r2.py | 127 | contains "MTR_BASELINE.json"
C15 | line | cl807_wayformer_noise_production/code/cl807_mtr_control_r1.py | 102 | contains "with guarded(purpose,run.root) as monitor:"
C16 | sha | cl807_wayformer_noise_production/records/CL807_MTR_CONTROL_TEST_RAW.txt | 04a78b39ca33d3747616b02ed732429c61ee8fa2584fec3379fa802b4aadff78
C17 | line | cl788_wayformer_ledger_stage_b/code/gpu_rehearsal_r4.py | 81 | contains "lines = data.splitlines(keepends=True)[-WINDOW_ROWS:]"
C18 | sha | cl807_wayformer_noise_production/records/CL807_MTR_REFUSAL_RECONSTRUCTION_RAW.txt | 33b728533bd6416b0e97aec4708de3b1d9643cd71be2ed10918d4501d4ae3b94
C19 | sha | cl807_wayformer_noise_production/SUPPLEMENT_04_CL807_r4_RESTART_AFTER_THIRD_SEED.md | 01144a8ea7f052b824ca9c701e31e105edaf082bc1535d4092a6b7ab122a3247
C20 | sha | cl807_wayformer_noise_production/records/CL807_S06_CONTROL_SCAN_RAW.txt | edc065e878dc1c4424f2b1de50928c6d59257a0284aaaae9853d750836d01bf5
N01 | nocode | 交回协调审查的准入规则适用性和失败处置请求，不是当前已有放行或新的执行指令
```
