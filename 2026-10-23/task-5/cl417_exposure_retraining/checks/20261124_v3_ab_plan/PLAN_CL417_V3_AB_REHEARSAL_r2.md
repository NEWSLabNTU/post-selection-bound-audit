# CL417 M_X v3 A/B 演练准备方案
Tier 1 - 方案可修订。把替身验证误判为现场证明会消耗正式运行身份，应按证据所覆盖的路径复审。
Action: none

**生产维持 HOLD。** 本轮交付本地方案和输入清单。任何后续演练须另行批准并绑定实验室节点、影子包和检查器。C 留至 M_Y 独立节点。[C01][C02][C05][C24]

## 1. 第 0 步与可抵扣证据

裁定摘要与委派值及回执一致，回执末行为 `RESULT: PASS`。终态原件和 r2 回报与裁定相符。v2 作业成功终结且已退出。原件中 `disturbed=true`、`others_policy=continue_disclose`，`affected_epochs` 含 `1` 与 `between_or_outside_epochs`。保留原件供 v2/v3 审计，按原要求核全部 100 轮与逐步比较。现有字段不支持量化数值影响，v2 保留为无标签对照。[C01][C03][C04][C06][C07]

| 环节 | 可抵扣的证据 | 仍需取证 |
|---|---|---|
| A · 候选及卡门 | 最终 v5r3 安装器内的 watcher、摘要表与 M_X start 已绑定。最终候选四案回执覆盖合法、显存不足、无效计数和错卡。实际本机错卡返回 3 且未部署，回归 13 案覆盖替身顺序和阻塞。保留这些字节、分支和拒绝证据。[C05][C09][C10][C11][C12][C13][C14][C15] | 支持真实 `nvidia-smi` 和进程属主解析的正确卡，watcher→真实 start→分离 job→job 复核卡门→launcher 的连续正向回执。[C03][C05][C17] |
| B · 入口记录 | CL612 r2 本机排演以真实 CPU torch 和测试替身运行 r3 入口，15 案通过。抵扣同字节入口的记录格式、编写顺序、身份检查和已演练的扰动拒绝。[C19][C21][C22] | 同一影子运行上真实 Lightning、CUDA 设备搬运、GPU→CPU 记录拷贝、CUDA allocator 计数及首次训练前向顺序。[C03][C04][C05][C19] |

## 2. 影子包和隔离

- 生产基线是 v5r3 最终包中的 M_X start 与摘要表，WALK 中的 v5r2 start 仅作历史对照。M_X start 自检绑定的 `job_formal_local.py`、`entry_launcher.py`、`train_entry.py`、`entry_stop.py` 与输入清单列出的本地源码对应。影子作业沿用这四个程序的字节及其 `-B -I -S`、环境校验、配置摘要和 train 调用路径。逐项比对源文件、实际落盘文件和运行回执。[C03][C09][C11][C12][C17][C18][C19][C20][C24]
- 在独立实验室 Linux 主机或隔离 VM 中保留真实 GPU、驱动和 CUDA，使用真实 `nvidia-smi`、`/proc`、进程属主和独立会话。A 正向目标为同一 GPU1 索引与 `00000000:04:00.0`、保留原显存门槛和 MPS/进程判定，另记录实际 UUID 与容量。若实验室卡的索引、BDF、容量或进程表可见性不同，保留该差异和对 A 的限制。可用该设备采 B 的 CUDA 行为，A 的设备同位证据仍待核。[C03][C05][C09][C12][C17][C24]
- 影子身份示例为 `cl417-ab-rehearsal-<attempt>`，使用 VM 内专用账户和独立运行根。把原包的硬编码路径、运行名、清单和值绑定到独立的影子配置，逐一列明差异并重算摘要。保留候选的卡门、部署、自检及 `nohup setsid` 控制流。涉及校验、配置语义或数值环境的额外差异，暂停并交复审。保留正向结论的适用范围为等顺序的派生运行。[C01][C03][C09][C12][C17][C18][C24]
- 未来每案用独立 `ab/<attempt>/<case>/`，下设只读 `source/`、`fixtures/` 与可写 `deploy/`、`runtime/`，宿主独立保存 `records/`。使用独立 PID、挂载和网络边界，cgroup 覆盖分离作业与 worker。进程仍须能从其实际视角解析驱动返回的 PID 和属主。候选源与夹具只读挂载，验真实路径、挂载表、链接目标及 FD 可见范围；对生产路径、宿主工作区、凭据和网络采取默认不可见。子进程只接触合成 H5 与合成监督值，维持生产模型类、batch/loader 与 Lightning 策略的相关配置。倘若只能运行替身模型或绕开原校验，按对应局部证据登记，W6 现场缺口维持开放。[C01][C02][C03][C04][C12][C19][C24]
- 将合成前序终态和影子门闩纳入冻结夹具。从 `gate`、`wait_release` 到 `wait_card` 取观测，影子门闩只绑定影子 watcher 和影子摘要。生产 release 路径在隔离环境中不可见。B 从 A 正向同一 job 进入真实 launcher 和 `Trainer.fit`，保持无 resume、无初始 checkpoint。采集来自原生回执及独立观察器，避免用会影响 RNG、模型对象或 allocator 的额外采集钩子替换 r3 记录。[C01][C03][C04][C09][C17][C18][C19]

