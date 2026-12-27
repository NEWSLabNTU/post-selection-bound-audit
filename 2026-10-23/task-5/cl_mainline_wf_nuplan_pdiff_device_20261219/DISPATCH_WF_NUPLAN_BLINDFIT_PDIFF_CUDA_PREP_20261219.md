# 给 Wayformer nuPlan 执行会话｜盲终拟合：主机留 241，P_diff 设备改为 241 GPU 0 的 cuda:0；本件只备包与只读核实
Tier 1 - 本件只让你在电脑端重出绑定草稿并只读核 241，写错的代价是草稿重做一次；替身演练与真实拟合各自另凭按摘要的批准。
Action: read-only

写于 2026-12-19 19:55，主线总表（Claude 接手）。收件：交付 `T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1308_local\REPORT_CL1308_WF_NUPLAN.md` 的会话，即 Wayformer nuPlan 执行会话 [C01]。

**负责人已定两条：盲终拟合主机留 241；P_diff 的设备改为 241 GPU 0 的 cuda:0，在首次真实拟合前记录，理由是与 AutoBot 一致；禁止用真实标签在两种设备上各跑一次** [C02]。

## 1 为什么改

- P_diff 决定难度挑窗参照选哪些窗，登记写明那句论文句以该对照为准 [C03]。
- 规格要求正式拟合前绑定实际运行环境，并记载历史正式运行用 CUDA [C04]。
- AutoBot 的盲终拟合绑定是 cuda:0 [C05]，正式运行在 241 GPU 0 上做 [C06]。
- 你这条线现在的三份绑定是 cpu，启动器也只认 cpu [C07]。当初选 CPU 的理由只有占卡 [C08]，没有经负责人裁定。
- 设备字段只进第 5 段的 P_diff 拟合 [C09]；第 2 段的 C-med、N6、S 不读它，这一段保持现状。

## 2 科学约束（不可改）

1. 只改运行环境里与设备有关的字段，取值照 AutoBot 正式绑定的同名字段；线程数、种子、3,000 步、网络、输入摘要、折表、标签路径、发布时刻参数、第 2 段的一切都不动。现有三份绑定的摘要：06 [C10]，07 [C11]，08 [C12]。
2. 任何真实标签的拟合，每颗只在 cuda:0 上做一次首次尝试。不得为了比较而在 CPU 上再做一次真实拟合；已有的 CPU 替身结果只用于第 4 节的无标签比较。
3. 设备改动的记录必须早于任何一次真实启动，原因写“与 AutoBot 正式运行环境一致”，不写用时或占卡。
4. 签收方式、首个成功即锁号、三颗的顺序、访问登记、发布槽规则照现行已签和待签的文字，不因本件放宽或收紧。
5. 主机仍是 241。不把标签、标签派生表或封存件搬到别的机器。

## 3 验收性质

脚本、期望值、该过和该不过的例子由你写进验收计划，先记摘要再跑 [N01]。

| 性质 | 防什么 | 该不过的例子 |
|---|---|---|
| 新旧绑定逐键比，只有设备相关字段不同 [N01] | 顺手改到别的字段 | 线程数或任一输入摘要不同 [N01] |
| 设备相关字段与 AutoBot 正式绑定逐字相同 [N01] | 绑到另一张卡或另一种设置 | 写成 cuda:1 或漏掉 cublas 设置 [N01] |
| 启动器拒绝 cpu 绑定，只认新设备 [N01] | 旧绑定被误用于真实启动 | 旧的 cpu 绑定仍能通过启动检查 [N01] |
| 替身在 cuda:0 上同一绑定启动两次，封存交接物逐字节相同 [C13] | 显卡上不可重复 | 两次有任一字节不同 [N01] |
| 第 2 段的替身输出与原 CPU 替身逐字节相同 [N01] | 设备改动波及主终点策略 | N6 或 S 的任一封存字段不同 [N01] |

## 4 一项无标签比较（随演练一并做）

用同一份真实无标签输入和同一替身标签，比较 cuda:0 与 CPU 两次替身得到的 P_diff：权重最大绝对差；对开发窗打分后的五分位成员不同的窗数；按分数从高到低取前 10%、20%、50% 时两边集合不同的窗数。只报数，不设门槛，不据此改任何东西。替身标签不是真值，这组数只说明设备差异的量级。

## 5 第一步的只读核实（随交付一并报）

- AutoBot 三颗正式盲终拟合回执里的运行环境字段原文 [C14]。
- 241 GPU 0 现在的同卡进程与剩余显存，以及你这条线替身 worker 的显存峰值估计 [C15]。
- 留出集输入文件原定在 142 单机重建 [C16]，而你的报告写 142 运行环境等价性未确立 [C17]。请报两件事的现状和出处：当初定在 142 构建的理由；方案要求的“换机时先核对 dev 子集身份”做过没有、结果是什么 [C18]。只报事实，不改安排。
- 留出侧套用入口打算在哪台机器跑，依据哪一行 [C19]。

