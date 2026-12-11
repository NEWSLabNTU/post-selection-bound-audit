# CL669 把关记录与裁定：CL665 甲部（142 只读核对，停步报告）、乙部（子代理范围记录）、CL667 检查点取回

级别 1 - 写错的代价是按没核实的 142 读数、范围记录或检查点超参数去安排 MTR 与 NDPNet 的训练；恢复途径是各模型训练启动前的放行检查再核一次。
Action: approve
写于 2026-11-27 21:51，审查方（写出这三份派发的审查会话；skills 发布 `T5\cl635_skills_release_active`，research-core 与 delivery-gate-procedure 已用 Skill 工具调用）。收件：负责人；第 4 节甲、乙两小节分别转给两个执行会话。本文件取代同目录下未带 r2 的草稿（被 commit_gate 拒收：两句带行号字样的话没有标记；没有交给任何人）。输入：停步报告草稿 [G01]、142 回执的原始输出 [G02]、范围记录 [G03] 及其归类表 [G04]、取回目录里的六个文件 [G05][G06][G07]。写入目标：本目录。下游：负责人决定 MTR 的槽数与数据构建。可能的花费：乙部在本机再跑一次它自己的脚本 [G08]。

## 1 结论

- **取回交付：接受。** 检查点里保存的超参数与 README 命令逐项相同：不开朝向头、两项一致性损失都开、权重 0.5 与 0.1。NDPNet 决定里“冻结前核实”这一步到此完成，决定不变。
- **甲部：接受，不必再跑。** A1、A2、A4 我用自己的脚本从回执原始输出重算，与报告相同；A3 我直接读了回执里存下的转换器源码，结论成立，执行方没跑完的引文反例不必补。那次本机检索不算越出纪律 D。
- **乙部：接受 B1、B2；准许把它自己加的 B3 再跑一次 [G08]。** 会话临时目录算本会话自己的记录范围。
- 142 上有没有截断前场景库：从一层目录名判断不了。MTR 的训练数据从哪里建，仍是空白，见第 5 节。

## 2 核对表

| # | 项 | 我核对的源 | 结果 |
|---|---|---|---|
| 1 | 取回的六个文件的摘要 | 设备上重算 | 与交付所列逐一相同 [G05][G06][G07] |
| 2 | 取回脚本没有加载检查点 | 脚本 60 行全文 | 成立：用到的是压缩包列表与反汇编两个库；写文件用排他创建 |
| 3 | 超参数的值（交付没有解释，按派发由我读） | 反汇编原文 [G09][G10][G11][G12][G13][G14] | `output_head` 之后是假值；`pose_ac`、`head_ac` 之后是真值；`pose_lr` 0.5、`head_lr` 0.1；这些键在 `hyper_parameters` 一段之内。另读到历史步数 11、模态数 6、数据根目录是作者机器上的 WOMD 路径 |
| 4 | 压缩包成员 | `ZIP_MEMBERS.txt` 全文 | 5,044 个成员，一个序列化记录，5,040 个张量块 |
| 5 | A1：39 个文件对上游清单 | 回执原始输出 [G02] 的 39 行摘要对清单，自写脚本 [G15] | 38 相同、1 不同，不同的是 `base_dataset.py` [G16]；`config.yaml` 相同 |
| 6 | A2：142 的 `base_dataset.py` 对 241 的那一份 | 同上，对照值由脚本从本机导入测试记录读出 | 相同 [G17] |
| 7 | 解析到的源码树 | 回执原始输出里 RESOLUTION 一条 [G02] | 训练解释器解析 `unitraj` 得到记录里的那棵树，未导入目标包；`scenarionet` 在同一源码目录下，版本 0.0.1 |
| 8 | A4：两张卡 | 回执原始输出里 GPU 一条 [G02] | 两张 A100 各 40,960 MiB，已用 33,030 与 33,077 MiB [G18][G19]，本账户各 1 个进程，读数时间 21:28:33 |
| 9 | A3：nuPlan 转换器里车道边界的表示 | 回执里存下的转换器源码，我的脚本打印的相关各段 [G15] | 成立，见第 3 节 |
| 10 | 发往 142 的请求是否只读 | 请求原文定向检索写入、删除、信号、递归遍历类命令；回执元数据 | 没有命中写入、删除与信号；有一处以只读方式打开文件；远端返回码 0，标准错误为空。请求 146 行我没有逐行读 |
| 11 | 那次本机检索是否越出纪律 D | 停步报告里的命令原文 [G20]；纪律 D 原文 [G21] | **不算越出。** 检索对象是点名的三份文件加 `.\remote` 与 `.\checks`，都在该会话自己的任务目录之内；纪律 D 把“本任务在本机与服务器上的目录”列为默认已点名。命中的旧回执也是这条线自己的调用。执行方停下是谨慎，不是违规 |
| 12 | 停步报告草稿被 commit_gate 拒收 | 拒收回执末段 | 原因是一句带行号字样的话没加标记，11 条声明都匹配。这是报告工具层面的事，不影响读数 |
| 13 | 乙部 B2：四份扫描输出里“之外”的路径 | 归类表 [G04]，我按类别列出全部“之外”行 | 12 条，与记录相同：4 条是扫描输出表头里的记录路径，5 条在会话的临时目录与记录目录，3 条是被截断的半截路径（开头都是任务目录所在的盘与上层目录）。没有一条指向 T5 根目录或别的任务目录 |
| 14 | 乙部 B3 没跑完 | 范围记录第 4 节；修正版与原脚本的差异 | 差异是一行，给标准输出加出错时的转义处理 [G08]；脚本里的文件操作是读记录、写结果表，没有删除与移动。脚本 302 行我没有逐行读 |

