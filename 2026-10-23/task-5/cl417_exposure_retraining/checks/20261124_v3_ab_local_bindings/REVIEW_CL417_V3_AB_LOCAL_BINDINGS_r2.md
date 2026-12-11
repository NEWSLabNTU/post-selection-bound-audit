# CL417 M_X v3 A/B 本地复审包
Tier 1 - 影子绑定错误会减弱演练证明力。按候选摘要和实际运行回执复核。
Action: none

**本地复审包已就绪，现场 A1–A4、B1–B3 均待验收，生产维持 HOLD。** 离线检查核对了 24 项绑定，其中 19 份点名原件、候选 M_X start 的 4 个部署摘要和其在摘要表中的 1 个条目均一致。一个正例及九个反例的判定与冻结预期相符。已有错卡拒绝与 CPU 排演按原方案保留。[C01][C02][C03][C05][C12][C23]

## 第 0 步及输入身份

裁定 SHA 与委派值及回执相同，回执末行 `RESULT: PASS`。方案 r2 与原输入清单复核一致，本轮未发现与裁定相矛盾的本地证据。候选 v5r3 的安装器、watcher、摘要表和 M_X start 仍是对照原件。按该 start 的部署摘要，`job_formal_local.py`、`entry_launcher.py`、`train_entry.py`、`entry_stop.py` 四份原件保持原字节。其余现场部署回执和运行时字节仍待核。[C01][C02][C03][C04][C12][C23]

## 配置、生成和候选差异

- `shadow_config.json` 是供复审的配置，标记 `executable=false`。离线身份 `cl417-ab-rehearsal-offline-fixture` 仅用于表示测试记录，未来实验室须绑定新影子运行身份。候选硬编码的账户和目录由影子账户和隔离根逐字段替换，候选的卡门、部署自检、分离 job、配置摘要、训练入口及停止条件以原件为对照。训练入口仍为 fresh train，无 resume 和初始 checkpoint。两项 CPU 覆盖变量的清理和解释器标志沿用候选。[C02][C10][C11][C12]
- 本轮生成入口为 `rehearsal/generate_fixtures.py`。它从影子配置和点名摘要读取，生成两份固定路径的 JSON。输入是四条确定性合成轨迹和一份合成前序终态。观察封套模拟卡门、分离作业身份和初态文件字节，并在语义负例中联动重算外层记录摘要以保持传输完整。模拟状态字节用于文件大小和 SHA 验证，真实 torch 序列化、原生 H5、模型 loader 和签名约束的兼容性仍待绑定。[C16][C19][C20][C22]
- 后续生成顺序为先绑定实验室、受审的新影子身份及真实 loader 输入规格，再按签名/manifest 约束创建只读合成 H5 与输入索引。以影子路径及这套数据重算冻结清单、应用、job、payload 和配置摘要，审阅所有字段差异。之后才可生成单独的影子 watcher/start 并重算影子摘要表。候选的文件与阈值不得原地改写，无法保持语义时保留待证。动态的实际生成器、H5 转接、四份程序落盘回执及影子门闩留给后续裁定。本包只有静态配置、数据生成和离线检查入口。[C01][C02][C03][C10][C11]
- 离线复查入口为 `rehearsal/run_offline_checks.py`，通过 `preflight_ab.py` 核点名原件和记录中的隔离，通过 `observe_ab.py` 解码封套，通过 `judge_ab.py` 形成逐项判定。首次生成前锁定配置、差异、检查器和 `cases_ab.json`，离线判定前后摘要一致。完整判定保存于 `records/offline_checks.jsonl`。[C13][C14][C15][C17][C18][C21][C23]

## 验收对照与启动前证据

各行正例共用 `positive` 记录。脚本、夹具和预期路径及摘要见文件清单。现场观察器须提供真实原始证据和归并规则，再由统筹决定是否接受与这里相同的判据。封套中的首次前向 PID、run dir 和采集无扰动结论为模拟归并字段，现场须用原生文件、事件、采集进程身份和退出记录建立关联。[C02][C03][C17][C14][C23]

