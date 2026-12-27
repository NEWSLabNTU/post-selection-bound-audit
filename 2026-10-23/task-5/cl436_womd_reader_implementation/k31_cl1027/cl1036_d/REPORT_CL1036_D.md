# CL1036 丁段交付｜31 槽 WOMD 读取器的 PC 合成验收
Tier 1 - 只报告本机合成输入的程序性质，本段到此停止。[C90][N01]
Action: none

**首轮 R-1 至 R-11 全部通过。** 最有辨别力的结果是交换两个视图的设计矩阵后，W4 也交换，训练表置零后 W3 归零。这些是有意构造的信号，不能用作论文里的模型效果。[C01][C08][C16][N01]

## 0 依据与复现

[第 0 步](records/step0.txt) 记录了相邻回执末行 PASS、派发摘要和 C01 至 C37 引用核对。旧联合产物的两视图相同，W3 的带为 [0, 0]。未见与 CL1036 第 1、3 节相矛盾的证据。沿用 CL1027 科学约束和检查纪律 v4。[C05][C14][C90]

[验收计划](ACCEPTANCE_CL1036.md) 的首次运行前 SHA-256 为 f079ad3d19a37cd74c17544f0d68ed4f6dc5ee53d39ea76d173c79b81f5d5dd0。[首轮前记录](records/before_run1.txt) 同时绑定 [候选](candidate/reader.py)、[检查器](candidate/accept.py) 和两份沿用夹具。运行后复核五项一致。命令为在本目录执行 python -B -X utf8 candidate/accept.py run1。已有目录不复用。未改判据、未补跑。[C01][C02][C03][C04][C06][C07][C09][C12][C15]

## 1 主路径复验

|性质|观察结果与边界|
|---|---|
|R-1|AutoBot 14 槽仍委托 dev35。合成基准和兼容入口各 20 件产物全树摘要相同，改一个字节被检出。此项只验证委托路径。[C01][C02][C04][C08]|
|R-2、R-6|NDPNet 三颗各 40 窗，35 窗进入统计，各核 2821 个替换单元。转置、错槽、错窗、换种子和反号均被检出。DenseTNT、Wayformer、MTR 各测一个窗口的适配与取数。[C01][C03][C08]|
|R-3、R-4、R-5|主入口无噪声依赖，注入噪声路径打开被拒。逐层扫描检出标记和逐帧列。中断后仅留该颗访问记录，再入被拒，累计回调一次。扫描未做信息重构攻击。[C01][C08][N01]|
|R-7|仅两份完成记录时联合拒绝。三颗齐后，用独立索引重算两视图各四项的场景等权均值与 20000 行重抽区间，通过原容差。未另写独立折外拟合求解器。[C01][C06][C08][C91]|

## 2 新增准入与次序

**R-8，替代乙段设计页第 28 行原先合在一次的后续读取安排。** 每颗依次为主读数、噪声读数（0.1 m 读法子集）、曲线。后两次各有自己的准入、访问记录、产物和完成记录。此处只做用途隔离，合同未定稿，未实现后两次的评分。正式访问范围与签发另议。[C02][C05][C90][N01]

- 本版在模型和用途目录下按种子独占创建记录，读取前项时核身份、访问摘要与产物摘要。三颗共九份访问记录摘要各异。缺前项、跨模型借用、提前曲线、重复准入及缺第三项替身清单均被拒。追加后主目录摘要不变。两套附加产物均在场时，联合打开的九件输入全部来自 main。[C01][C02][C08]
- **R-9、R-10。** 每颗启动先遍历三套无标签输入，按物理身份核动作菜单、形状、Top-1、特征、名册、折、校正表及跨颗对位。将本颗已检查的输入留在内存，前颗完成记录绑定全批摘要。重复窗号、第三颗缺最后一窗预测、校正表切点逆序、Top-1 错误、CV 非有限及跨颗索引错位六例全都零文件、零回调。缺预测的窗在原夹具里会被有效性掩码排除，仍在首次准入前拦住。标签侧身份、有效帧和最终可用样本数留到回调后判断。[C01][C02][C03][C08]

## 3 视图与训练表的辨别试验

R-11 另取每颗 20 个合成场景，每折正负残差各半。几何矩阵只有一种行，权重矩阵有两种行。每个场景的 x 误差为 1.5 或 2.5 m，减去 0.25 m 后符号不变，故逐窗校正收益均应为 250 mm。三颗均过合成可用性门。下表为联合点值，单位 mm，按整数展示。[C01][C06][C08][C16]

|视图|W4|W2|W3|W3 区间|
|---|---:|---:|---:|---|
|几何|0|0|250|[250, 250] [C08][C16]|
|含权重|500|−250|250|[250, 250] [C08][C16]|

首颗两个反例分别在独立目录运行。拟合前交换矩阵使几何与含权重的 W4 分别变为约 500 和 0，方向判据拒绝。单独置零首颗训练表，两视图 W3 都变为 0，植入值判据拒绝。W2 随视图变化一并报告，未事后增设阈值。[C01][C06][C08]

## 4 替身与真实输入的差别

