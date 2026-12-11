# CL812 · Wayformer 20261006 开发打分两入口合成演练交付

Tier 2 - 错把合成数值当成开发结果，或错用 818 窗半成品，会使真实访问的依据失效。交付已冻结的入口和分范围的回执，真实访问留待另行放行。
Action: none

## 交付结论

1. 本轮完成派发 r2 及补充 01–06 所要求的合成演练。四窗配对演练已由负责人接受，实际 818 窗拒绝、完整 matched 的身份与数值比较、复制后的全文件核验及全期训练护栏现均有回执。全部 H5 打开均针对 241 一次性目录中的合成文件，访问条目在演练副本内。完整证书齐备后的最后一次配对整链另候通知，实际开发访问另行放行。[C01][C02][C03][C04][C08][C09][C10][C11][C12][C13][C14][C24]
2. 两个入口共用 `exec/scoring_entries.py`，命令行模式为 `f3` 和 `score`，另有不取真值的 `a1` 组装模式。入口代码 SHA-256 为 `595839d1b46373b0f402af439befdbb0f1d8bb227ab4276b57304784fd8fbe5d`。注册原包和部署成员列于 `records/candidate_01_manifest.json`，本机复核八个核心源码摘要与该清单一致。241 根目录为 `/home/thsxw/cl812_s06_rehearsal_01`，运行目录为其下的 `candidate_01`、`paired_run_01`、`full_run_01`。验收计划 `ACCEPTANCE_PLAN_CL812_S04_S05_CANDIDATE_01.md` 在首次入口验收前冻结，SHA-256 为 `d4a016e7eedc8ff2697dfe9eb60a2de1e381aaae6a48e5418a387fad567703cb`。[C03][C05][C06][C07][C08]

## 验收与数值

| 计划项 | 实测结果 |
|---|---|
| 1、3 | 四窗演练中，真实 H5 路径、前置回执缺失、摘要或绑定不符等 27 个入口二反例在打开前被拒绝，日志未增加。名次与 B10 回执按 CL807 格式构造。另用已转移的实际 818 窗半成品验证，入口检查证书 INDEX 时返回错误，访问日志摘要与启动前相同。[C03][C04][C11][C12] |
| 2 | 2,915 个正式窗中，795 个 matched 窗覆盖 40 个车日。A1、F3、证书侧描述函数的评估身份摘要相同，完整 F3 读取 795 个不同窗。第 4722 号调用独立从登记窗名单与 matched 名单复算身份摘要，单改锚点的反例产生不同摘要。[C08][C09][C10][C28] |
| 4、7、10 | 打开后、读取窗前核对整份合成 H5 的摘要。故意登记错摘要的访问被标为不可采用；正常评分复用已取原件。身份去重、重复读取拒绝及输出字段反例已在四窗演练复核。[C03][C04][C24][C27] |
| 5、6、11 | 原包正式侧和证书侧共 10 份文件逐字节相同。T6 和分解残差故障各保留受影响窗全部 3,256 行，实际超限行分别为 104 和 1。只移除原函数两处超限抛出后，同输入算术逐行逐位相同。非有限值、形状异常的窗各自只记原因，其他窗与参照一致。[C03][C04][C05] |
| 8、9a、13 | 正式结果先落盘；证书读取和证书侧 F3 故障均保留正式回执。主路径失败时备份保留同一结果。四窗同车日时两项比较均不可计算，均值和上界均为空，身份与四窗 F3 相同。调查完成并获负责人 include 的处置通过；去掉负责人处置引用在打开前拒绝。[C03][C04][C27] |
| 9b | 用完整正式账本的 S0、同一套合成真值，直接调用入口二描述函数。两项比较的均值、上界与入口一逐位相等，评估身份相同。单改一个参评窗一个计分帧的 x 坐标后，两项均值均变化，身份和本次上界保持相同。[C09][C10][C28] |
| 12 | 60 批中位步时基线为 0.392662320 秒，停止线为 0.431928552 秒。12 月 1 日 00:06:00 至 03:45:57 共记录 32,045 批，峰值为 0.408498675 秒。1,139 份阶段读数及结束读数使用同一基线、连续偏移和计数。冻结检查器的等于停止线反例按预期失败。[C13][C25] |

以下均为合成轨迹上的比较，单位为毫米。负值与上界仅用于核对两个实现的算术。[C09][C10]