## 3. 验收计划

下表的脚本为预定名称，未生成可执行件。每行的脚本实际路径与 SHA、用例清单和观察器须在下一次复审前冻结。负例单改一项，使用夹具、回执副本或标注为负例的独立影子目录。正向 A/B 优先共用一份真实连续回执。判定器打印观察值、预期值和证据位置。[C01][C02][C24]

| 性质与检查器 | 必须通过的正例 | 单项改变的负例及判据 |
|---|---|---|
| A1 · 隔离及身份，`rehearsal/preflight_ab.py`，SHA 待绑。[C02][C11][C12][C18][C19] | 影子身份、挂载及 cgroup 与清单相符，源码、入口、配置/payload/job 摘要全部绑定。 | 将一条夹具链接解析到影子根之外。预检拒绝，零子进程。 |
| A2 · 正确卡与双层卡门，`rehearsal/judge_ab.py`，SHA 待绑。[C03][C09][C12][C17] | 真实卡的索引、BDF、UUID、可用显存、MPS 和属主满足规则。先观察 watcher 资格与 start 快照，再记录 job 对同一 UUID 的 `free_enough`、路径 A，随后才有 launcher。 | 仅将已冻结门槛用例的可用显存从 16,384 MiB 改为 16,383 MiB。watcher 保持等待。若变化发生在 watcher 与作业采样之间，job 保持等待，launcher 未出现。保留两层各自的原始查询与时序。[C03][C09][C12][C17] |
| A3 · 只分离一次且身份正确，`rehearsal/judge_ab.py`，SHA 待绑。[C03][C09][C12][C17][C18] | watcher 调用绑定 start，落盘自检在启动前。比对 stdout PID、`job.pid`、job 自报 PID、进程 start ticks、UID、PGID/SID、argv、配置摘要和 cgroup；start 退出后同一 job 仍存活，记录原 120 秒检查及 `arm_launched`。仅一棵绑定的 job/launcher 进程链。 | 回执副本单改 PID 的 start ticks，判为身份不明，不能归并或重开。120 秒前 job 已退出时单列，A 的这一项仍待证。 |
| A4 · 回执遗失或中断，`rehearsal/judge_ab.py`，SHA 待绑。[C02][C09][C12][C17] | 宿主尝试账和 VM 证据一致。用 `watch.log`、PID、进程、目录及 cgroup 读回一次实际处置。 | 移除交付回执一项，保留其余原始证据。核清真实状态前判为 UNKNOWN，保持一次尝试账、零重发。 |
| B1 · CPU 构建→真实 Lightning/CUDA→同一实例首批，`rehearsal/judge_ab.py`，SHA 待绑。[C03][C04][C18][C19][C23] | CPU build 摘要先采集，真实 trainer 策略解析及设备搬运后在 epoch 1、batch 0、global step 0 记录。对象与策略一致、training mode 为真，CUDA 张量和缓冲区归同一设备。 | 回执副本只改一项策略实例一致性标记，判失败。现有 CPU 身份负例用于校验同一路径。[C22] |
| B2 · 首批快照完整且采集无扰动，`rehearsal/judge_ab.py`，SHA 待绑。[C04][C19][C23] | before_save→有界状态文件→after_save→record/event。重算文件与条目 SHA，核单一事件及文件上限。Python、NumPy、torch、CUDA、loader 五项采集前后相等，首批三个 CUDA allocation 采样均为相等的非负整数。 | 单改 `after_copy` 为较大的计数，凭证仍齐但 I8 失败。 |
| B3 · 原生首次前向早于更新，`rehearsal/judge_ab.py`，SHA 待绑。[C04][C19][C23] | 同一 PID 和运行目录内，首批 `initial_state_recorded` 后实际首个训练子模块 pre-hook 命中于 epoch 1 / step 0，且早于首个批末步记录。前向文件、事件摘要、条目与非持久缓冲区比较均吻合，第二次 CPU 拷贝的 allocator 计数相等。分别记录入口自身的无扰动检查和 I7 的跨点 RNG 比较。 | 用记录副本单改前向 global step 为 1，拒绝作为首次前向。实际跨点 RNG 不等时保留两端摘要并报 I7 未满足；入口只记录该差异，复审判定要求该字段为真。[C19][C23] |

