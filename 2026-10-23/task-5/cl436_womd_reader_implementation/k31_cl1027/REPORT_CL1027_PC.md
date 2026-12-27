# CL1027 丙段｜31 槽 WOMD 主读取候选与 PC 合成验收
Tier 1 - 误判会把演练结果当成正式模型证据，可在本机重新构造核实。[N01]
Action: none

**合成验收 R-1 至 R-7 通过。** NDPNet 走了三颗独立子进程及联合；DenseTNT、Wayformer 和 MTR 各测一个合成窗口。此处只证明替身路径和所列取数性质。四线的真值准入、实际账本身份与整套登记量仍有缺口。[C05][C06][C07]

## 0　交接与范围

[甲段](SURVEY_CL1027_r2.md) 记录派发回执、逐条核对、各线管辖和前提，另附 [乙段](DESIGN_CL1027.md)。沿用 CL635 纪律 v4 和审查工具 v6。未见推翻共用主入口的事实。MTR 的复现登记和 WOMD 附录在指定范围未定位，Wayformer 缺顺序对照源，NDPNet、DenseTNT 有较新的第二稿。条文未定处以替身声明和缺失项保留，未启动真值流程。[C01][C02]

[候选](candidate/reader.py) 第 21–37 行声明模型和字段，第 62–149 行重建物理键并接两种分片和 SQLite，第 150–225 行评分、组装特征、调用折外核并配对，第 226 行起主读取，272 行起联合。主读用合成源回调，顺序为独占访问记录、资格过滤、原菜单打分、按折拟合、发布摘要和完成状态。W4 取 N6 减 C-eval，W2 取 S 减 N6。[C05]

## 1　先定计划再验收

首次执行前的 [验收计划](ACCEPTANCE_CL1027_r2.md) SHA-256 为 7b8c7200c12048341fff4a92c2f52b5216ee0344a8ebc8541a6135169d6c5ff9。首轮入口及两次夹具修正的摘要在计划、[第二轮记录](records/pre_a2.txt) 与 [第三轮记录](records/pre_a3.txt)。最终用 PC Python 的 -B、-X utf8 选项执行 candidate/accept_r3.py，参数 a3。独立新目录可复现；保留已运行目录。[C03][C04][C06][C12]

| 行 | 实测及反例 | 解释边界 |
|---|---|---|
| R-1 | 20261006 原入口和 14 槽兼容路由分别得到 46 个最终窗，全部 20 个文件逐字节相同。状态多一字节与 14 槽输入按 31 槽解析均被检出。[C07] | 兼容行委托冻结入口，测的是路由保真。另有菜单负例；没有用 31 槽核重算 AutoBot。[C05][C06] |
| R-2 | 三颗各逐格核对 2821 个替换收益，包括 31×32 的非方阵，转置与单个错槽均被检出。[C07] | SQL 按物理键重排，另核原生、删除、换序与正赢家，候选从 0 起。[C05][C06][C13] |
| R-3 | 各颗在未提供噪声输入时完成，注入打开噪声文件的探针均拒绝。[C07] | 仅 31 槽主读。监听检查路径中的 noise，另从入口走读确认输入依赖。14 槽原版仍用自带合成回执。[C05][C06][C14] |
| R-4 | 联合前有三套访问、完成和标量文件，联合后另查汇总。插入合成标记、逐帧列均被检出。[C06][C07] | 查了输出字段和数组形状，未做信息重构攻击或操作系统防转储测试。14 槽构造器的合成输入文件独立存放。[C06][C14] |
| R-5 | 每颗 40 次场景回调均能先读到主读记录。重复准入新增回调数为 0。另一次夹具在首个回调中断，仅保留一条访问记录，再入被拒。[C07] | 同一模型、同一演练根的排他创建。真实跨根授权与运行控制器未接入。[C05] |
| R-6 | 植入正负收益并核每颗 35 个最终窗。错移场景、交换种子或反号均检出。独立 C、N6、S 例给出 W4 正 4、W2 负 3、W1 正 1，单位 mm。[C06][C07] | 检查原动作收益、方向和配对，未对全部嵌套调参另写第二个求解器。[N01] |
| R-7 | 只有两份完成记录时拒绝；三颗齐后用同一场景顺序合并，两个特征视图的 W1–W4 点值与带端点经独立索引重算通过。[C07] | 本次三颗均过 CV 门。少过门、后备种子和未定的披露句式不在本次实测中。[C06][N01] |

[完整原始输出](records/a3_raw.txt) · [合成联合输出](records/a3/NDPNet/joint.json) · [检查脚本](candidate/accept_r3.py)。合成数值不进入论文的模型结果。[C04][C06][C07]

## 2　与真实输入的差别

- 形状与规模。14 槽小队列用原 cohort 构造，48 个缓存窗，两个缓存窗无效。31 槽用内存 SQLite、六路 60 帧双精度，截前 30 帧计分。每颗 40 个输入，35 个有效，5 个首帧无效。真实队列过滤前 5858 窗。MTR 只演练 64 路原生取胜，保留六路与原生故意不同，未签的 F0 和 W 不作推断。Wayformer 只测六路全长输入以及 36 列形状，DenseTNT 只测 SQL、原分数与两套特征形状。[C01][C05][C06][C07][C13][C14]
- 空值与顺序。含无候选窗、弃权、无 U32 支持、重复最高分、非词典序 ID、跳号和逆序插入，按存储序号重排。未覆盖全部无效类型、真实原生失败和标注缺失。合成 CV、历史上下文及训练表是构造值，世界坐标测试用平移和零航向，未核真实非零航向与外部表连接。[C05][C13]
- 进程与环境。基线和兼容各在单独子进程内以 standin 调用 run_seed 和 arms 钩子。Windows 测试层代替 Linux 环境建立，固定计时与状态时间，模拟 shell 路径解释；未读取内核末尾 RSS。cl162 来自允许范围内 MTR 的 PC 副本，两份模块的文件摘要与 dev35 正式清单中的外部依赖不同。两侧共用同一副本，未把它认作签发字节。31 槽每颗独立单进程，联合在父进程仅读产物。真实规模内存、容量、源身份和部署可靠性均未测。[C03][C04][C05][C06][C07][C14]
- 生产差距。候选接受已解析的名册、窗口与预测回调，尚需实际目录、分片摘要、跨表映射、挂载和一次性放行的绑定。当前聚焦原菜单、可用性与 W 的共同计算路径；完整注释分层、原输入跨种子包装、供体及训练描述表、所有特有对照与文字未逐行移植。MTR 没有擅定拟合视图，当前不能出 MTR W。噪声、构造／伪真值专项、两颗后备和 S5/S6 句式按照派发留在设计或待定阶段。[C01][C02][C05][N01]