| F3 比较 | 两侧共同均值 | 两侧共同上界 | 单坐标改动后均值 |
|---|---:|---:|---:|
| top1 对 CV | −667.907419428592 | −593.3075851641711 | −667.9070969618309 |
| minADE6 对 K6 | −480.6157543854977 | −435.9508247906133 | −480.6157412050601 |

## 账本、磁盘与访问材料

241 在 `ledgers` 中共重算 7,492 个文件、28,578,608,012 字节，逐文件 SHA-256 全部与源端清单相符。完整清单的摘要为 `6a3eb32b8909eb05e30761bca2108741e6aeead42055dc9ac8841f85ac2e623b`。源端清单保存在 `records/S06_TRANSFER_03/source_sha256.json`，241 对应原件为 `ledgers/verified.json`。第 0 步于 11 月 30 日 23:42 实测 241 的 /home 可用 3,070,986,027,008 字节；当时 142 的第三颗训练 20261008 正在运行，读数为 epoch 103。本轮选择限速 8 MiB/s 复制，由原滚动训练步时护栏决定是否停传。[C08][C13][C14][C18][C25]

| 241 目录 | 文件数 | 字节 |
|---|---:|---:|
| ledgers/pair_formal | 11 | 57,041,069 |
| ledgers/pair_certificate | 11 | 57,204,032 |
| ledgers/formal | 5,833 | 19,399,566,944 |
| ledgers/partial | 1,637 | 9,064,795,967 |

完整正式账本的 INDEX、两份四窗 INDEX 和半成品 HEADER 的完整摘要分别列在 `records/S06_CLOSEOUT_RAW.txt` 末尾四个 LEDGER 行。半成品实有 818 个 NPZ 分片，缺少最终 INDEX。实际拒绝发生于打开前的 INDEX 文件核验，详细异常和启动请求摘要见拒绝回执。[C08][C11][C12][C14]

两个未签解锁草稿分别为 `drafts/minimum_usability_gate.unlock.DRAFT.json` 和 `drafts/scoring.unlock.DRAFT.json`，各自 SHA-256 见同页 C19、C20。两份草稿绑定 20261006 和 Wayformer 计划，登记路径和口令留待放行；`drafts/DEV_TRUTH_ACCESS_LOG_ENTRY_DRAFT.md` 给出两个用途的条目。所有演练均未向共用日志追加。[C02][C19][C20][C21][C24][C27]

## 工程处置与复现

- 本版按补充 07 取代首次提交的报告。C21 引用 drafts/ACCESS_LOG_ENTRY_DRAFT_CL812.md。本任务编写的条目模板只含待填字段、填写说明和正式账本的登记摘要，不含来自真值文件的内容。副本与原草稿逐字节相同，原草稿名含受保护字样，提交检查不读。[C21][C31][C32]
- 首次报告因 C21 的路径被拒；首次停步记录因 Tier 行缺引证标签被拒。两份原始输出均已留档。此次只修订报告引证，演练结果沿用原回执。[C31][C32][C33]

- 上轮解锁摘要命令把通配符传给 LiteralPath，首次响应保存在 `records/S05_HASH_TOOL_FIRST_RESPONSE.txt`。补充 06 批准按确切文件名处理。新脚本 `exec/s06_step0.ps1` 核对收到的字节及最终 CLAIMS，逐个确切文件名核算摘要。四窗既有验收继续有效。[C01][C02][C03][C23]
- 首次中断处，第 64 批有双端回执。对照本机保存的 142 原始批次、241 文件和 142 的限速重读，460 个文件或前缀共 1,573,862,893 字节全部相符，其中第 65 批的 25,165,824 字节已完整接收。从第 66 批用新批次文件接续，原来尚未写满的文件另存于 241 的 `s06_batches_02/interrupted`，核过其摘要后保留原件。[C08][C15][C26]
- 第 4350 号 241 包装器在 420 秒时超时，此前第 66–778 批均已取得双端回执。只读诊断第 4352 号见到正式目录已有 3,910 个文件，原操作随后完成。新脚本 `exec/s06_resume_after_publish.py` 核对这 713 个批次的回执并取回原操作的正式账本校验清单，清单与原请求内绑定的源端逐文件摘要完全吻合。剩余半成品从第 779 批写入新批次目录 `s06_batches_03`；较长的校验操作采用 5,400 秒 SSH 超时。一次本机进度查看早于控制台文件首次写出，改用存在性检查读取进度；该观察不参与任何验收判定。[C08][C16][C17][C22][C29]
- 两次接续均保留旧批次与首次输出。操作源码、时间、SSH 编号和退出码见 `records/S05_STOP_SCAN.txt`、`records/S06_CLOSEOUT_RAW.txt`。32,045 批护栏记录按原时间次序交给计划已绑定的检查器。验收入口、检查器、窗集、评分算术和容差沿用冻结版本。[C03][C05][C07][C08][C13][C25]

