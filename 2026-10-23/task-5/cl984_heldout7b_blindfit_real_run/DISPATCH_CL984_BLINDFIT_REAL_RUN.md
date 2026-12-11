# 派发 CL984：盲终拟合真实运行（三个系统各一次 dev 读取，冻结拟合入口 v5，241）

Tier 3 - 每个系统一次开发集读取生命期；写错的代价是白花读取或封存绑错的拟合物；恢复途径：真值阶段之前的停止记 REFUSED、不花读取；之后的停止按 11-21 00:49 裁定重启并在论文计数。
Action: truth-read
写于 2026-12-06 10:46，会话「留出线7b」。本件在负责人签署已填放行单第 2 版 [C01] 之后才发出；签署文本随本件一起转给你。收件方：交付了 `T5\cl982_heldout7b_blindfit_w2b\exec\REPORT_CL982.md` 的执行会话 [C02]。依据：设计页、WALK 与其增补、EVIDENCE [C03][C04][C05][C06]，规格 v0.2 第 5、7、9 节 [C07]，W0–W2 与 W2b 的把关 [C08][C09]。交付发给「留出线7b」。[N01]

## 0 第 0 步（任一不符即停，什么也不启动）

1. 签署：把负责人签署文本原样存为 `exec\OWNER_SIGNATURE.txt`；脚本核其中三个绑定摘要与放行单第 2 版逐字相同 [C01]。[N05]
2. 启动前提 P1：Wayformer 06 的登记打分在访问日志第 69 条记了关闭，对账后日志摘要为 8160a339… [C10][C11]。你在第一次追加之前读一次本机访问日志：摘要必须等于对账记录里的值，最后一条编号必须是 69；不等即停，报给「留出线7b」，不要追加。[N05]
3. 241 上重核：`code_v5` 的 48 项摘要与可执行清单 8bc12a07… [C12]；三份绑定文件的字节与本机留存副本相同 [C13][C14][C15]。[N05]

## 1 放行文件

签署后为三个系统各写一个放行文件，路径就是绑定里的 `labels.release_path`。五个字段由脚本生成：`schema`、`system`、`binding_sha256`（读绑定文件算）、`code_manifest_sha256`（从冻结记录第 6 行读）、`phrase`；字段名与写法照 worker 的核对 [C16]。[N05]

## 2 每个系统一轮（次序 20261006 → 20261007 → 20261008；上一个系统写完结果条才开始下一个）

1. W5：GPU 0 剩余显存（总量减整卡已用量）不少于 7,449 MiB [C17]；进程表里没有 `nvidia-cuda-mps-server`；记下同卡计算进程（进程号、用户、显存）。不满足就等，每 10 分钟重读一次，不启动。[N05]
2. 意向条：比照第 69 条的格式 [C18] 在本机访问日志末尾追加一条 `## 第 N 条（CL984 盲终拟合，scoring，系统 S）`，N 取当前最后一条编号加一，不预先占号；事件行为 `reserved_before_open`。追加前与追加后各记一次日志摘要，追加前的摘要必须等于上一次追加后记下的值，否则停（说明别的线写了日志）。只写放行单第 3 节许可的字段 [C19]。[N05]
3. 启动：`blindfit_launch.sh code_v5 绑定 规范根 启动号 系统号`，启动号用 `CL984_s<系统>_a<序号>`。之后只看公开目录里的回执是否出现，不读私有目录与封存目录的任何内容。[N05]
4. 结果条：回执出现后，在同一条下追加 `closed` 事件，写回执状态、发布槽时刻与交接物摘要；同样记追加前后的摘要。[N05]
5. 回执状态：
   - SUCCESS：进入下一个系统。若封存物留在私有区，在锁下改名、不读内容，报告写明 [C28]。[N02]
   - REFUSED：没有构造读取器，不花读取；停下报告，不自行改绑定重启（改绑定要重签）。[N02]
   - FAILED，或到 `max_runtime_s` 加一个发布周期后仍无回执：按 00:49 裁定第 2 条，同一系统用新启动号重启一次，意向条与结果条照第 2、4 步各记一次；同一系统第二次仍非 SUCCESS，停下报告 [C29]。[N02]

## 3 验收性质（写进验收计划，摘要在第一次启动前记下）

