# CL965 第二阶段交付

Tier 1 - 本交付记录可重做的开发子集、合成分析及本机合成删除演练。
Action: none

## A1 正对照与删除时点

**A1 通过。** 在 243 从三段已选 dev 录制的四份 DB 分片独立导出 55 个键。随后由另一进程读取 `dev2915.cbound.json` 对应行，期望 55、观察 55，逐个同序，双向差和两侧重复均为 0。`cbound`、场景与 H5 均未作为枚举器的输入。[C01][C03][C07][C08][N01]

**删除点在同批 243 场景转换成功结束之后。** 按已查明的链路，先运行读取 DB 的独立枚举器，再运行同样读取 DB 的转换入口。后一进程成功退出为本链路最后一个 DB 读取方的完成点。`readers_done.py` 在两者均成功、提取清单字节未变时，才写出含 `list_sha256` 和两个结束时刻的回执。场景传输和 241 的 H5 构建、检查接的是各自的物化输入。本次历史 dev 子集复核的最后一次 DB 读取是 243 枚举，记录 UTC 15:53:36，采用 243 主机时钟。该演练不产生可用于真实批次的删除回执。[C04][C05][C07][C15][C20][N01]

## A 四项绑定及保护读集

两份补列源文件的实算摘要均符合登记。四项脚本或配置的版本、完整摘要和接口见 `SOURCE_BINDINGS_CL965_STAGE2.txt` 及 `INTERFACE_CL965_STAGE2.md`。取用 243 上实际产出开发锚点的 Task B v3 程序和配置，其调用根据 DB 序列使用 Unix epoch 相位、15 秒步长、25 毫秒闭区间最近映射并在并列时取较早源时刻。资格同时要求单分片的 81 帧携带窗口与 51 帧 ego 有效性，跨分片同键冲突处置与最多 20 个的整数秩选择沿用 Task B。源坐标仅用于原资格与重叠结构核对，输出只保留身份、计数及摘要。[C02][C06][C07][C08][C18][C20][N01]

241 用补充 07/08 的指定 H5 和已以摘要对应到 243 的场景副本。原写入器摘要相符。保护侧读取 H5 身份及每个 ego 的 30 个权威有效性位，并调用登记的资格函数。观察为 55/55 键、1,650/1,650 位相符，0 个部分有效排除，55 个合格，其中按 7a 历史计数 54 个可替换。传给决策进程的数据列仅为 `key` 和 `qualified`。[C09][C11][C20][N01]

| 性质 | 期望 | 观察 |
| --- | --- | --- |
| P1 | DB 独立枚举，逐个同序对账，从 H5 枚举的输入必须拒绝 | 55/55，顺序相同。H5 路径变体被拒绝。[C07] |
| P2 | 双向差与两侧重复都可检测 | 正例计数全为 0。多余、遗漏、期望侧重复、实测侧重复四种单项变体各只命中对应计数。[C07] |
| P3 | 决策侧只读安全投影，直接打开 H5 时拒绝 | Landlock ABI 4。正例成功读取类为运行库／程序及安全投影；反例只有运行库／程序的成功读取，对 H5 的权限拒绝 1 次，符合期望。[C09][C11] |

**读集核对修正。** 首次 SSH #5957 的 H5 掩码核对和两次决策探测已运行，但分类器以退出码 1 拒绝出具汇总。#5958 从原始轨迹明确了遗漏：打开代码目录及建立规则用的 `O_PATH` 描述符。`decision_trace_r2.py` 仅为原轨迹补上这两类，并区分定位句柄与有数据读取能力的打开。#5959 在原轨迹上重算通过。未重跑保护侧，也未重开 H5。[C09][C10][C11][C19][N02]

## B 合成接入、分析与表

两个独立合成文件带各自摘要，读回后按系统和窗口键连接一次。12 个新增双带对比和 θ1–θ4 共 16 张表，每表三个系统及共同支持均值，文件接入结果与内存路径一致。给定相同日输入，新增聚类实现与冻结位移 `bands.py` 两项逐字段比较相同。合成记录另外核实 θ 零宽、正最大分量回退、A-S 的精确等概率平均及四种位置读法。实际 7b 的损失连接及 θ 参照目录由下游授权调用绑定，本次输入均为合成。[C12][C13][C17][C20][N01]