## 3　首错和修正

1. [a1](records/a1_raw.txt) 在原入口导入 analysis_core 时遇到 Python 3.9 的联合类型注解求值错误。保留 [诊断](records/a1_diagnosis.txt) 和 [差异](records/a1_diff.txt)。第二版检查器只延后该模块注解求值。[C08][C04]
2. [a2](records/a2_raw.txt) 两侧完成，逐字节比较在状态文件停下。[独立差异](records/a2_diagnosis.txt) 显示只有 time 不同。writers.py 第 171 行执行函数内导入，原夹具固定时钟漏接 common.now。补接计划内的同一时钟后完整重验，未删除产物或排除字段。附 [原因](records/a2_reason.txt)、[夹具差异](records/a2_legacy_diff.txt)、[入口差异](records/a2_entry_diff.txt)。[C09][C10][C14][C07]
3. 甲段首稿第 15、16 行补表格句内证据标签，计划首稿第 2 行补检查脚本标签，保留首次 REFUSE。Wayformer 摘录器首错及新版见甲段。父会话一次提前查看仍在生成的标准输出时，文件尚未生成，退出后已从同一文件取回。会话导出第二页改按分页返回的 items 取出。[C01][C04][C11][N01]

## 4　前提与操作底单

第 0 节以甲、乙及其底层来源为前提。第 1、2 节以候选、计划、构造器、执行记录及 a3 产物为前提。第 3 节对应 a1、a2 原件、修正说明及差异。工具是各验收、提取、诊断与扫描脚本，背景是研究技能、纪律及会话安排。无法核实的外部输入列在甲段和第 2 节。[C01][C02][C03][C04]

[摘要清单](PACKAGE_SHA256SUMS.txt) 用 T5 相对路径，含代码、依赖、原始观察及 a3 输出，不打包生成的输入树。[操作记录](records/turn_scope.jsonl) 取自本轮 Codex read_thread 至第三轮运行后摘要复查，含 255 条 shell 记录、11 条补丁记录及子代理活动。工具与前提按 [逐条标记](records/premises.tsv) 和甲段附表对应。[扫描输出](records/package_scan.txt) 未命中破坏性或远端命令。扫描是命令文本匹配，未展开每个导入。其后仅归档、回读和提交检查。代理范围另附 [Wayformer](wf/records/tool_scope.txt)、[MTR](mtr/records/commands.txt)、[NDPNet 与 DenseTNT](nd/records/COMMANDS.txt)。本轮只用 PC，未连接服务器、打开评估真值或共享访问日志。[C04][C11][N01]

```claims
C01 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\SURVEY_CL1027_r2.md | f84fd58149d84ecd4575b1742a34ed0b0d7df4dba8040200804878b2faaa10c3
C02 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\DESIGN_CL1027.md | 01a062ac6f57d01a5c332733940c4a3f214c2efb074364a2a3435ad506470f85
C03 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\ACCEPTANCE_CL1027_r2.md | 7b8c7200c12048341fff4a92c2f52b5216ee0344a8ebc8541a6135169d6c5ff9
C04 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\PACKAGE_SHA256SUMS.txt | f9bf407937b3b1addba4a25d2630c28070d9e0fa7ceab0fc0cd909283590e5c4
C05 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\candidate\reader.py | 62556a4b3b28f9fd964525111444e2304d688f43511eddaa1a2c8808d06ac497
C06 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\candidate\accept_r3.py | 544ea3a2f00a5cbf7b04bee8c5ca2ea96fffc606eddc97f2119cd34cdb4cabfc
C07 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\records\a3_raw.txt | 275b2c2574a19685efa737901d1587daa83e3aaafd8cb62a6c77b504525be441
C08 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\records\a1_raw.txt | 34a27ece1bc9590f7ddfafc3a15f2844f4593f02c392970411d761541c117423
C09 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\records\a2_raw.txt | d95c939a88714953e60c4d1bf8d8a2b01a001332902c7f918aefdd5fae7812aa
C10 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\records\a2_diagnosis.txt | 1dba088c48dbf5b114ba367affb77107434890b5562718c6a50489090cf8e8b5
C11 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\records\package_scan.txt | c82666a4d1567bf3de47193c21816576386c16c93f1e1897815f0fcb491dba4b
C12 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\records\pre_a3.txt | 4f291b8e1256b091ccbc935f28056015dda6700c2bcad22fdfb90cc6847b8bcf
C13 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\candidate\fixture.py | 59a51d360120bce2e1312a5ec17d979c355ac7d11e47424e0ad24b2a5c0ba430
C14 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\candidate\legacy_pc_r2.py | 1c7b064298b811d1a8f5fcca4884fc262650950acf6097ffa7f86b72e42d490a
N01 | nocode | 本次设计、估计、边界与待查事项
```