- P1 每次启动都有先于启动的意向条与随后的结果条，编号连续、不重号。应失败的情形：在日志副本上把意向条的时刻改到启动之后，核对必须报错 [N05]。[N03]
- P2 日志只追加：每次追加前的摘要等于上一次追加后的摘要。应失败的情形：在副本中间改一个字节，核对必须报错 [N05]。[N03]
- P3 放行文件五个字段与 worker 的核对一致。应失败的情形：放行文件副本的 phrase 改一个字符，用 worker 的同一判断必须拒绝 [N05]。[N03]
- P4 W5 只在剩余显存不低于门槛且无 MPS 时放行。应失败的情形：把门槛设为比当前剩余显存高 1 MiB，必须判为等待 [N05]。[N03]
- P5 只读公开回执：脚本里没有对私有目录或封存目录的读取。应失败的情形：静态扫描遇到一条对 `sealed` 路径的 `open` 必须报错 [N05]。[N03]

## 4 约束

1. dev 标签只由 worker 自己读；你不打开 H5，不读私有区与封存区内容，不读或打印 worker 的任何中间量。[N04]
2. 冻结代码、绑定、启动包装的字节不改。[N04]
3. 访问日志只追加，不改旧条、不预先占号。追加由你的脚本在本机做；脚本要能断点续跑：重启后先读日志与回执，确认最后一步做到哪，不重复追加、不重复启动。[N04]
4. 只动自己的进程；不碰别人的进程与 MPS 服务；SSH 经包装器 [C35]，只连 241，每次先执行 `nvidia-smi` 与 `free -g`。[N04]
5. 全部三个系统 SUCCESS 后停下，交付；推送由「留出线7b」另发派发。看不懂或两处原文相抵，停下问。工程问题在本节约束内自行解决，记进报告。[N04]