## 3 A3 的结论（我读回执里的源码所得）

- 每条车道的记录里有：中心线折线、车道多边形、进入与离开的车道编号、左邻与右邻车道的编号、是否在自车路线上、限速。
- 道路块里的车道，另把它的**左边界**作为一条独立的线要素写出（坐标折线，类型写死为白色虚线），以边界自己的编号为键；连接段里的车道跳过这一步。
- 没有按车道写右边界；没有任何“边界在中心线上的起止下标”。
- 另有一组外围实线，由交叉口与道路块多边形的并集边界生成，与逐车道的边界无关。
- 含义（推断）：NDPNet 的地图节点若要逐车道的左右边界，nuPlan 这一侧得从车道多边形或相邻车道的左边界自己推出来，不是现成字段。按不对称方案 NDPNet 先在 WOMD 训，这一条现在不挡事，留给以后评估 NDPNet 接 nuPlan 的工作量时用。

## 4 裁定

### 甲（转给交付停步报告草稿的那个会话）

1. 那次本机检索不算越出纪律 D，理由见核对表第 11 项 [G20][G21]。不补救，不必重查那 25 行输出。
2. A3 不必再跑引文反例：审查方已直接从回执原始输出读了源码并记下结论。A1、A2、A4 接受。
3. 停步报告草稿照现在的字节接受 [G01]，不必为了过 commit_gate 重出；它的拒收回执原样留着。
4. 到此停下，已获批的观察与监视照旧。没有新的事要做。

### 乙（转给交付范围记录的那个会话）

