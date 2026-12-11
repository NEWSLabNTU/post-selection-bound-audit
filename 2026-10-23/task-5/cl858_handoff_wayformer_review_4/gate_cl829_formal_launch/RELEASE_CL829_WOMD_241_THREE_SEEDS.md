# CL829 WOMD：241 单张5090三颗正式训练放行

Tier 2 - 若错误会损失训练时间或不可重建的检查点；依据指定运行身份、两机原件与既有故障恢复条款处置。
Action: launch T5\cl829_mtr_formal_training_entry\exec\entry_womd_241_archive_r2\entry_launcher.py

收件：CL829执行方。接受本次现场准备交付，完成最终启动审查。收到本文件及相邻PASS回执后，按下列安排启动WOMD正式训练，不再交“准备完成待放行”。不增加测试、科学判据或运行时代码。[C01][C02][C03][N01]

## 决定

批准三颗最终配置在241同一张RTX5090上按20261006、20261007、20261008串行运行，每颗40轮。启动前登记的身份就是后续指定被评分的运行，不按训练曲线换运行。本文件授权训练与既有检查点归档，不授权评估标签访问。[C04][C05][C06][C07][C08][N01]

科研用途仍是固定31个周围对象预算下MTR的三次独立训练，之后按登记逐项报告。S1已足以支持验收工具，不再追求更强保证。原核、严格模式、FP32/medium、微批64、累积4、优化器与调度、冻结成员/次序/意图点均沿用最终配置。[C04][C05][C06][C07][C09][N01]

21项交付摘要、11份现场返回文件及三颗入口绑定已核对相符。WALK和EVIDENCE已通过提交检查。Claude跨家族审查未提出已证实的启动阻碍；我独立处理了其意见，有价值的内容落实为接收安排和正确终态读法，不增加测试矩阵。[C01][C02][C03][C10][C11][N01]

## 精确配置与资源

| 种子 | 241最终配置路径 | SHA-256 |
|---|---|---|
| 20261006 | /home/thsxw/mtr_formal_241/formal_preparation_20261202/final/MTR_WOMD_S20261006_FINAL.json | b45939c5ea7d4fa35451febc0efd11b9506172f48b6f43faf201c50ff8e0c34f [C04] |
| 20261007 | /home/thsxw/mtr_formal_241/formal_preparation_20261202/final/MTR_WOMD_S20261007_FINAL.json | 5ae8ea7106c6ef528a198e4add9d85516ceb2cce8d07e45cdd2d593a61bcd470 [C05] |
| 20261008 | /home/thsxw/mtr_formal_241/formal_preparation_20261202/final/MTR_WOMD_S20261008_FINAL.json | 7d0f0fd85e353e58e6647802b69f4f62c00f863a4597042b8a16267c8b77230b [C06] |

GPU为 GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f，PCI 00000000:02:00.0。按实时剩余显存与实际需求判断，有计算进程本身不阻止开跑；记录同期负载，不占另一张卡，不操作他人进程。[C01][C12][N01]

解释器为 /home/thsxw/cl870_mtr_5090_short/venv/bin/python；启动器为 /home/thsxw/mtr_formal_241/womd_accept_20261202_01/archive_entry_r2/entry_launcher.py。登记身份 cl829-mtr-womd-s<seed>，首个attempt为 cl829-mtr-womd-s<seed>-a0001，输出根为 /home/thsxw/mtr_formal_241/runs/cl829-mtr-womd-s<seed>-a0001。[C04][C05][C06][C13][C14]

最终配置遗留的草稿/未放行说明由本文件的授权取代，不为修改说明再改配置摘要。申请标签wayformer_training是兼容继承入口所需；配置仍标mtr_training，实际采用本地预算，不调用Wayformer账本。[C02][C11][C15][N01]

## 直接执行

1. Step 0核本文件、相邻PASS回执和最终配置。若已有原始证据与决定冲突，指出具体证据；不把旧草稿说明或外部建议当作新阻碍。后两颗静态准备已纳入本次交付，正常串行接续不另等批准。[C01][C02][N01]
2. 启动前读取指定卡实时显存、卡身份和本任务进程状态，确认串行；检查现有预算所需空间，PC执行会话准备逐轮接收。复用已经通过的科学验收，不重跑短测或网络基准。[C12][C16][N01]
3. 每颗用新的进程环境，经绑定启动器以 --mode train、--config、--config-sha256 启动。不带短段选项，不沿用1200秒短段总超时。沿用241已实测的任务内HOME、TMPDIR、XDG、CUDA缓存及所需环境；完整100根摘要读取由现有正式入口执行，不另加预验收。[C13][C14][C17][N01]
4. 使用已有会话保持/后台启动方式持续运行，保存实际命令、PID、启动记录与stdout/stderr，写在任务根内。执行方继续负责逐轮PC接收；不要新写守护进程或监视框架，也不要将就绪文件等同于正在服务的接收进程。[C01][C10][N01]
5. 请求在 /home/thsxw/mtr_formal_241/control/cl829-mtr-womd-s<seed>/requests；用该轮实际请求原字节摘要调用现有PC接收器，副本落到对应种子目录，回执进入同控制目录的acks。241从请求产生起等12600秒，包含发现请求、传输、读回与ack时间，接收要及时。[C01][C18][C19][N01]
6. 每颗正常完成40轮、逐轮发布及第二机回执齐全，且训练进程退出后，再启动下一颗。终态核 run_end_record.json 的 finished、target_epochs=40、completed_epochs=40，结合本运行1..40发布链及副本。使用现有运行中链检查配合40轮终态，不调用遗留150轮的final/freeze路径，不修改已绑定训练模块。[C10][C11][C14][C20][N01]
7. 普通命令、连接、传输及报告工程问题在既有范围内自行闭环，保留首败与差异后继续，不逐项申请。原接收器不能对同一请求直接重入；传输中断沿用已有原件/断点/回执处置，不能反复调用同一命令冒充恢复。若训练已退出或发布未完成，保留登记身份与原件，按既有故障恢复条款处置；不将未发布文件算完成轮，不依据曲线重训或替换被评分运行。[C09][C10][C18][N01]