| 性质及离线检查器 | 正例与单项负例 | 待绑定的现场证据 |
|---|---|---|
| A1 · preflight [C13] | 影子身份、源码及配置绑定通过。把一条夹具链接改到影子根外，A1 拒绝。 | 从外部观察器读取挂载表和 FD、命名空间/cgroup、用户、设备可见范围及独立输入 SHA。 |
| A2 · judge [C15] | 三层记录显示正确卡、足够显存及原顺序。分别让 watcher 或 job 的可用显存少 1 MiB，A2 拒绝。 | 原始真实 `nvidia-smi`、UUID、索引/BDF、MPS 和 PID 属主对应。保存 watcher、start、job 三层顺序及 launcher 证据。 |
| A3 · judge [C15] | 启动 PID、start ticks、UID/PGID/SID、配置和 120 秒后同一作业匹配。仅改回执 start ticks，A3 拒绝。 | 从原生 stdout、job.pid、job 自报和独立 `/proc` 采样归并。超时或先退出即保留 A3 待证。 |
| A4 · judge [C15] | 宿主及 VM 账一致，一次尝试、零重发。移除交付回执，A4 为 UNKNOWN。 | 冻结宿主独立回执位置与丢失处置。现场仅在另行批准时，以独占建立 `attempt_started.json` 为消费点，保留启动前后持久记录，无确证时停止推进。[C01][C02] |
| B1 · judge [C15] | CPU build→CUDA→同一实例的 epoch 1/batch 0/step 0。单改策略对象标记，B1 拒绝。 | 真实 Lightning 策略、设备搬运与同一入口身份。 |
| B2 · judge [C15] | 保存预算顺序、原始文件 SHA、条目聚合、五项 RNG、三点 allocator 一致。单增 after_copy，B2 拒绝。 | 原生状态文件和预算、记录事件，真实 CUDA 采样。 |
| B3 · judge [C15] | 首次前向事件早于首个步记录。分别改 step 或跨点 RNG 标记，B3 拒绝。 | 把子模块 pre-hook、原生摘要和首步关联到同一入口。另核采集内 RNG 不扰动与 I7 跨点比较。 |

## 场地、预算与待核

| 阶段 | 时间上限 | 容量与退出条件 |
|---|---|---|
| CPU 预检 | 15 分钟 | 核场地及依赖、影子挂载、合成输入和可用空间。任何动态绑定缺失时保持待核。 |
| GPU 时段 | 45 分钟单卡，含卡等待 10 分钟、start 30 分钟、watcher 复查 2 分钟、取证 1 分钟、退出 2 分钟 | GPU 卡门保留 16,384 MiB 及 MPS/进程判定。若首批与 120 秒观察窗口无法共存，保留 A3 待证。 |
| 写入和初始可用空间 | 预算时段内 | 影子作业 4 GiB、合成夹具 1 GiB、宿主回执 1 GiB，共 6 GiB。宿主回执额度内预留 256 MiB 给退出证据。候选 start 另查实际输出文件系统，可用字节扣掉 4,294,967,296 后仍不少于 150,000,000,000，等价于可用空间至少 154,294,967,296 字节。 |
| 收尾或中断 | 保留 2 分钟退出窗口 | 受控停止由影子作业在 checkpoint 发布后的 epoch 边界受理。超时、设备异常或回执丢失，由已核操作者按影子 cgroup/VM 查明并保全原状。不能确认退出即标 UNKNOWN，并提交复审。 |

这些是方案预算，现场时段、实际磁盘和退出预留尚无实测。最少需实验室给出可用时段及节点、GPU 型号/BDF/索引/UUID/容量及进程属主可见性、驱动和内核及 CUDA/Python/torch/Lightning 版本、专用账户和 PID/挂载/网络/cgroup 边界、输出文件系统 free bytes 与退出操作者。还需点名实际 loader/H5 契约、可用的无保护合成数据适配、签名约束、真实模型配置及观察器入口。设备差异使 A 无法证明时，保持 A 待证，可单独记录经批准的 B 行为。C 仍归 M_Y 节点。[C01][C02][C03][C10][C11]

## 文件清单、前提与操作范围

文件路径相对本复审包目录。以下条目的 SHA 见末尾 claims，原件白名单逐路径及 SHA 见 `source_pins.json`。第 0 步与差异的前提为裁定、原方案、输入清单及原件；验收与预算的工具和原始回执见下表。[C01][C02][C03][C12]

| 文件 | 字节 | 用途 |
|---|---:|---|
| `shadow_config.json` | 2046 | 影子配置。如设备、签名和运行绑定未知，使用 null [C10] |
| `candidate_delta.json` | 1609 | 候选到影子环境差异及状态 [C11] |
| `rehearsal/source_pins.json` | 3597 | 精确的本地原件白名单、路径和摘要 [C12] |
| `rehearsal/preflight_ab.py` | 4293 | 本地源码摘要和 A1 记录检查 [C13] |
| `rehearsal/observe_ab.py` | 1215 | 仅解析已保存的离线观察记录，严格 JSON [C14] |
| `rehearsal/judge_ab.py` | 9519 | A1–A4、B1–B3 判定 [C15] |
| `rehearsal/generate_fixtures.py` | 7411 | 仅合成小型 JSON，生成回执记录文件和 SHA [C16] |
| `rehearsal/cases_ab.json` | 1775 | 冻结的一个正例和九个单项负例 [C17] |
| `rehearsal/run_offline_checks.py` | 3007 | 运行离线判定并输出观察值、预期值和位置 [C18] |
| `fixtures/synthetic_inputs.json` | 1822 | 四条合成轨迹与合成前序终态 [C19] |
| `fixtures/observations.json` | 11873 | 模拟显卡/PID/事件/记录的原始字节封套 [C20] |
| `records/pre_run.sha256` | 819 | 运行前冻结，检查后回读一致 [C21] |
| `records/generation.txt` | 209 | 两个合成文件的生成回执 [C22] |
| `records/offline_checks.jsonl` | 162865 | 静态绑定及各案的完整离线判定回执 [C23] |