- 本机内存 SQLite、仿 NPZ 字段、固定构造的轨迹与折内关联，均未核真实账本、检查点来源、坐标约定或生产分片。主试验使用同一评分核。辨别试验直接构造物理菜单，不经过 SQL。附加用途仅核合成的三颗清单并调用空评分替身，不能据此认定真实噪声分片齐备或曲线可发表。[C01][C02][C03][N01]
- Windows 兼容层固定时钟、模拟 Linux 环境及路径。cl162 沿用 PC 外部副本，丙段已披露其与正式清单的差别。未验证真实规模内存、磁盘、部署或一次读取恢复。此处选择保留本颗内存快照，节省内存的分片复读方案未测。[C02][C04][C05][N01]
- MTR 登记与账本用途、Wayformer 顺序对照、NDPNet 和 DenseTNT 合同待统筹回件。MTR 未启用整颗拟合，Wayformer 未补 O，也未以零代缺。没有修订规格，没有连接服务器、占卡、读取评估真值或访问共享日志。[C02][C09][C12][C90][N01]

## 5 前提与操作范围

[前提表](records/premises.tsv) 逐行列本轮操作、引用文件与报告节。[原始验收输出](records/run1_raw.txt) 保留子进程与父进程打印，父进程缓冲使部分区间行靠后。[摘要清单](PACKAGE_SHA256SUMS.txt) 覆盖封包时的 1905 件，含合成输入和产物。清单自身、扫描输出、本报告及其回执在清单之外。[C08][C09][C10][C11][C13]

[底单](records/turn_scope.jsonl) 来自本次 Codex 会话 CL1036 轮，截到验收结束及只读复看。[扫描原样输出](records/package_scan.txt) 覆盖 44 条命令、6 次补丁，破坏性或远端命令关键字命中为零。一次进度查看早于原始输出文件生成，当时未取到末行，后据完成件确认。未用子代理。扫描不展开库内部 I/O、子进程语义及截点后操作。截点后仅导出底单、封包、取摘要、写报告及文档核验，均为本机工具操作。没有服务器观察时刻或另报缺失文件。[C09][C10][C12][C13][N01]

```claims
C01 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1036_d\candidate\accept.py | 9f77c511ade38af8810dea84345e64381b6f60cc95ab0bdf04ae7f01da0bdef4
C02 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1036_d\candidate\reader.py | b9c10bb6ab9f589e8e1fef1ee29e253ec9e42b71eb30a14b5aab8685abea3efd
C03 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1036_d\candidate\fixture.py | 59a51d360120bce2e1312a5ec17d979c355ac7d11e47424e0ad24b2a5c0ba430
C04 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1036_d\candidate\legacy_pc_r2.py | 1c7b064298b811d1a8f5fcca4884fc262650950acf6097ffa7f86b72e42d490a
C05 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1036_d\records\step0.txt | 6d1589c71a33366d50c7c405c40ea40472d418dabc8ca59ddb7cd6a1d48ce321
C06 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1036_d\ACCEPTANCE_CL1036.md | f079ad3d19a37cd74c17544f0d68ed4f6dc5ee53d39ea76d173c79b81f5d5dd0
C07 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1036_d\records\before_run1.txt | 34653431488fff37bfc07e18db935ba90b24228ae5857e5af997d80326a06507
C08 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1036_d\records\run1_raw.txt | fa88c05a88fa570ef22de51217d8d77e553190f4666f620c9902db211641acfd
C09 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1036_d\records\package_scan.txt | f8339fb95b9d21714727a38b9b7326061da8c0e9ff56c01ba578068b51fd6169
C10 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1036_d\records\premises.tsv | 68c8ca6d1f56ff9968c8c576dd028aed9e08b12f59f8eb7fb7b5f6801dd2ad11
C11 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1036_d\PACKAGE_SHA256SUMS.txt | 6b152047fd26b25134942c7ffdcb2c4d90dae00a16aed66bf17811ba635d675e
C12 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1036_d\records\turn_scope.jsonl | 93e6b9da7a81fdc7032c0899b5dd6dcd0531bc9843f06b11aba3fa72dfb69b25
C13 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1036_d\package.py | 57aa42254dead7fcb37b00aa96ef33fb2330dcf4878f58fae400b7adee2f82b5
C14 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1036_d\step0.py | 8bf0782ccb4a733ec5fe5a7d0b87cbe333d308e263294b81988392304854c008
C15 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1036_d\CLAIMS_ACCEPTANCE_CL1036.txt | dc76a79571c5081883723990c8e106d1397cc92a0370b47a41f12948270f6f95
C16 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1036_d\records\run1\signal\NDPNet\main\joint.json | ed1c438878cbe041803b2ebbd2cc19de0fdd422e6ffd33d4d392aefc82d32dc1
C90 | sha | T5\cl1036_gate_cl1027_k31_reader_pc\GATE_CL1036_CL1027_READER_AND_SUPPLEMENT_01_r3.md | 69614c1a5fb013d940930a4ec4fccf0eade32a41277cda345dd4767dfbfe113f
C91 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\ACCEPTANCE_CL1027_r2.md | 7b8c7200c12048341fff4a92c2f52b5216ee0344a8ebc8541a6135169d6c5ff9
N01 | nocode | 本次设计、估计、边界与待查事项
```