| 性质 | 期望 | 观察 |
| --- | --- | --- |
| P4 | 同完整签名共用一束，不同车日的同层形状不允共用 | 合成主批共用 1 束，等层数异日用例分配 2 束。把第一束给第二组时拒绝。[C12] |
| P5 | 重复车日属于输入完整性错误，缺期望城市层属于统计不可用 | 重复车日返回完整性错误，缺层返回不可用，保留原因且无无限端点。[C12] |

## C 删除脚本与本机演练

保留 CL968 原脚本，另存 `cl965_delete_extracted.py`。读者完成回执内的摘要须等于该批清单原始字节的摘要，才进入原路径和文件检查。原十五例及一个异批回执例共 16/16 通过。异批回执退出码为 3，该合成批的五个列名文件均在。合成 `--check-only` 例核对五条且删除 0 条。首次从默认沙箱启动 WSL 被 Windows 拒绝，之后通过受审工具运行原样本机 WSL 命令，保留两个结果文件。运行目录须直接指向解包 DB 的目录，地图参数须为共用地图目录；真实第一批删除前先 `--check-only` 并报条数。[C05][C14][C15][C16][C20][N02]

## 前提清单与执行范围

| 角色 | 证据 | 支撑范围 |
| --- | --- | --- |
| 前提 | Stage 2 原派发、补充 01 与对应 PASS 回执，登记 11.21、4.2–4.5，Stage 2 冻结修订 | A–C 授权、科学口径和停点 |
| 前提 | 243 Task B v3 源码、配置与 dev 提取成员表，`dev2915.cbound.json`、CL968 指定子集和写入证据 | A1 独立枚举、四项绑定及删除时点 |
| 前提 | `NL/task_A/code/eligibility_v1_0_1.py`、登记的 CL78 单文件、冻结写入器、243 场景字节清单 | A5 的评分掩码、原生过滤及计数 |
| 前提 | 冻结 `stat_inference.py`、历史 `report.py` 及 CL949 `bands.py`；两个独立合成文件与本机 B 回执 | B 的算法、参考及验收 |
| 前提 | 统筹 22:49、21:52 转告，原 CL968 脚本及旧十五例 | C 的读取时点、最小修改及演练边界 |
| 前提 | SSH #5952–#5959 的 `request.txt`、`meta.json`、`stdout.txt` 与 `stderr.txt` | 服务器资源、范围、执行和分类修正 |
| 工具 | `exec2` 下的核对和包装脚本；既有 SSH 包装器、WSL、本机提交检查 v6 | 文件身份与证据复现 |
| 背景 | 第一阶段交付及原停止记录 | A5 投影和隔离复用，第二阶段授权补齐 |
| 尚待正式绑定 | 7b 批准输入、生产调用和实际标签连接授权 | 本演练未调用正式发布链路 |

Codex 手工扫描覆盖本轮本机命令和 SSH #5952–#5959。只连接 241、243，SSH 每次先记录 GPU／内存，作业使用 CPU 与 `nice -n 19`。远端写入集中在两个指定 `cl965_stage2` 目录。无开封、留出数据访问、服务器删除或子代理调用。唯一的文件删除由本机合成夹具执行，范围是该夹具新建的 `/tmp` 文件树。资格和计数源码在 241 的保护进程中按摘要从载荷导入，未在远端另落源文件。未向实际结果作任何收益解释。[C01][C02][C07][C09][C11][C13][C14][N02]