## 6 交付

一份短 Markdown：三份新绑定草稿与启动器改动的路径和摘要、逐键差异原始输出、验收计划、cuda:0 替身演练要用的脚本路径和摘要、第 5 节四项的原文与出处。交完就停。我读完脚本按摘要批准替身演练；真实启动仍走三颗的启动令。

## 7 授权与防错

- 工程问题在上述约束内自己解决，事后列出。不碰别人的进程，不用 sudo，不删任何文件，不读标签、留出、确认集和封存件。
- 停下来报的：要动第 2 节任何一条；新旧绑定的差异超出设备相关字段；AutoBot 正式回执的设备与本件所述不符；需要改登记或方案正文。
- 要防的做法：为了让差异核对通过去改核对脚本；在旧绑定文件上原地改（要另出新文件，旧的原样保留）；用真实标签做任何“试一下”。看不懂的地方停下来问，不猜。
- commit_gate 对你自己未交付草稿的拒绝，只涉及标注的，算工程问题，不属纪律 A 第 6 类：补上标签或改写措辞而不改实质，重新过闸，保留被拒的回执，列出改了哪些地方；出现 MISMATCH 仍须停下。
- 检查纪律照 v4：`T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md` [C20]。

```access
READ | pc | T5\cl_mainline_wf_nuplan_pdiff_device_20261219
READ | pc | T5\wayformer_posttraining_ports
WRITE | pc | T5\wayformer_posttraining_ports\policy31\cl1206_7b\*
READ | pc | T5\cl449_heldout_blind_fit_entry
READ | pc | T5\cl972_heldout7b_blindfit_prelaunch
READ | pc | T5\cl413_rulings_1635_freeze_heldout
READ | pc | T5\cl439_heldout_blind_final_fit
READ | pc | T5\cl635_skills_release_active
WRITE | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
```

```claims
C01 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1308_local\REPORT_CL1308_WF_NUPLAN.md | 5693cae63c5c189faa0d621f1b824193f02c59f3e074a292f9b834838db9bc3a
C02 | ruling | T5\cl_mainline_wf_nuplan_pdiff_device_20261219\OWNER_WF_BLINDFIT_HOST_AND_PDIFF_DEVICE_20261219.txt | 6 | contains "同意，开始准备吧"
C03 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 139 | contains "以该对照为准"
C04 | line | T5\cl439_heldout_blind_final_fit\out\SPEC_HELDOUT_BLIND_FINAL_FIT_v0_2.md | 89 | contains "Bind the actual runtime before the single fit"
C05 | line | T5\cl449_heldout_blind_fit_entry\code\tests\make_binding.py | 86 | contains "'device': 'cuda:0'"
C06 | line | T5\cl972_heldout7b_blindfit_prelaunch\RELEASE_SHEET_BLINDFIT_REAL_FILLED_v2.md | 11 | contains "GPU 0 剩余显存"
C07 | line | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\launch241.py | 15 | contains "b['runtime']['device']=='cpu'"
C08 | line | T5\cl1025_wf_nuplan_postfit_three_segments\DISPATCH_CL1025_WF_NUPLAN_POSTFIT_THREE_SEGMENTS_r3.md | 89 | contains "CPU 上用时可以接受就不占卡"
C09 | line | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\cl449\worker.py | 300 | contains "pd = pdiff.fit(PC, X20, J0[r_idx], p, system, rt['device'], int(rt['threads']))"
C10 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\20261006.json | 1b6c94b946bd3d4dca8c6778cc99cea77307d8d0d6e9c1e84874176d0b2c5885
C11 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\20261007.json | 564eb44ef6a63c6dd992a5153e1111f436d0ca3c37000b0afc1407b530e42e96
C12 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\20261008.json | ab8a2aae36134db0ca52f9457b4a469e4202cf62f8620b7abdd8b9faa86e9338
C13 | line | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\plan.md | 365 | contains "两次的输出摘要须逐位相同"
C14 | server | runtime fields in the three AutoBot formal blind-fit receipts or bindings on 241 | executor verifies in step 1
C15 | server | processes and free memory on 241 GPU 0 | executor verifies in step 1
C16 | line | T5\cl1206_wf_nuplan_7b_142_dispatch\GATE_SIGN_CL1206_WF_7B_ROLES_AND_DEV_r4.md | 15 | contains "在 142 单机重建获批的 243 段录制"
C17 | line | T5\wayformer_posttraining_ports\policy31\cl1206_7b\REPORT_CL1206C_142.md | 17 | contains "142 runtime equivalence were not established"
C18 | line | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\plan.md | 331 | contains "换机时先按登记核对 dev 子集身份"
C19 | server | intended host of the held-out apply entry and its basis | executor verifies in step 1
C20 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
N01 | nocode | 验收性质，脚本与期望值由执行会话写进验收计划
```