## 前提文件和核对范围

| 角色 | 支撑的结论及原始位置 |
|---|---|
| 前提，1–2 | 原派发、补充 01–06、各步停步与裁定、冻结计划和候选清单。补充 06 的确切摘要与同目录最终通过回执一致；实收四窗回执同其裁定相符。[C01][C02][C03][C04][C05][C07] |
| 前提，四窗 | 第 3593 号 241 的 stdout 第 35–74 行，第 3618 号 stdout 第 35 行，第 3619 号 stdout 第 35–96 行；请求、输出及错误摘要均已复核。[C03][C04][C27] |
| 前提，完整 matched 与半成品 | 第 4359 号 stdout 第 35–36 行；第 4409 号 stdout 第 35–42 行；第 4722 号 stdout 第 35–36 行；第 4723 号 stdout 从第 35 行起。取回的 JSON 逐份与原件的长度、摘要核对。完整车日和窗数、数值正反例及 818 窗打开前拒绝各自有独立回执。[C08][C09][C10][C11][C12][C28] |
| 前提，传输 | 逐批发送与接收回执、142 原计时轨迹的持续读数、241 四份角色校验清单、最终第 4721 号 stdout 第 1 行。首次磁盘与账本体积见第 0 步读回件。[C08][C13][C14][C15][C17][C18][C25][C26] |
| 工具、背景及范围 | 本机核对脚本、指定的两套 SSH 包装器、其本任务调用，及候选引用的 CL149、CL131、CL100、CL788、CL807 和第一阶段打分包。较早阶段沿用各停步报告的前提与扫描件。新增扫描逐条列出本次源码的文件操作、两次接续的 SSH 编号及返回值；扫描范围为本任务源码、当前记录和本任务包装器回执。补充 02 未开放的其他会话和受保护数据未检索。[C03][C07][C08][C15][C27] |
| 尚待另行放行 | 完整证书的最终 INDEX、真实名次及 B10 回执的负责人绑定、签署后的解锁和完整配对整链回执。本轮只对指定半成品目录核实最终 INDEX 缺失；CL807 的真实回执状态以补充 05 的供件说明为准，本次未另行搜索。[C01][C03][C11][C12][C30] |

