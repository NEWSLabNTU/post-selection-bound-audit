# CL1025 第 4 节：Wayformer nuPlan 盲终拟合替身

Tier 1
Action: read-only

## 241 实测

只在 241 CPU 上用真实无标签开发输入 + 内存生成的 A 家族替身标签。nice 19，最多四线程，06→07→08 串行，不占卡。GNU time 包住监督器及其回收的 worker，墙钟包括读取和封存，不包括上传；RSS 是最大单进程峰值，不是同一时刻全进程相加。[C01][C02][C03]

| 种子 | 墙钟（秒） | 峰值 RSS（KiB） | 结果 |
|---|---:|---:|---|
| 20261006 | 241.42 | 3,313,700 | SUCCESS，退出 0 |
| 20261007 | 248.19 | 3,312,320 | SUCCESS，退出 0 |
| 20261008 | 252.90 | 3,312,068 | SUCCESS，退出 0 |

三颗均核到 2,915 个开发窗，真实标签摘要均为空。三次墙钟相加为 742.51 秒（12 分 22.51 秒），不是含启动间隙的总墙钟；最大峰值约 3.16 GiB。241 的串行 CPU 替身已证可跑，不把替身的时间和内存当作正式拟合承诺。[C13]

预检 #7355：可用内存 97,882,932 kB，/home 可用 1,860,263,206,912 B。正式规模替身的开跑时刻与条件另见 #7357，实测依赖当时 241 负载、缓存和 CPU，不把替身时间视作真值读取工序的承诺。[C03][C04]

## B-1 至 B-5

- **B-1**：27 个运行时文件与部署底本逐字节相同；另列 11 个相对 CL449 的差异（31 槽移植、Wayformer 读入/F0 和字段绑定、未填正式身份、计时包装），加原 Stage A 的 5 个读取模块和合成 fixture。底本摘要单点修改被拒。数值改动只涉及既定 14→31 的维度和 Wayformer F0 摘要定义；fitcore、P_diff 及 seal 不改。[C05][C06][C07]
- **B-2**：读取时先核绑定的账本及缓存索引、逐窗账本分片、特征与折表摘要，逐窗核窗口、槽位、候选、动作次序；合成换一个候选、MTR schema 各拒。正式规模只用原冻结开发输入，不使用现有正式打分表。[C01][C02][C03][C04]
- **B-3**：Wayformer 冻结计划第 308–309 行：原序六概率；六者最大减次大；第一个最大概率的 9/19/29 帧 XY；第 29 帧六终点 XY 总体标准差；前 20 列供 P_diff。合成有并列和未排序概率，15 项匹配预期，64 查询格式拒绝。[C02][C04][C08]
- **B-4**：同绑定、不同输出根的 77 窗合成演练两次 SUCCESS，墙钟 7.42、7.40 秒；封存 SHA-256 两次均为 aeff9305df26c800fa422a67c710186ba108c8e911d0313b3e666665ff27c93d。只改期望折表摘要则 REFUSED。[C02][C04]
- **B-5**：假放行件不存在时拒绝，正式身份没填全时全入口 REFUSED，成功替身回执的 h5_sha256 为 null。没有创建正式放行件，也没有访问留出、确认、真实标签、正式分数或先前封存产物。[C01][C02][C04]

## 两段各自的无标签输入及 241 落点

### 盲终拟合：开发输入已经在 241

| 输入 | 241 路径 | 字节 |
|---|---|---:|
| Seed 20261006 全窗开发预测账本 | /home/thsxw/cl812_s06_rehearsal_01/ledgers/formal | 19,400,218,208 |
| Seed 20261007 全窗开发预测账本 | /home/thsxw/cl812_s07_rehearsal_01/ledgers/formal | 19,400,218,212 |
| Seed 20261008 全窗开发预测账本 | /home/thsxw/cl812_s08_rehearsal_01/ledgers/formal | 19,400,218,215 |
| 共享历史索引 | /home/thsxw/cl788/full01_20261130_s05/full/cache/INDEX.json | 4,312,263 |
| 共享 31 槽特征 | /home/thsxw/cl788/wayformer_nuplan_policy31_bind_20261211/features | 全目录 2,268,609,807；本入口打开的八个文件合计 62,013,729 |
| 折表 | /home/thsxw/cl788/wayformer_nuplan_policy31_bind_20261211/folds.csv | 3,937 |