本轮 Codex 操作扫描覆盖派发核对、逐文件读取、生成、离线检查及交付冻结。写入限于新建本地复审包的本地文件。新增 SSH 请求、部署入口执行、GPU 作业、预约、尝试标志、原件修改和删除均为零。原 poll4 照既有安排独立运行。本轮完整读取裁定、核对纪律、方案与输入清单，训练源码只读与比对相关部分及逐项摘要。生产数据、未点名依赖、真实 H5/torch 内容、设备和现场运行记录未读。待核项为上表列明的尚无绑定路径和现场观察物。[C01][C02][C03][C12][C23]

```claims
C01 | sha | GATE_CL417_AB_PLAN_AND_LOCAL_BINDINGS.md | d3353ad323ad1b9426ea2d25337c26b76288d1e4af301cd4d9c4c85f6b09759d
C02 | sha | cl417_exposure_retraining/checks/20261124_v3_ab_plan/PLAN_CL417_V3_AB_REHEARSAL_r2.md | c26d53670947a67c8a7ef2fb15890e618777447a933aec21b4ec3fb0be6e1ec6
C03 | sha | cl417_exposure_retraining/checks/20261124_v3_ab_plan/INPUTS_CL417_V3_AB_REHEARSAL.md | 6a9d3468e9d6659bfdd14bcff1cad4178cb7ab37d41ba0147cc49e586b3a7b86
C04 | output | CLAIMS_GATE_CL417_AB_PLAN_AND_LOCAL_BINDINGS.txt | regex ^RESULT: PASS$ | exactly 1
C05 | output | cl417_exposure_retraining/checks/20261124_v3_ab_local_bindings/records/offline_checks.jsonl | regex ^OFFLINE_REVIEW cases=10 failed=0 static_pins=24 missing=0 live_acceptances=0$ | exactly 1
C10 | sha | cl417_exposure_retraining/checks/20261124_v3_ab_local_bindings/shadow_config.json | 2d816d6980c4a00c36a904e5b77528ee75e1c49f885ac0fdf0833bbb236a6363
C11 | sha | cl417_exposure_retraining/checks/20261124_v3_ab_local_bindings/candidate_delta.json | 1539af6eabedd335495a1bf5954f53e339ef33d536c71874eaaafd1a26ceaa47
C12 | sha | cl417_exposure_retraining/checks/20261124_v3_ab_local_bindings/rehearsal/source_pins.json | 546b26b7acec32046dd44dd3aca69642004ea85b9f3fd0f2829b8cf94d36110a
C13 | sha | cl417_exposure_retraining/checks/20261124_v3_ab_local_bindings/rehearsal/preflight_ab.py | c26547672484478dd71920aff0447f87ba16645e4ee74c5d7c4db2c91a930ff7
C14 | sha | cl417_exposure_retraining/checks/20261124_v3_ab_local_bindings/rehearsal/observe_ab.py | a5d560d1fcadd3b565de19604e2732d277df50c560ca158328c283da8565c298
C15 | sha | cl417_exposure_retraining/checks/20261124_v3_ab_local_bindings/rehearsal/judge_ab.py | c51b2ea0f184e4f5c888fcca14820fda9d82868882dc0664e271e71ce89f970c
C16 | sha | cl417_exposure_retraining/checks/20261124_v3_ab_local_bindings/rehearsal/generate_fixtures.py | 16ca93a7e22c8a04ed3e2a15d47cbdf05b3e1b95cb9b88a6b5f48506be22de35
C17 | sha | cl417_exposure_retraining/checks/20261124_v3_ab_local_bindings/rehearsal/cases_ab.json | 1d2a2f088bb98e04e8230b9454a6c136fea4026aa901d3b874117d9605bc565c
C18 | sha | cl417_exposure_retraining/checks/20261124_v3_ab_local_bindings/rehearsal/run_offline_checks.py | 02723decae3803922bf2985eeec24e4600b22194fdd1b703e60c10a6fd073807
C19 | sha | cl417_exposure_retraining/checks/20261124_v3_ab_local_bindings/fixtures/synthetic_inputs.json | 80483d88ab16b412013fdb717c08afb010103aaa8665a9cd2dce4a72d4b0ecf7
C20 | sha | cl417_exposure_retraining/checks/20261124_v3_ab_local_bindings/fixtures/observations.json | f172e55b169999b796e2b80fb3250065e8949e8a5e148d5cbeff6495fb0aad56
C21 | sha | cl417_exposure_retraining/checks/20261124_v3_ab_local_bindings/records/pre_run.sha256 | 82d31c1cf48fa8b91b64484210a94e173b6b67af4a7df02772ed90273a432df2
C22 | sha | cl417_exposure_retraining/checks/20261124_v3_ab_local_bindings/records/generation.txt | 0afe160305853d46ae781f2ff101dbdde65bcd87774598649ee82ee86e95da0e
C23 | sha | cl417_exposure_retraining/checks/20261124_v3_ab_local_bindings/records/offline_checks.jsonl | 5621389f73487332dc5b4389f792c87e703e908e162685d5d06638d4bdc4b1d6
```