B 的标准适用于这次影子运行中可观察的 I1–I5、I7–I9 机制。合成模型状态与正式重建的 I6 及跨臂 X1 仍按正式证据链处理。A/B 通过后也需要统筹判定同位程度及放行前提。[C01][C03][C04][C23]

## 4. 一次尝试、停止与资源上限

1. 预检评审通过后，在宿主隔离记录目录独占新建 `attempt_started.json`。同一事务记录候选、影子包、脚本、用例摘要、设备、cgroup、时钟和操作者，落盘后才进入具有启动能力的入口。这是该尝试的消费点。若收据之后启动前中断，该标识仍保留。正向 A/B 计划只申请一次启动，负例在独立的离线用例中复核。[C01][C02][C24]
2. 确认首批证据后，只对影子身份用已评审的停止方式。原受控停止在 epoch checkpoint 发布后读取请求，因此方案以短合成 epoch 在正常边界停止为首选，检查 120 秒窗口是否能和短 epoch 共存。无足够时长则报告 A3 待证。超时、空间变小或停不下来时，由实验室操作者隔离该 cgroup 或 VM，按已核 PID 与属主处置并保存退出记录。保留中间文件。若丢失启动回执，以独立宿主账、watcher 日志、PID/start ticks、argv、cgroup 任务和隔离目录原状复核；仍不明时保留 UNKNOWN，交统筹裁定。[C02][C09][C12][C17][C20]
3. 提议预算为 60 分钟墙钟，CPU 预检 15 分钟，GPU 实验室时段至多 45 分钟、单卡。45 分钟中预留卡等待 10 分钟、原 start 最长 1800 秒、原 watcher 启动后检查 120 秒，剩余 3 分钟给首批证据回收与退出确认。首批采集可与启动观察重叠。任一阶段不足即保留待核。产物暂按影子作业 4 GiB、合成 fixture 1 GiB、宿主回执 1 GiB，上限合计 6 GiB。保持候选原卡门和原空间公式的阳性覆盖：M_X start 的实际可用空间扣 4,294,967,296 字节后仍须不少于 150,000,000,000 字节。若今后另证安装器入口，另核其双份配额加 inputs 的条件。上述演练时段和 6 GiB 是建议上限，实际 fixture 尺寸与状态保存限额待绑定复审。[C09][C10][C12][C19][C24]

## 5. 前提、待核与操作扫描

- 前提角色及逐个文件见输入清单。第 1 节依据裁定、WALK、终态和候选回执。第 2–3 节依据候选 watcher/start、job、launcher、入口、原生 evidence 和现行判定器。第 4 节的候选原上限来自 start、watcher、入口和受控停止代码；建议预算由本方案提出。历史 CPU 测试与错卡回执用于信用边界。读取范围限这些点名的本地文件及相关代码段，完整依赖链、生产数据、未来现场记录与其他用例包尚未核对。[C01][C03][C04][C12][C14][C19][C20][C22][C23][C24]
- 缺具体实验室设备及版本、隔离启动入口、影子配置/数据/依赖、检查脚本及散列、证据观察器与实测空间时，按输入清单的待核表记录，对应验收为未执行。统筹复审可依据以上条件判断场地与范围。安装器 SHA 仍为候选身份，正式放行独立处理。[C01][C05][C24]
- 操作扫描来源为本 Codex 回合，从派发核对到本方案提交。执行范围为逐文件本地读取、摘要核对、在新方案目录写入两份文档和本地 CLAIMS 回执。新增 SSH 请求、GPU 作业、生产安装、写授权、远端写入、删除及进程操作均为零。既有 poll4 独立继续，本轮未改动。[C01][C02]