```claims
C01 | sha | T5\cl965_heldout7b_apply_entry\DISPATCH_CL965_HELDOUT_APPLY_ENTRY_STAGE2.md | a28897d620932a81e977498049227e0a4349db6e8029443fbe0b6ce161235161
C02 | sha | T5\cl965_heldout7b_apply_entry\SUPPLEMENT_01_CL965_STAGE2_SOURCE_SCOPE.md | bdcf345216ac59af042b81cf5e368301380e7935c3cd771cb04d640bf180f143
C03 | sha | T5\cl133_dev_to_241_and_783\deploy\inputs\dev2915.cbound.json | 7ac982fa92afaf9b44642db754195a5a588f55d3080c478a6ba029c729e24e9d
C04 | line | T5\cl968_heldout7b_cl965_supp01\COORD_RELAY_2026-12-05_2152.txt | 5 | contains "该批数据库的全部读取方都已完成"
C05 | line | T5\cl968_heldout7b_cl965_supp01\COORD_RELAY_2026-12-05_2249.txt | 4 | contains "回执内须含本批清单的 SHA-256"
C06 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\5953_10.4.42.243\stdout.txt | 1aebdb5b5f681991d3bcae776efeb903849bb159f7c3363fb5366203cdf9dcdc
C07 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\5956_10.4.42.243\stdout.txt | 612ca2470f53733e4d5c65447a7851953f2da79825b87e8586ed8b527472994f
C08 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\5954_10.4.42.243\stdout.txt | edb0f9c01305776691585a689df3e87083f781708f6f1dcfe36e2296d00c4a1d
C09 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\5957_10.4.42.241\stdout.txt | b04e19a49fc853b2cd2412ca88e9d44ec8418c0fe58ef7261192914d1dd647c4
C10 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\5958_10.4.42.241\stdout.txt | e924f1f4689da5b1fe0042b0456b2aca35469f0379db1625222a4432d8d08b6d
C11 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\5959_10.4.42.241\stdout.txt | 00815d81673a6e2a7575fc56d658ac5663ed8219d479cc0d99286d5883c3e060
C12 | sha | T5\cl965_heldout7b_apply_entry\exec2\records\B_run.txt | f1961f0e09a1355e522f3b91f3dac71bd03ecd0c70c64a9224622b1feb999ea6
C13 | sha | T5\cl965_heldout7b_apply_entry\exec2\records\B_join_run.txt | 3cd018ea459094bc2bb642b6b8ddc5600372ba2999f30475b6c3a6072be49be4
C14 | sha | T5\cl965_heldout7b_apply_entry\exec2\records\C_run_wsl.txt | 5764cd8cd93921845c22c9623e8552bf0ee08f33e466bd51b48fcfb86eccd248
C15 | sha | T5\cl965_heldout7b_apply_entry\exec2\readers_done.py | 120f1f6f719a74d2decdf35007f1217eb53031ad3b9ab261863ab592271f1711
C16 | sha | T5\cl965_heldout7b_apply_entry\exec2\records\C_run.txt | 2c599972c0a3a20dfc59e6350cc61e3ead3af1f773b02caed6140bbb88bc0312
C17 | sha | T5\cl965_heldout7b_apply_entry\exec2\records\synthetic_tables.json | c0360bb6b7c73e93a4272d8ed3ac42c3f8697574b0f2b5112a3d5ce1dc10c4d9
C18 | sha | T5\cl965_heldout7b_apply_entry\exec2\SOURCE_BINDINGS_CL965_STAGE2.txt | f87f5b0c2014f1d9daa9cc9d049f57414e13642ad4eec2561170f18171efd721
C19 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\5957_10.4.42.241\stderr.txt | be3a12436ab660ed99e764b471aebfff7d7b00e2ddc5385b309bc3dd50fd653e
C20 | sha | T5\cl965_heldout7b_apply_entry\exec2\INTERFACE_CL965_STAGE2.md | 39f6155736c2f5dd8ff0ba8e1f24ef344ef52d48d5aac202b728dbf50cbc82bb
C21 | sha | T5\cl965_heldout7b_apply_entry\exec2\ACCEPTANCE_PLAN_CL965_STAGE2.md | ef95415bed958e9cb719cc46aa770c0ff4aa10856a48f68de79cffa6fa9a65d7
N01 | nocode | 报告范围、实测和交付状态
N02 | nocode | 演练权限、处置经过和命令扫描
```
