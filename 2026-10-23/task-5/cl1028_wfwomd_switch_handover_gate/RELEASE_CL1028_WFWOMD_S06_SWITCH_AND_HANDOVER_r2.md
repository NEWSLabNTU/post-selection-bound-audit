# 放行 CL1028：Wayformer WOMD 种子 06——P7 第一段切换到 expandable_segments（门槛 22,928 MiB）并接上后续十二段；批 128 默认那一臂不再要

Tier 2 - 判错的代价：第一段起跑两次或因显存不够失败，或者切换中途停下、拟合退出后 241 GPU1 空着；恢复途径：全程不读标签，每一段都能经统筹的放行件重做 [N01]。
Action: release [C02][C03]

写于 2026-12-12 20:06，会话「科研（8）」（统筹，接替科研（7）），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：交付 `DELIVERY_CL1020_32_34_CL1024A_SWITCH_R30_HANDOVER_20261212.md` 的「Wayformer WOMD 缓存构建执行」会话 [C01]。
本件替代同目录下不带 r2 的那一份草稿。那一份过门被拒（有一处提到行号却没有带声明标签），没有发出；除那一句外正文不变 [N01]。

- **转发即可执行。** 不需要负责人签字：负责人的原话是"需要我签字的只有读真值（P9）"[C08]。
- 本件服务的论文句子：Wayformer 在 WOMD 上的主结果和噪声对照。P7 只做不读标签的预测集合 [N01]。
- 上线前的两份文件已写好：走查件 [C04]、证据件 [C05]，都在 `T5\cl1028_wfwomd_switch_handover_gate\` [N01]。
- 检查纪律：`T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md` [C61]。子代理与工作流照它办；代理的结论要由保存的脚本复算后才进交付 [N01]。
- commit_gate 对你自己未交付草稿的标注类拒绝（缺标签、手写时间）属工程：补标签、重过门、留下被拒的回执即可；MISMATCH 仍然要停 [N01]。

## 0 统筹的错（Reviewer's error）

- 我在补充 CL1024-A 第 1 节写的第 2 条依据是：批 128 上两种分配器的比较由生产链的 V 闸来做 [C12]。这句话错了。
- 错在哪里：V 闸比的账本是 P7 第二段做的，和零幅核对出自同一份放行件、同一种分配器 [C11]。P6 只搬文件，没有前向 [C10]。所以 V 闸是同一种设置自己比自己。
- 我当时把这个前提标成"没有核"并请你报告 [C13]。你报告了，前提不成立。在没核的前提上写依据，是我的错 [N01]。
- 结论不变：三颗种子的所有 P7 段都用 `expandable_segments`。依据改成下面三条，这是看到你的报告之后改的 [N01]：
  1. 没有哪一个登记的比较跨两种分配器。R 门、V 门比的两边都出自本次 P7 的同一种设置；Wayformer WOMD 没有任何在默认分配器下做出的集合 [C11][N01]。
  2. 批 24、批 12 上，两种设置在全部窗口上的四个输出逐位相同 [C14][C15]。
  3. 批 128 上两种设置之间**没有测量** [C17]。今后的记录和论文材料照这样写，不写成"已核对" [N01]。
- 没有哪一道门或哪一个阈值因此改变 [N01]。

## 1 把关结果

我没有连 241。表里凡是 241 上的状态，都是你的记录 [N01]。

| 项 | 出处 | 结果 |
|---|---|---|
| 交付字节 | 交付的摘要 [C01] | 相符；回执 PASS [N01] |
| 241 上还没有切换、没有起跑 | 交付第 7 行 [C09] | 执行方报告，未核 [N01] |
| V 闸的账本出自第二段 | `make_p7g_release.py` [C11] | 属实 |
| 批 24、批 12 两种设置逐位相同 | 测量记录 [C14][C15] | 属实 |
| 批 128、expandable：进程占用峰值 22,670 MiB | 测量记录 [C16] | 属实；同批重跑相同，逐窗一批的前 30 帧最大差 3.62e-5 m、Top-1 无变化 [C62] |
| 批 128、默认 | 测量记录 [C17] | 没有测量，还在等 27,536 MiB |
| 门槛 22,928 MiB | 放行文件 [C19]；补充 CL1020-34 的式子 [C18] | 我的脚本复算相符 [C64] |
| 新放行文件与现行那份只差 `card` 和 `release` 两个键 | 我的核对输出 [C20] | 属实；段参数没有变 [N01] |
| 切换包四个文件可由生成器逐字节重新生成 | 我的核对输出 [C21] | 属实 |
| 第一段至多起跑一次 | 第一版等待器读不到成对放行件就只等 [C23]；切换脚本挪开后等 130 秒再查 [C24]；输出目录已存在则程序拒绝 [C25] | 代码如此；替身演练 9/9 [C26] |
| 分配器设置到达第一段 | 子进程环境继承自等待器 [C27]；切换脚本读回等待器的环境，没带上就不放放行件 [C28] | 代码如此 |
| R 门改按前 30 帧判 | 模块草稿 [C29]；第二段 [C30]；零幅核对的包装 [C31] | 与注册一致；演练 71/71 [C32] |
| 输入核对的回执仍然绑定得上 | 我按同一算法复算的代码摘要等于真实回执里的值 [C33][C50] | 相符；相对已放行的代码只有三个文件不同 [C34] |
| 接续包里的字节 | 等于 PC 上的 `code\p7g` [C35]；等于整链演练 05 跑过的字节 [C36] | 相符 |
| 输入核对已封存 | 交付第 82 行 [C49] | 执行方报告；运行台原文我读过 [N01] |

一处不符，如实记下 [C37]：
- 切换演练的运行前清单之后，有两个文件改过：`code\handover\make_p7g_release.py` 和 `code\p7g_rehearsal\rehearse_p7g.py` [C37]。
- 这两个文件属于接续一侧，是为整链演练 05 改的；演练 05 自己的运行前清单之后没有文件再变 [C38]。
- 第一段切换不用它们：切换生成器 [C39] 和第一版等待器的代码 [C66] 自切换演练以来没有变，切换脚本也能逐字节重新生成 [C21]。
- 处置：不挡放行，不要求重演 [N01]。

演练没有覆盖的地方写在走查件第 5、6 节 [C04]。最要紧的三条 [N01]：
- 切换脚本在真实间隔（130 秒对 60 秒一轮）下没有演练过；偏向是多停，停了卡会空着。
- 部署脚本本身没有整体演练过；它失败在任何后续段之前。
- 第二段以后各段在真实模型、真实规模上的第一次运行就是生产运行；失败只花卡时。

## 2 放行一：第一段切换

- 放行 `release_seg1x_T22928\switch_241.sh` 在 241 上执行一次 [C02]。
- **收到即做，不等拟合退出。** 拟合退出前切换最干净；拟合先退出的话，第一版等待器可能自己按默认设置起跑 [C63]。
- 脚本里只有一处改名，没有删除，没有发信号 [C53]。挪开放行文件是补充 CL1020-34 要求的做法 [C22]；文件留在原目录，名字后加 `.first_waiter`。
- 第一版等待器不动，不结束它 [N01]。
- **脚本返回值不是 0：停下报告，附运行台全文。** 不要手工把文件挪回去，不要重跑脚本，不要另起等待器。挪开之后的任何 STOP 都意味着两个等待器都起不了，所以要马上报；我收到后当即定 [N01]。

## 3 放行二：后续十二段的接续

- 放行 `release_handover_s06_x\deploy_and_start_handover_241.sh` 在 241 上执行一次 [C03]。条件：切换脚本返回 0 之后 [N01]。
- 接续程序到时生成的 `RELEASE_P7_S06_LATER.json` 就是我放行的内容，不用再送审 [N01]：
  - 门槛照放行件 CL1020-32 的式子，用第一段在 GPU1 上自己记下的保留峰值 [C41]。按 GPU0 上的实测，这个式子给 22,944 MiB [C42]。
  - 分配器设置没带到后续等待器上，生成的脚本就不放放行文件 [C59]。
- 段的顺序、每段之前重新等卡规则、任何一道门不过即停，都照放行件 CL1020-32 第 3 节，不变 [C56]。
- **第一段失败：** 接续程序停下，什么都不放 [C40]。你停下报告，带当时卡上的读数 [C51]。不自动重起。
- **让卡：** 只在我发件时才挪开 `RELEASE_P7_S06_LATER.json`。办法照放行件 CL1020-32 [C44]；等待器在每段之前核对放行文件是不是起跑时那一份 [C43]。
- 我在补充 CL1024-A 里预先同意的"只改门槛一个值不用再审"，本次用不上，门槛已是实测值 [C52]。

## 4 你的第三问：批 128 的默认那一臂

- 不要了 [C54]。它的结果不改变任何决定，理由在第 0 节 [N01]。
- 已排队的那一臂，请结束它 [N01]：
  - 它的等待没有上限 [C46]；
  - 等到的时候会在 GPU0 上占约 27 GB，持续几分钟 [C17][N01]；
  - 它起跑时不看 GPU0 上有没有我们别的线的进程，可能撞上 [N01]。
- 怎么结束由你定，须满足 [N01]：
  - 只结束你自己为这一臂起的那个等待进程；
  - 不删任何文件；
  - 结束前只读确认它还在等。如果它已经在跑，就让它跑完，把结果报上来。
  - 结束前后的读数写进交付。
- 这一条改了补充 CL1020-34 里"默认"那一臂在批 128 上的要求 [C65]。那是统筹写的约束，由我改 [N01]。

## 5 读取与交回

1. **第一次交回：两个脚本执行完就交，不等拟合** [N01]。内容：
   - 两份运行台全文（ssh_log 记录的文件和行范围）；
   - 新、旧两个等待器的 `events.jsonl`；
   - 第 4 节那个进程结束前后的读数。
   - 交回后不用等我回复，后面按本件自动进行。
2. **第二次交回：第一段封存之后。不挡后续段** [N01]。内容：
   - 三遍前向各自的秒数和换算出的速度。负责人要求第一段跑完后报实测速度 [C48]；
   - `HEADER.json` 里的两个显存峰值，起跑那一刻卡上的读数；
   - 拟合退出到第一段起跑隔了多久。负责人要求一项接一项，不留空档 [C47]；
   - 接续程序算出的门槛、`RELEASE_P7_S06_LATER.json` 的摘要、`arm_console.txt` 里 ALLOCATOR 那一行。
3. 可选：某一后续段运行时，只读看一次该段进程环境里的分配器设置。拿不到也不挡 [C05]。
4. 拟合退出后两小时第一段还没起跑：报告我。不自动降门槛 [C45]。
5. 任何一段 stopped 或 FAILED：停下报告，不重跑，不跳过 [N01]。后续各段多久读一次由你定，写进交付 [N01]。
6. 下一份交付里另写一行：07、08 两颗的检查点各到了哪一步，P6 什么时候能做。我要据此排 07、08 的主线段和 06 噪声段的先后；主线优先 [C55]。

## 6 我读了什么，没读什么

- 全文读过：交付；两份放行脚本；`code\p7\waiter.py`、`ref_xy30.py`；`code\handover\handover.py`、`make_p7g_release.py`；`code\p7g` 的 `waiter.py`、`action_ledger.py`、`noise_r30.py`、`noise_wf.py`；`code\memtest\memtest_alloc.py`；两份演练驱动和整链用例文件；两份演练、批 128 测量、小批量测量的运行台 [N01]。
- 只读了一部分：`cl807_gpu.py`（R 的两个函数和限值）；输入核对运行台（后半部分，含回执和封存文件的列表）；放行件 CL1020-31（讲门槛规则的各句）[N01]。
- 没读：`code\p7g\wfledger` 下的三个文件，以及 CL807、CL286 钉住的其余文件。它们的字节与已放行的清单相同，这次没有改 [C34]。
- 我自己的核对脚本 [C07] 和它的输出 [C06]。第一版脚本有两处解析错误，改在新文件里，旧文件和旧输出都留着 [N01]。

```access
READ   | pc  | T5\cl992_wayformer_womd_training_package
WRITE  | pc  | T5\cl992_wayformer_womd_training_package\s3_exec\*
READ   | pc  | T5\cl1028_wfwomd_switch_handover_gate
READ   | pc  | T5\cl1020_mtr_resume_release
READ   | pc  | T5\cl1024_wfwomd_seg1_alloc_and_118_readonly_check
READ   | pc  | T5\cl635_skills_release_active
READ   | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
RUN    | 241 | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_seg1x_T22928\switch_241.sh
RUN    | 241 | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_handover_s06_x\deploy_and_start_handover_241.sh
READ   | 241 | /mnt/evo/thsxw/unitraj_av2_v1
READ   | 241 | /mnt/evo/thsxw/womd_eval/wf_p6_cl1020
READ   | 241 | /mnt/evo/thsxw/womd_eval/wf_eval_inputs_cl1014
WRITE  | 241 | /mnt/evo/thsxw/womd_eval/wf_p7_cl1020
NOWRITE| 241 | /mnt/evo/thsxw/unitraj_av2_v1
NOWRITE| 241 | /mnt/evo/thsxw/womd_eval/wf_p6_cl1020
NOWRITE| 241 | /mnt/evo/thsxw/womd_eval/wf_eval_inputs_cl1014
```

SUPERSEDED-OK ssh_log.py 本线 241 的记录包装；ssh_log_cl447_s15.py 是 CL447 专用变体

```claims
C01 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\DELIVERY_CL1020_32_34_CL1024A_SWITCH_R30_HANDOVER_20261212.md | a814b0fc5023cbc7b65e68a01d79d2321b7ffea8a42bf05b0c5510d6f88b68e6
C02 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_seg1x_T22928\switch_241.sh | 62c386b950b1ae282bb821b658d2ea8c51cce305418f4d2318b795299741e3ed
C03 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_handover_s06_x\deploy_and_start_handover_241.sh | 738000cd2ee292ba3fb6357caf4b62f6ff5f2b2358d3e56ca2bf9e698bf8eb47
C04 | sha | T5\cl1028_wfwomd_switch_handover_gate\WALK_CL1028_WFWOMD_S06_SWITCH_HANDOVER_20261212.md | e20871b8e962cc67b1dde8419dc3c0f8fee46dc309117921ed00425fa10a87b4
C05 | sha | T5\cl1028_wfwomd_switch_handover_gate\EVIDENCE_CL1028_WFWOMD_S06_SWITCH_HANDOVER_20261212.md | 974db6fa12479471310280d271db7a75d275f2cb04a81b796372279e35d6a588
C06 | sha | T5\cl1028_wfwomd_switch_handover_gate\CHECK_SWITCH_HANDOVER_BYTES_02.txt | a0f9d8d0b19fd0259a31acc39fef5d061f3d92561df08be0a9479c7a09922724
C07 | sha | T5\cl1028_wfwomd_switch_handover_gate\check_switch_handover_bytes_r2.py | 3b961edec6cf043aada1a72fc9860fb2d43edcf0b5aeec2e51e80e931e7d845b
C08 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\OWNER_RULING_20261212_P6_P7_SIGNATURE.md | 4 | contains "需要我签字的只有读真值（P9）"
C09 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\DELIVERY_CL1020_32_34_CL1024A_SWITCH_R30_HANDOVER_20261212.md | 7 | contains "Nothing here has been switched or started on 241"
C10 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\DELIVERY_CL1020_32_34_CL1024A_SWITCH_R30_HANDOVER_20261212.md | 11 | contains "P6 ran no forward; it moved files"
C11 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\handover\make_p7g_release.py | 52 | contains "ledger=first['output'], ledger_seal_sha256='SEAL_OF_SEGMENT_0'"
C12 | line | T5\cl1024_wfwomd_seg1_alloc_and_118_readonly_check\SUPPLEMENT_CL1024_A_WFWOMD_P7_SEG1_ALLOCATOR_AND_THRESHOLD.md | 22 | contains "批 128 上的比较由生产链自己做"
C13 | line | T5\cl1024_wfwomd_seg1_alloc_and_118_readonly_check\SUPPLEMENT_CL1024_A_WFWOMD_P7_SEG1_ALLOCATOR_AND_THRESHOLD.md | 23 | contains "第 2 条依据有一个我没有核的前提"
C14 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\MEMTEST_SMALL_console.txt | 8 | contains "{"all_identical": true, "batch": 24"
C15 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\MEMTEST_SMALL_console.txt | 13 | contains "{"all_identical": true, "batch": 12"
C16 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\WAIT_B128_console.txt | 6 | contains ""process_peak_mib": 22670"
C17 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\WAIT_B128_console.txt | 7 | contains ""min_free_mib": 27536, "run": "b128_default""
C18 | line | T5\cl1020_mtr_resume_release\SUPPLEMENT_CL1020_34_NO_YIELD_241_133_139.md | 37 | contains "新门槛 = 实测进程占用峰值 + 256，向上取整到 16 的倍数"
C19 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_seg1x_T22928\RELEASE_P7_S06_X.json | 3 | contains ""min_free_mib": 22928"
C20 | line | T5\cl1028_wfwomd_switch_handover_gate\CHECK_SWITCH_HANDOVER_BYTES_02.txt | 13 | contains "observed ['card', 'release']"
C21 | line | T5\cl1028_wfwomd_switch_handover_gate\CHECK_SWITCH_HANDOVER_BYTES_02.txt | 21 | contains "OK   1.17 regenerated by make_seg1x_release.build: switch_241.sh"
C22 | line | T5\cl1020_mtr_resume_release\SUPPLEMENT_CL1020_34_NO_YIELD_241_133_139.md | 41 | contains "放行文件 `RELEASE_P7_S06.json` 挪开"
C23 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7\waiter.py | 72 | contains "return None, 'no release file with sidecar'"
C24 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_seg1x_T22928\switch_241.sh | 15 | contains "sleep 130"
C25 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7\ref_xy30.py | 195 | contains "out.mkdir(parents=True, mode=0o700)"
C26 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_SEG1X_01_console.txt | 26 | contains "RESULT PASS 9/9"
C27 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7\waiter.py | 148 | contains "env = dict(os.environ"
C28 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_seg1x_T22928\switch_241.sh | 25 | contains "grep -x 'PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True'"
C29 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_MODULE_WOMD_v0_4_DRAFT.md | 142 | contains "R：零幅每行全部六模态前 30 帧 xy"
C30 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7g\action_ledger.py | 139 | contains "passed = not changed and s0['max_abs_xy30_m'] <= R_LIMIT"
C31 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7g\noise_r30.py | 57 | contains "return d[:, :, :STEPS], dp, wrong"
C32 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\REHEARSAL_P7G_05_console.txt | 124 | contains "RESULT PASS 71/71"
C33 | line | T5\cl1028_wfwomd_switch_handover_gate\CHECK_SWITCH_HANDOVER_BYTES_02.txt | 81 | contains "OK   3.01 digest of GATED by wfledger.storage.canonical against the real receipt"
C34 | line | T5\cl1028_wfwomd_switch_handover_gate\CHECK_SWITCH_HANDOVER_BYTES_02.txt | 85 | contains "observed ['action_ledger.py', 'noise_r30.py', 'waiter.py']"
C35 | line | T5\cl1028_wfwomd_switch_handover_gate\CHECK_SWITCH_HANDOVER_BYTES_02.txt | 47 | contains "OK   2.05 code bytes differing from code/p7g"
C36 | line | T5\cl1028_wfwomd_switch_handover_gate\CHECK_SWITCH_HANDOVER_BYTES_02.txt | 209 | contains "OK   5.02 code to be deployed equals the code of rehearsal 05, every member"
C37 | line | T5\cl1028_wfwomd_switch_handover_gate\CHECK_SWITCH_HANDOVER_BYTES_02.txt | 202 | contains "DIFF 5.01 files changed since PRE_RUN_SHA_SEG1X_01.txt"
C38 | line | T5\cl1028_wfwomd_switch_handover_gate\CHECK_SWITCH_HANDOVER_BYTES_02.txt | 205 | contains "OK   5.01 files changed since PRE_RUN_SHA_P7G_05.txt"
C39 | line | T5\cl1028_wfwomd_switch_handover_gate\CHECK_SWITCH_HANDOVER_BYTES_02.txt | 213 | contains "OK   5.04 switch generator of rehearsal seg1x 01"
C40 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\handover\handover.py | 87 | contains "segment 1 did not complete; nothing is placed"
C41 | line | T5\cl1020_mtr_resume_release\RELEASE_CL1020_32_WFWOMD_INPUT_GATES_AND_CHAIN.md | 40 | contains "门槛 = 第一段实测的保留峰值（MiB）+ 652 + 256，向上取整到 16 的倍数"
C42 | line | T5\cl1028_wfwomd_switch_handover_gate\CHECK_SWITCH_HANDOVER_BYTES_02.txt | 190 | contains "hand-over formula on this reserved peak gives 22944 MiB"
C43 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7g\waiter.py | 180 | contains "more[0]['_sha256'] == released['_sha256']"
C44 | line | T5\cl1020_mtr_resume_release\RELEASE_CL1020_32_WFWOMD_INPUT_GATES_AND_CHAIN.md | 47 | contains "把放行文件挪开即可"
C45 | line | T5\cl1020_mtr_resume_release\RELEASE_CL1020_32_WFWOMD_INPUT_GATES_AND_CHAIN.md | 60 | contains "拟合退出后若两小时内第一段还起不来，你报告我。不要自动降门槛"
C46 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\memtest\memtest_alloc.py | 39 | contains "while held < 2:"
C47 | ruling | T5\cl1020_mtr_resume_release\USER_INSTRUCTION_20261212_1736_NO_YIELD.md | 6 | contains "每张卡上的任务一项接一项无缝衔接"
C48 | ruling | T5\cl1020_mtr_resume_release\USER_INSTRUCTION_20261212_1554_241GPU1_SHARE.md | 5 | contains "P7 第一段跑完后报实测速度"
C49 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\DELIVERY_CL1020_32_34_CL1024A_SWITCH_R30_HANDOVER_20261212.md | 82 | contains "Done, rc 0, sealed at 19:01:39"
C50 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\INPUT_GATES_console.txt | 121 | contains "a2f523803b95b2f7cebc3b1c57a3c9259b06879b7d7caca8ee3f0084c5cc6cf9"
C51 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\DELIVERY_CL1020_32_34_CL1024A_SWITCH_R30_HANDOVER_20261212.md | 101 | contains "If segment 1 ends for lack of memory I stop and report"
C52 | line | T5\cl1024_wfwomd_seg1_alloc_and_118_readonly_check\SUPPLEMENT_CL1024_A_WFWOMD_P7_SEG1_ALLOCATOR_AND_THRESHOLD.md | 40 | contains "之后只改 `card.min_free_mib` 一个值"
C53 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_seg1x_T22928\switch_241.sh | 13 | contains "RELEASE_P7_S06.json.first_waiter"
C54 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\DELIVERY_CL1020_32_34_CL1024A_SWITCH_R30_HANDOVER_20261212.md | 99 | contains "is the default arm at batch 128 still wanted"
C55 | line | T5\cl1020_mtr_resume_release\RELEASE_CL1020_32_WFWOMD_INPUT_GATES_AND_CHAIN.md | 43 | contains "先做论文主线，噪声是辅助，不能挡主线"
C56 | sha | T5\cl1020_mtr_resume_release\RELEASE_CL1020_32_WFWOMD_INPUT_GATES_AND_CHAIN.md | f35e0d665d4f11ecc598ffd8be44cccec1d6b81c2c63683b1c797f6810f7812d
C59 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\handover\make_p7g_release.py | 86 | contains "STOP the waiter has another allocator setting; no release is placed"
C61 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C62 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\WAIT_B128_console.txt | 6 | contains ""max_abs_xy30_m": 3.62396240234375e-05"
C63 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\DELIVERY_CL1020_32_34_CL1024A_SWITCH_R30_HANDOVER_20261212.md | 56 | contains "If the fit exits before the switch, the first waiter may start segment 1 itself"
C64 | line | T5\cl1028_wfwomd_switch_handover_gate\CHECK_SWITCH_HANDOVER_BYTES_02.txt | 189 | contains "OK   4.01 threshold from the measured process peak"
C65 | line | T5\cl1020_mtr_resume_release\SUPPLEMENT_CL1020_34_NO_YIELD_241_133_139.md | 32 | contains "两种分配器：默认"
C66 | line | T5\cl1028_wfwomd_switch_handover_gate\CHECK_SWITCH_HANDOVER_BYTES_02.txt | 214 | contains "OK   5.05 first waiter code of rehearsal seg1x 01 equals release_s06 manifest"
N01 | nocode | 统筹的决定、要求、处置与阅读说明；没有核的事的说明；约 27 GB 与几分钟是按默认设置下的门槛和 GPU0 上那次约 170 秒的运行估的
```