交付放在 `T5\cl984_heldout7b_blindfit_real_run\exec\`：签署文本存档、三份放行文件、三张回执、每次追加前后的日志摘要与编号、W5 读数、脚本与验收计划及其摘要、报告（中文，最前面写三张回执的状态、发布槽时刻与交接物摘要）。报告带声明块并过提交检查。[N01]

SUPERSEDED-OK ssh_log.py 同目录较新的 ssh_log_cl447_s15.py 是 CL447 专用的变体，不是取代关系，理由同 CL965 派发
SUPERSEDED-OK WALK_BLINDFIT_REAL_20261206.md W5 一行由增补 01 替换，两份一起绑定
SUPERSEDED-OK RELEASE_SHEET_BLINDFIT_REAL_FILLED.md 本件绑定的是它的第 2 版
```access
READ   | pc  | T5\cl984_heldout7b_blindfit_real_run\*
READ   | pc  | T5\cl972_heldout7b_blindfit_prelaunch\*
READ   | pc  | T5\cl977_heldout7b_blindfit_w0_w2\*
READ   | pc  | T5\cl982_heldout7b_blindfit_w2b\*
READ   | pc  | T5\cl979_keyan3_check_w5_threshold\*
READ   | pc  | T5\cl468_cl449_v5_freeze\GATE_CL449_V5_CODE_FREEZE.md
READ   | pc  | T5\cl449_heldout_blind_fit_entry\code\*
READ   | pc  | T5\cl439_heldout_blind_final_fit\out\SPEC_HELDOUT_BLIND_FINAL_FIT_v0_2.md
READ   | pc  | T5\cl812_wayformer_s06_dev_scoring_prelaunch\final_review_s06_20261205\records\real_score_06_01\RECONCILED.json
READ   | pc  | T5\cl812_wayformer_s06_dev_scoring_prelaunch\final_review_s06_20261205\records\real_score_06_01\log.suffix
WRITE  | pc  | T5\cl149_seed2_usability_gate\DEV_TRUTH_ACCESS_LOG.md
READ   | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
WRITE  | pc  | T5\cl984_heldout7b_blindfit_real_run\exec\*
READ   | 241 | /home/thsxw
READ   | 241 | /mnt/evo/thsxw/unitraj_av2_v1/env
WRITE  | 241 | /home/thsxw/cl131/cl449_blindfit/release
WRITE  | 241 | /home/thsxw/cl131/cl449_blindfit/real_fit
WRITE  | 241 | /home/thsxw/cl131/cl984_run
```

```claims
C01 | sha | T5\cl972_heldout7b_blindfit_prelaunch\RELEASE_SHEET_BLINDFIT_REAL_FILLED_v2.md | 79c3126e8e015312b9899d94521cf744c51cde8d3fcfd70761996cf04f2e412b
C02 | sha | T5\cl982_heldout7b_blindfit_w2b\exec\REPORT_CL982.md | a5c37080581726e43fb85b5a8121e3ee2ce8c5d32a2a5d357fdd7db033e7b4a8
C03 | sha | T5\cl972_heldout7b_blindfit_prelaunch\DESIGN_BLINDFIT_REAL_20261206.md | 0f4a1d8e535e8475cca14ef21c0940bf95a9d33c8e85c83c5e8d05705bc26ae2
C04 | sha | T5\cl972_heldout7b_blindfit_prelaunch\WALK_BLINDFIT_REAL_20261206.md | 200112f106447da9cd97dbf7010fd5d0c13fbc1ff752a3fea62bbc1eb87b31f6
C05 | sha | T5\cl972_heldout7b_blindfit_prelaunch\WALK_BLINDFIT_REAL_20261206_ADDENDUM_01_W5.md | 8a64384e666da334af25f1b6ec874fdddb39746d36881712fb5ff4ea68ac8774
C06 | sha | T5\cl972_heldout7b_blindfit_prelaunch\EVIDENCE_BLINDFIT_REAL_20261206.md | 56d9d2408c9276d1b62ef32737545316e34130d0e47d38db2f0353146c386642
C07 | sha | T5\cl439_heldout_blind_final_fit\out\SPEC_HELDOUT_BLIND_FINAL_FIT_v0_2.md | 032201e7e82d70e27cc6e5dc94ecb1335199d2fc0821520760307448984eb252
C08 | sha | T5\cl977_heldout7b_blindfit_w0_w2\GATE_CL977_DELIVERY.md | b86da7be70e11e86bee51154a6d4370b385d3520ae056e457c13a42c29c0d32a
C09 | sha | T5\cl982_heldout7b_blindfit_w2b\GATE_CL982_DELIVERY.md | c3a23d5574ad5693e1e06bfe5fa94cc3c4530dce395fa3f53bc756d81e82cfd8
C10 | output | T5\cl812_wayformer_s06_dev_scoring_prelaunch\final_review_s06_20261205\records\real_score_06_01\RECONCILED.json | regex .event.: .closed. | exactly 1
C11 | line | T5\cl812_wayformer_s06_dev_scoring_prelaunch\final_review_s06_20261205\records\real_score_06_01\RECONCILED.json | 72 | contains "8160a3394748eb3955e454d1d6f75db289c970a01025d1f148ebe0c772a64224"
C12 | line | T5\cl977_heldout7b_blindfit_w0_w2\exec\w0_w1_launch.txt | 80 | contains "P1_PASS files=48 executable_files=38"
C13 | sha | T5\cl977_heldout7b_blindfit_w0_w2\exec\cl977_s20261006.json | 531d979e3bd1db1237e79e8848a20e32d92047a7c80892a423b2a2e5f0c0cf41
C14 | sha | T5\cl977_heldout7b_blindfit_w0_w2\exec\cl977_s20261007.json | 491c64b7bec57b2ee2738d686bdc6ece71544fa0b3d58ebfc06f43b1735c1bc0
C15 | sha | T5\cl977_heldout7b_blindfit_w0_w2\exec\cl977_s20261008.json | 1dba6297a08bbdf20d8c292bb363e640a3a8b6359c2a8e8c7f01dcd960a145ca
C16 | line | T5\cl449_heldout_blind_fit_entry\code\cl449\worker.py | 197 | contains "rel.get('phrase') == 'RELEASE-CL449-BLIND-FIT:%d:%s' % (system, bsha)"
C17 | line | T5\cl979_keyan3_check_w5_threshold\CHECK_CL979_W5_THRESHOLD.md | 9 | contains "核定 W5 门槛为 GPU 0 剩余显存不少于 7,449 MiB"
C18 | sha | T5\cl812_wayformer_s06_dev_scoring_prelaunch\final_review_s06_20261205\records\real_score_06_01\log.suffix | b55cce91cb7053dc8fbec8bd4f58b6ca8cc5917148fc3d40c98eb7126cee526c
C19 | line | T5\cl439_heldout_blind_final_fit\out\SPEC_HELDOUT_BLIND_FINAL_FIT_v0_2.md | 116 | contains "Append only, without preassigning numbers or rewriting prior entries"
C28 | line | T5\cl449_heldout_blind_fit_entry\REPORT_CL449.md | 68 | contains "SUCCESS 已提交、封存物仍在 private"
C29 | line | T5\cl448_rulings_o4_reader_supplement_blind_fit\RULINGS_2026-11-21_0049_o4_and_womd_module.md | 18 | contains "允许重启，不设次数上限，附五个条件"
C35 | exec | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
N01 | nocode | 派发的范围、发出条件、依据与交付要求
N02 | nocode | 步骤安排；期望值由执行方脚本从所绑原件读出
N03 | nocode | 验收性质与应失败情形，由执行方写进验收计划
N04 | nocode | 约束
N05 | nocode | 执行方须核的性质与应失败情形，写进其验收计划；不是对现有代码行为的断言
```