1. 准许运行 `cl665_scope_record\scripts\scope_paths_r3.py` 一次 [G08]：照你范围记录第 5 节第 1 条写的做法，重跑 `direct` 与 `compare` 两步，输出进新的 `records\run3\`，对比仍用第一次运行的归类表 [G04]。理由：B3 是你自己加的一行，判断的是你自己的工具；第二次运行用的是与原脚本逐字节相同的拷贝，等于修正没有被试过。这一次之后无论结果如何都不再重跑。
2. 子代理在本会话临时目录里写、读、运行自己的自检脚本，算在纪律 D“本会话自己的记录”之内：那是会话自己的草稿位置，自检脚本读的都是任务目录内的文件，结果没有进入交付。不补救。
3. 交付：一份新文件名的补充记录，写明 run3 的两步各自的退出码、三条半截路径各自对应的完整路径是否在任务目录内、对比结果。若 run3 显示有路径落到 T5 根目录或别的任务目录，照纪律 A 第 7 类逐条列出。交付后停下，不必等下一次裁定。
4. 要防的失误：把编辑与运行放在同一批里发出而不看编辑是否成功（上一次就是这样）；运行前先打印要跑的脚本的摘要并与 [G08] 核对。

## 5 留给负责人的事（审查方的看法见当轮回复）

- 两张卡各剩不到 8 GiB（核对表第 8 项），MTR 的峰值显存没有实测。共卡与否仍照负责人原话“显存够的情况下”凭实测定，现在不定。
- MTR 的槽数：nuPlan 开发集与 WOMD 探针的计数已有，241 的正式计数未回。
- MTR 的训练数据要按它自己的槽数重新构建，截断前场景库在哪台，142 这次的回报判断不了。

## 6 读了什么、没读什么

读了全文：停步报告草稿、验收计划、反例输出、取回记录、取回脚本、超参数摘录、压缩包成员表、范围记录、B3 修正说明、主审查会话对上一轮交付的把关记录。用脚本读的：回执原始输出（54 行，其中转换器源码 628 行我读了打印出的四段与全部含 boundary 字样的行）；归类表全部“之外”行与各类计数；反汇编 16 万行里与七个名字有关的各行。读了一部分：发往 142 的请求（定向检索）；范围扫描记录（开头与带删除、写入标记的行）；乙部修正版脚本（与原脚本的差异、文件操作各行）。没读：四份子代理扫描输出原文与乙部第二次运行的输出（结论靠归类表与记录正文）；甲部的检查脚本与比较输出全文（我另行重算了）；两个封存目录。

## 7 我的差错

- 上一轮派发没有写明“本任务目录内的检索属默认已点名”这句话的边界，执行方因此在自己的回执目录上停了一次。
- 本目录先建成 cl668 的名字，与主审查会话同时建的目录撞号，改为 cl669；重算脚本的文件名里仍带旧号。

```claims
G01 | sha | T5\cl471_wayformer_training\REPORT_CL665_142_READONLY_STOP_20261127.md | 38f571bb246c17769a9f3912678e7b610a9a6968acb3f0f777866b99dfc88b4c
G02 | sha | T5\cl471_wayformer_training\remote\ssh142_log\0158_10.2.15.142\stdout.txt | d8c5a0b7061831b3e58ef221fe60ee385c2e6a271fce4ce15b08f95717b99ecb
G03 | sha | T5\cl649_three_model_tech_survey\SCOPE_RECORD_CL665_B_20261127.md | 2e9c6014a2bf1d76ae38c28c049889252822d4ac1dd8ada6e9c92ec0c0f5a83f
G04 | sha | T5\cl649_three_model_tech_survey\cl665_scope_record\records\run1\b2_scan_paths.tsv | d11d63f9d035460b479287b71e03b9b9b0dec2557943a7c42ee3fe80d7ae1e4f
G05 | sha | T5\cl649_three_model_tech_survey\refs\NDPNet_HF_checkpoint\NDPNet.ckpt | c437f3148045b6391a030104bf16005e2d41bee2bb208382fe44fed62413335a
G06 | sha | T5\cl649_three_model_tech_survey\refs\NDPNet_HF_checkpoint\PICKLE_DISASSEMBLY.txt | 7b1c3d25a6d701ede4bae87b6dceeb1a1deaf321f33b2462247588e265c4fd49
G07 | sha | T5\cl649_three_model_tech_survey\refs\NDPNet_HF_checkpoint\HPARAMS_AND_HEAD_KEYS.txt | d0ee22d28b993f98cb348286cf47e28f4d9fbfbf7ecc44801fede6dadc8f309e
G08 | exec | T5\cl649_three_model_tech_survey\cl665_scope_record\scripts\scope_paths_r3.py | 380bd40d2a54a41e90e8fd2ac37ca3d4d751cfd772cd587773938a1d4cb03046
G09 | line | T5\cl649_three_model_tech_survey\refs\NDPNet_HF_checkpoint\PICKLE_DISASSEMBLY.txt | 165004 | contains "BINUNICODE 'hyper_parameters'"
G10 | line | T5\cl649_three_model_tech_survey\refs\NDPNet_HF_checkpoint\PICKLE_DISASSEMBLY.txt | 165018 | contains "BINUNICODE 'output_head'"
G11 | line | T5\cl649_three_model_tech_survey\refs\NDPNet_HF_checkpoint\PICKLE_DISASSEMBLY.txt | 165020 | contains "NEWFALSE"
G12 | line | T5\cl649_three_model_tech_survey\refs\NDPNet_HF_checkpoint\PICKLE_DISASSEMBLY.txt | 165026 | contains "NEWTRUE"
G13 | line | T5\cl649_three_model_tech_survey\refs\NDPNet_HF_checkpoint\PICKLE_DISASSEMBLY.txt | 165111 | contains "BINFLOAT   0.5"
G14 | line | T5\cl649_three_model_tech_survey\refs\NDPNet_HF_checkpoint\PICKLE_DISASSEMBLY.txt | 165114 | contains "BINFLOAT   0.1"
G15 | sha | T5\cl669_gate_three_deliveries\RECHECK_142_run1.txt | d1b57e33bd068af4b5abf8104fad6150390d9d0c73adf7463c8d37a4d2b7f892
G16 | output | T5\cl669_gate_three_deliveries\RECHECK_142_run1.txt | regex A1 list=39 observed=39 same=38 different=1 missing=0 | exactly 1
G17 | output | T5\cl669_gate_three_deliveries\RECHECK_142_run1.txt | regex equal=True | exactly 1
G18 | output | T5\cl669_gate_three_deliveries\RECHECK_142_run1.txt | regex "used": "33030 MiB" | exactly 1
G19 | output | T5\cl669_gate_three_deliveries\RECHECK_142_run1.txt | regex "used": "33077 MiB" | exactly 1
G20 | line | T5\cl471_wayformer_training\REPORT_CL665_142_READONLY_STOP_20261127.md | 13 | contains ".\remote .\checks"
G21 | line | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 43 | contains "默认已点名、不必再问：本任务在本机与服务器上的目录"
```