```claims
C01 | sha | GATE_CL417_V2_FINISHED_AND_AB_PLAN.md | 3df8a836da710a36e90c4be75410f376b90720901073db7438d40df1d660f0e1
C02 | sha | cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C03 | sha | cl613_cl417_cl612_gate/WALK_CL417_v3_MY_20261124.md | 411471eaf101cc5f474808bb532034a4d4cb59decdddc6859fd0617c7a017ae3
C04 | sha | cl613_cl417_cl612_gate/EVIDENCE_CL417_v3_MY_20261124.md | 87be06be576d583f5cae72c79727973839b3db9ee93ec23110b51ce49a73bcbf
C05 | sha | cl613_cl417_cl612_gate/codex_repair_20261124/DELIVERY_CL417_WATCHER_v5r3.md | 22213049b0f9dfc12d9ca3b1d6ebf4b2c8512def6a84841e628bbdf63dd44d1e
C06 | sha | cl417_exposure_retraining/checks/20261124_v2_terminal_readonly/REPORT_CL417_V2_TERMINAL_READONLY_r2.md | 2bbbe3efbc93ba039d233e1f34c019efa6d1999ff9f07ab8179863bf29f13a94
C07 | sha | cl417_exposure_retraining/checks/20261124_v2_terminal_readonly/records/terminal.json | 0105fc461562d03a95837f71df551b4d76f235924e429ae989ec363c40e96ebd
C09 | sha | cl613_cl417_cl612_gate/codex_repair_20261124/watch_241_v5r3.py | 9b5b5a5a4c3751f9eefc0d03d6dfea362080398f7418a249c090bc683064c3e5
C10 | sha | cl613_cl417_cl612_gate/codex_repair_20261124/package_final/install_watch5_241.sh | e596f224be1ade04855cb0ceb91456221aec82005df652c9da57254077e80803
C11 | sha | cl613_cl417_cl612_gate/codex_repair_20261124/package_final/SCRIPT_SHA256.json | 40faf538eae0d588a9cf0d0cdb32253ee1dc2ef72258a7f566d8e801e598de3c
C12 | sha | cl613_cl417_cl612_gate/codex_repair_20261124/package_final/scripts/00000000_04_00.0/cl417-mx-s20261007-v3/start_241.sh | 06ecde0dd250890df2f48910a9ce98534f0616edb0d1236d271dbdcc4926356b
C13 | sha | cl613_cl417_cl612_gate/codex_repair_20261124/final_package.txt | f62eb2289779ac521f04008fb5c8e6f00316d67c99fca5af5124883976b65b07
C14 | sha | cl613_cl417_cl612_gate/codex_repair_20261124/card.txt | 4daf5d8e63979e17ecb98d443602a13a680d15a1d65d41c4754dd1eb7e56fca7
C15 | sha | cl613_cl417_cl612_gate/codex_repair_20261124/final_regression/verdict.txt | 5c8e2bc5611712c7cf170a617d7a8758735223aba55941608fe4f4c2794532cc
C17 | sha | cl417_exposure_retraining/launch/job_formal_local.py | a85d4d20af7cbe8af762a93c7770564a80494d8bd482c35ac987870bb3f8e533
C18 | sha | cl417_exposure_retraining/entry_rev11_cl612_r3/src/entry_launcher.py | efbefcc96cc3aa4ac6a0834f7d5eca55dd4a7da724d95f37bcd3b7636a403884
C19 | sha | cl417_exposure_retraining/entry_rev11_cl612_r3/src/train_entry.py | c67875a05117c72e4c4f9bf57bcddf7272551c1ba300ddd64da2b4037c0fcd25
C20 | sha | cl417_exposure_retraining/entry_rev11_cl612_r3/src/entry_stop.py | 6dece0b72b716d36dfab7578ee7e75ed32adfe1fff16b031f84888f02fe303c9
C21 | sha | cl417_exposure_retraining/REPORT_CL417_CL612_MEASURED_INIT_REFIT.md | 1286c40b07e7ef804e6390aa605226512eff8ffe7e19cc55cc9604c5ceee989f
C22 | sha | cl417_exposure_retraining/checks/20261123_cl612/records/revtest_02_output.txt | e12aa9297329d3ce3c5a8e566952f32d1176f24a4d1784543b307bf055cbd6cc
C23 | sha | cl417_exposure_retraining/checks/20261123_cl613/compare/judge_init_records_cl612_r3.py | 3adcb225ee8bb42edb91ed86bbd490839ba83a60bcda86d5686480625421c638
C24 | sha | cl417_exposure_retraining/checks/20261124_v3_ab_plan/INPUTS_CL417_V3_AB_REHEARSAL.md | 6a9d3468e9d6659bfdd14bcff1cad4178cb7ab37d41ba0147cc49e586b3a7b86
```