PC接收命令，请求路径和摘要取自当轮原件。[C18][N01]

```text
C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe -B D:\Codex\2026-10-23\task-5\cl829_mtr_formal_training_entry\exec\pc_archive_one_241_formal.py <absolute_request_path> <request_sha256> --free-floor-bytes 21474836480
```

第二机为LAPTOP-70AEVA30，目录为 D:\Codex\2026-10-23\task-5\cl829_mtr_formal_training_entry\exec\checkpoint_archive\womd_241\formal_s<seed>。PC摘要模块已与241端逐字节核对相同，就绪回执记录了该摘要；不再新增副本演练。[C01][C21][C22][N01]

## 交付与后续

首颗进入实际训练后交简短启动读回：配置摘要、登记身份、实际卡、PID/记录位置和首个训练步；继续运行，不为写报告停训。每颗收尾交40轮终态、完整链、最终检查点与两机逐张量回执、恢复记录和尾组实际处理；第三颗后合并交付。无需逐轮另写审查报告。[C07][C10][C14][N01]

后续S4、最低可用性门、评估装批和标签访问按各自登记推进。设计第8.6节另签事项在第一个MTR评估标签前处理，不倒挂为训练前提。本次放行不改变这条边界。[C07][C08][N01]

## 访问范围

继承已接受的241环境与正常运行时资源范围，展开本次训练路径，不恢复118 WOMD任务。任务自有IPC、线程与指定卡驱动I/O沿用已有授权；不新增隔离器或审计器。[C17][N01]

```access
READ | pc | T5\cl858_handoff_wayformer_review_4
READ | pc | T5\cl829_mtr_formal_training_entry
READ | pc | T5\cl783_mtr_design_r10
READ | pc | T5\cl635_skills_release_active
READ | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE | pc | T5\cl829_mtr_formal_training_entry\exec
WRITE | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log
RUN | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
RUN | pc | T5\cl829_mtr_formal_training_entry\exec\pc_archive_one_241_formal.py
READ | pc | /home/thsxw/mtr_formal_241
NOWRITE | pc | /home/thsxw/mtr_formal_241
READ | pc | /home/thsxw/cl131/
NOWRITE | pc | /home/thsxw/cl131/
READ | pc | /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL131_probe/
NOWRITE | pc | /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL131_probe/
READ | 241 | /home/thsxw/cl870_mtr_5090_short
READ | 241 | /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128
READ | 241 | /mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive
READ | 241 | /mnt/evo/thsxw/unitraj_av2_v1/repos/ScenarioNet
READ | 241 | /usr/local/cuda-12.8
READ | 241 | /home/thsxw/cl722_supp06_20261129/products
READ | 241 | /home/thsxw/mtr_formal_241
WRITE | 241 | /home/thsxw/mtr_formal_241
FORBID | 241 | /home/thsxw/.nv
FORBID | 241 | /home/thsxw/womd_training
```

表中cl131两组旧远端样式字符串来自本机包装器历史白名单，不是本次新增远端目标。PC条目中的Linux任务根是接收器RPC目标字符串，本机不在该路径写文件；实际回执写入由241的WRITE条目授权。训练入口在241执行，绑定下列本机同字节副本；系统库与驱动只读继承既有环境范围。[C17][C18][C23][N01]

阅读闭合及未读边界见EVIDENCE：派生入口、生产/消费及启动归档依赖已核；上游包沿用已有实测和身份绑定，不宣称重审整个Torch/CUDA实现。当前资源由执行时核实。采用research-core、CL635 v4与提交检查v5；问询意见独立判断，不自动成为执行要求。[C03][C12][C16][N01]

SUPERSEDED-OK ssh_log.py 沿用本线241包装器；cl447_s15派生件属于其他任务。