```claims
C01 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/SUPPLEMENT_06_CL812_RESUME_AND_STANDING_ENGINEERING_CLASSES.md | 9b7abe5ef158e7d5ebee934ff6389af5367e9c409d4d0393cacdc479fb16d50b
C02 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/records/S06_STEP0.txt | d7c6dbb8fdfbc80f3ee69dd9cb628ad8840641834a83b650fadb5d712421507b
C03 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/STOP_CL812_S05_AFTER_PAIRED_REHEARSAL.md | 562007de45f966b6942724c57299bfa30fc9b045f331d8ec34d76587def735c2
C04 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/records/PAIR_ACCEPTANCE_241.json | aad6c23bb141926a005f6166a82a698d9fecb822a816ded679b87b749d97b37c
C05 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/ACCEPTANCE_PLAN_CL812_S04_S05_CANDIDATE_01.md | d4a016e7eedc8ff2697dfe9eb60a2de1e381aaae6a48e5418a387fad567703cb
C06 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/exec/scoring_entries.py | 595839d1b46373b0f402af439befdbb0f1d8bb227ab4276b57304784fd8fbe5d
C07 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/records/candidate_01_manifest.json | 44acb60655cc104ffe73fc8712ea430c506b0a808099cf93a0d22ce67a59920c
C08 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/records/S06_CLOSEOUT_RAW.txt | 5853af505f411b3ed2f0c91c4a838251ab67d2fa3b1774b28351080b0a53fe40
C09 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/records/S06_full_run_01_F3.primary_F3.json | ae8820c4095ff07c28209f99d08e946444fa641c390755dbadc309c622230193
C10 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/records/S06_full_run_01_PROPERTY_9B.json | eaddbc20e31187819adae7b4b6218ea249836b4cb586097316e404174c7d1bb9
C11 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/records/S06_paired_run_01_PARTIAL_TRANSFER_ACCEPTANCE.json | 4e02f91f589a5f1d4dadd7661f08dcbd972cb16498246d5081e0ecd0897d1bce
C12 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/records/S06_paired_run_01_actual_partial_818.launch.json | eb4d911a7281ed6a23331000dc5709cf324347e9df5d9ce7807377b08ff1d4fb
C13 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/records/S06_GUARD_CHECK.txt | 3a00ea5d5c832a1f0651110675f84c518c5888390e7d452eca969e08ad67c887
C14 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/records/S06_TRANSFER_03/source_sha256.json | 6a3eb32b8909eb05e30761bca2108741e6aeead42055dc9ac8841f85ac2e623b
C15 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/records/S06_BOUNDARY_RAW.txt | da726190a885ea5524605917ab097b21a16ab4b52c850873e8d650a8121a1d39
C16 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/records/S06_TRANSFER_02/21002_241.json | 0cd836212827383f9fe11067173c10e4eee3a4e431ddf52daa14077e8af14be1
C17 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/records/S06_RECOVERY_RAW.txt | 30ebd76be7d6581a0ca237c4a14b655c474dfec68ee7cb187b2b8a651314aae4
C18 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/records/S02_READBACK.txt | b9a6410a3fa9f502317538104c84b6b5711ca628103fe5218c67502c2c0dc94f
C19 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/drafts/minimum_usability_gate.unlock.DRAFT.json | 057fa9f0d36409efed116c6f5e2d96e58a75eee8a3984105c0a4d9356168b8d9
C20 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/drafts/scoring.unlock.DRAFT.json | ec711fd5da869831cb9db8e20b68c1943f8b3a5bd52f381d6935b87c50ef4f49
C21 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/drafts/ACCESS_LOG_ENTRY_DRAFT_CL812.md | 39fc969303799aec1e50ab72f1c991f7dea14bf2afee5cd0ecc3a8e8b951169e
C22 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/records/S06_RESUME_RAW.txt | 6110b47aacac1ffd62da3601f258865cf1dbff5d50d53a7e3eaa2dea08839eee
C23 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/records/S05_HASH_TOOL_FIRST_RESPONSE.txt | 0ad0207c2a00a67a89b916facaa1c77fb45581d5fe0be77022f72dbd67c62b55
C24 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/records/S06_full_run_01_F3.primary_ACCESS.json | af52fe9e01a4bbfa745429d0a61c7f1e9669c65bfe7f3c2d05526871383bcb28
C25 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/records/S06_TRANSFER_03/end.json | c82247a182330ca99b159878e41b2867237bdabd9428aa93b7aec373b22e0110
C26 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/records/S06_TRANSFER_02/local_prefix.json | 26d0ee3f080c2a925962a5a0570392db1be3f923c4eb5510fd41befa9a3e1e91
C27 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/records/S05_COLLECT_RAW.txt | 2f0b77522f87df1ccca8f0894b27908267d8ebae7fe2ee8dc31ae556d7ae9a98
C28 | output | cl131_post_seed2_tools/phase_b/ssh_log/4722_10.4.42.241/stdout.txt | regex P2 P9b full matched PASS | exactly 1
C29 | output | cl131_post_seed2_tools/phase_b/ssh_log/4352_10.4.42.241/stdout.txt | regex /ledgers/formal files 3910 bytes | exactly 1
C30 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/SUPPLEMENT_05_CL812_RANK_AND_B10_RECEIPTS.md | 5a8fba5370be67fb73a1c861466d63c5f8f240bac394ce19a33398e62e454bf2
C31 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/SUPPLEMENT_07_CL812_CITING_FILES_WITH_PROTECTED_NAMES.md | 9ae71854ce488206c4446d554681cc162c7b42ed6e12051881d62b29a190c242
C32 | output | cl812_wayformer_s06_dev_scoring_prelaunch/records/S06_DELIVERY_GATE.txt | regex C21 REFUSED protected-looking path refused before reading | exactly 1
C33 | output | cl812_wayformer_s06_dev_scoring_prelaunch/records/S06_STOP_GATE.txt | regex line 3: expectation without claim tag | exactly 1
```