账本目录体积取 #6780 的 apparent bytes，其索引每份 437,887,318 B；#7355 的三个头和索引 SHA 与冻结交接值相符。只读历史缓存索引，不读 4,559,820,766 B 的历史缓存全目录；不打开 x_oi.npy。窗口清单是绑定特征里的 eval_windows.csv，已经计入上述八个文件。入口用账本已存预测，不需在 241 重装三颗 checkpoint。共享件不重复拷贝。[C03][C09]

### 留出前向：无标签不等于现在可访问

需要三颗各自登记的第 150 轮 checkpoint 和绑定配置、源、执行环境、原装批规则，以及 7b 后在批准服务器生成的本线留出窗口清单、逐窗键/槽位/候选/动作次序、历史自车和对象张量/历史有效掩码、地图及其掩码和逐窗分片校验。全 30 帧掩码核验以受保护构建和签批绑定为准，不让未来轨迹值进入前向。[C08][C10]

| 输入 | 已知大小与 241 落点 |
|---|---|
| 权重 | 07、08 的 142 原件各 182,659,484 B；06 有末轮权重摘要，但原件字节数未核。没有三颗权重已落 241 的可核回执；不能将开发账本的模型摘要当权重副本。 |
| 受保护的留出键清单、历史缓存索引／分片、独立键与掩码证明 | 7b 后单机重建，241 路径和实际大小未绑定。登记中的 243 是录制段数，不是服务器编号，也不能据此代算窗数、动作数或字节数。 |
| 配置、源、推理入口、环境 | 生产头绑有配置、源及代码摘要；本次查的是 241 CPU 拟合环境和账本元数据，不是留出前向发布包的落点或安装大小。正式留出绑定后核定。 |

不以开发缓存替代留出、不复制真值；到正式放行前只核已允许的输入和估算，未准的留出路径不尝试。[C03][C08][C10][C11]

## 前提与操作范围

派发 [C01] 确定本次范围；验收计划 [C02] 固定在运行前；[C03][C04][C09] 是 241 无标签尺寸、输入绑定及运行体征；[C05][C06][C07] 是改动范围和底本反例；[C08][C10][C11] 是冻结科学定义、留出顺序及已知原件信息。只读上述绑定材料和替身回执。写入只在第 4 节指定本地/241 根，没有外部进程信号，没有覆盖既有正式产物。监督器内已有的同一替身目录恢复逻辑未改，不对真实或封存目录动手。未进行失败自动重试。[C01][C02][C12]

```claims
C01 | sha | T5\cl1025_wf_nuplan_postfit_three_segments\DISPATCH_CL1025_WF_NUPLAN_POSTFIT_THREE_SEGMENTS_r3.md | 577b4dafa1c35afbce2eb15d574a911110282874213884499750a79d3dfc90f8
C02 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\ACCEPTANCE_CL1025_B_BLINDFIT_A01.md | 035d96adcec793c7762c638073972c90737f7a96df43dc1b826a6e14285ab97a
C03 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\7355_10.4.42.241\stdout.txt | 301a9836acffc74ab21ecc072919ddc4b2849e865f9d247e91ead34846f7a7ad
C04 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\7357_10.4.42.241\stdout.txt | c127e02da8ac5657d0be9bfa7e47e6af7c243a4492da11fd4073d6bf10a92b02
C05 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\records\CL1025_B_BUILD_A01.txt | fe7da508eb23e7fcf206ed4260857ddcdd36190434c2aa208c5031906d2b20c2
C06 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\prepare_cl1025_blindfit.py | 61c5055b2f7f0ac742189c15bbf386e3946f87bd85166a94945c2f66533b6601
C07 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\records\CL1025_B1_NEGATIVE_A01.txt | 83db22bd21acea87004663c9bf2ea1f5fd2827fc6fbf34f9aa656914bd368d6e
C08 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 309 | contains "P_diff 只取前 20"
C09 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\6780_10.4.42.241\stdout.txt | a8c071be081ac4a590c0457fdcfcf135a7413f97b9ee3d21dfc67bb5e01dde48
C10 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 331 | contains "在一机重建同一 243 段"
C11 | sha | T5\cl788_wayformer_ledger_stage_b\records\INVENTORY_S07_S08_20261205_01_RAW.txt | c3616a36d47f44b12078965fc8aaa3ceb5d1c948e6c6b729e00dbfbb0b4d1e4f
C12 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\7356_10.4.42.241\stdout.txt | 58a6b0b20c7cb3d880bb2019bef4f1f9cf3dd7a3a93a6decef065228829efb56
C13 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\7360_10.4.42.241\stdout.txt | cf0634c411f36e577176d6f3e30570591e3c0a9f9d7a36a0b5107e070bd69423
```