```claims
C01 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_preparation_241_20261202\DELIVERY_CL829_FORMAL_TARGET_PREPARATION.md | daa0efcdb03108ed2c5ea6bc076ec4224e4c46cb0270f608f4a3a2341d47fc5d
C02 | sha | T5\cl858_handoff_wayformer_review_4\gate_cl829_formal_launch\DELIVERY_READBACK.json | 9636646fb7252b061ffd2128986ae97a2b186ca3b61669d8c8b031c6ba0bc1f6
C03 | sha | T5\cl858_handoff_wayformer_review_4\gate_cl829_formal_launch\EVIDENCE_CL829_WOMD_241_20261202.md | c83dc445bc35dde075cf45cf9d7fd674c2c637c87d99a08b4093134da9834340
C04 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_preparation_241_20261202\observed\final\MTR_WOMD_S20261006_FINAL.json | b45939c5ea7d4fa35451febc0efd11b9506172f48b6f43faf201c50ff8e0c34f
C05 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_preparation_241_20261202\observed\final\MTR_WOMD_S20261007_FINAL.json | 5ae8ea7106c6ef528a198e4add9d85516ceb2cce8d07e45cdd2d593a61bcd470
C06 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_preparation_241_20261202\observed\final\MTR_WOMD_S20261008_FINAL.json | 7d0f0fd85e353e58e6647802b69f4f62c00f863a4597042b8a16267c8b77230b
C07 | sha | T5\cl783_mtr_design_r10\DESIGN_MTR_THIRD_MODEL_20261130_r10_r7.md | e14decb1144a8547196afdfe2f729b92a7e9120b3f6436adfd2a820e1c2de24a
C08 | sha | T5\cl783_mtr_design_r10\SIGNATURE_2026-11-30_0228_MTR_DESIGN_R10_r7.md | 8846944c4459a832d5f825225d82b2e6d8ffa95006074f9d93e11da92492b8b5
C09 | sha | T5\cl858_handoff_wayformer_review_4\gate_cl829_womd_short\REVIEW_CL829_S1_AND_FORMAL_PREPARATION.md | 4090c1b8615f0d429a8f6ed19259e55f64b74975f3d1525e4e6e703d11f39e03
C10 | sha | T5\cl858_handoff_wayformer_review_4\gate_cl829_formal_launch\WALK_CL829_WOMD_241_20261202.md | 97cb3ba083eca856d881af016d6ee0b9647eec422e948f79c559c47cd97ec5e1
C11 | sha | T5\cl858_handoff_wayformer_review_4\gate_cl829_formal_launch\CROSS_FAMILY_RESPONSE_FINAL.md | 0b53e0725ce66509164e6b428fcf5b8b42604091775af6dfa2e6aae9fab1e543
C12 | server | 指定241卡的实时剩余显存和本任务进程状态 | executor verifies in step 1
C13 | exec | T5\cl829_mtr_formal_training_entry\exec\entry_womd_241_archive_r2\entry_launcher.py | f397678f654e4e553a3c2ada444dc054820b6b7fc4d28078b3c45e51fb57f746
C14 | exec | T5\cl829_mtr_formal_training_entry\exec\entry_womd_241_archive_r2\train_entry.py | 2330bcf6591eff78f3ec946e66f831439a63be10ea90da54f70f8850fddb86af
C15 | sha | T5\cl829_mtr_formal_training_entry\exec\entry_womd_241_archive_r2\entry_ledger.py | 829c778746aaa1b54842d6d4d29cb3165316c2b8a4ba81778ccd553c57c52988
C16 | server | 启动时PC与241空间和PC执行会话接收安排 | executor verifies in step 1
C17 | sha | T5\cl858_handoff_wayformer_review_4\gate_cl829_config\SUPPLEMENT_CL829_241_ENV_ACCEPT_CONTINUE.md | 6afd78bd2475431746f5d29179100108e878530959b79712874ee81001eba9cc
C18 | exec | T5\cl829_mtr_formal_training_entry\exec\pc_archive_one_241_formal.py | 49ec0863ca23cf3382cf4f6dc8b9f7b5cad61a60c07eada5c86c34c523d2904c
C19 | line | T5\cl829_mtr_formal_training_entry\exec\entry_womd_241_archive_r2\replica_protocol.py | 86 | contains "deadline = time.monotonic()"
C20 | line | T5\cl829_mtr_formal_training_entry\exec\entry_womd_241_archive_r2\train_entry.py | 768 | contains "def terminal_state"
C21 | sha | T5\cl829_mtr_formal_training_entry\exec\entry_womd_241_archive\mtr_runtime.py | 30db530fbed457bad02b46ba4bc6a749f378eb643b6af15baefb9bf9f3308e3b
C22 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_preparation_241_20261202\observed\control\s20261006\receiver_ready.json | adb66f960754e1ea656658268389682bbb6450fc8e41a491f757897be0d83e35
C23 | exec | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
N01 | nocode | 本次正式放行的授权范围、操作安排及科研用途判断，不声明正式训练已经启动或通过。
```
