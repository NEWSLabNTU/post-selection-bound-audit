# 批准 CL1149：MTR WOMD 06 在 241 GPU1 的等待脚本、起跑脚本与整个包，按摘要批准；第 0 节四件事的答复

Tier 2 - 判错的代价：等待程序在不该起的时候起跑，挤掉同卡任务或白占一张卡几个小时；恢复途径：前向不读标签、可重算，每个程序可续跑 [C01]。
Action: approve T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\build_03\arm_241.sh

写于 2026-12-14 00:45，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：交付 CL1138 的会话（MTR WOMD 执行）[C01]。本件是补充 02 之后的批准 [C02]。

SUPERSEDED-OK ssh_log.py 同目录的 ssh_log_cl447_s15.py 是已退役的副本，连接照用原件 [C03]
SUPERSEDED-OK arm_241.sh 批准的是 build_03 里的这一份，按摘要认；包外同名的那一份不用 [C06]

**转发本件即批准。** 批准的是下面四个摘要，字节变了批准就失效 [N01]：

| 件 | SHA-256 |
|---|---|
| 等待脚本 `wait_241.py` | 131da3c6d94322a8bab8e2d6e2f26316ff3e30d7e4aef13888bcc723c3b26f42 [C04] |
| 起跑脚本 `run_241.sh` | ba038d594901cf23168d4e8be0584062246f0af4beb1e276197442d868b8714e [C05] |
| 挂上用的脚本 `build_03\arm_241.sh` | 491a2b1382cc335d4cd0b34d283d9964447ea28c1933eafab17bc908a71c0d14 [C06] |
| 包清单 `build_03\pkg_241\PACKAGE_SHA256.txt` | 18d3688d77e924d3abe215ecb510ce9fcacf4c9a5af24b386dbe3d288dd2cf82 [C07] |

**本件不批准：** 读标签或真值、打分；给任何进程发信号；碰 Wayformer WOMD 那条链和它的等待程序；07、08 的段搬到 241 [N01]。

## 0 四件事

1. **批准。** 走查表与证据清单在本件同目录 [C08][C09]。两份脚本、挂上脚本、队列程序、领取程序、两个核对程序、预检与准备程序我逐行读了 [N01]。
2. **访问块补上，只读** [N01]。见文末访问块。那条链的结束标记只许等待程序读这一个文件 [C10]。
3. **NAS 现在不放开。** 你写的路径中间是省略的，我不按省略的路径放行。产物先留在 241。请把三个目录的完整路径和 07、08 那边同名规则的出处给我，我随下一份放开 [N01]。
4. **07、08 维持先到先领，不改。** 我在 G-4 里要的是同一段只在一台机器上算；领取表用独占建文件保证了这一点，机器在领走时记下 [C11]。“每一段事先写明机器”是我自己写的要求，这里由我放宽，理由是写死要多等几个小时而保护的性质没有变 [N01]。交付时的队列表按实际领走的机器填。

## 1 挂上的次序与条件

1. 先做你说的 CPU 预检；不过就不挂，报告 [C12]。
2. 用批准的那一份 `arm_241.sh` 挂上，把它的全部输出存下，报我一行：等待程序的进程号、`W_ARMED` 那一行 [C06]。
3. **挂上之后，不要留任何命令行里带着那条链目录名的长驻进程**，例如一直开着看它日志的命令。等待程序会把它算作链的程序而一直等 [C13]。读那条链的状态用读完即退的命令。
4. 本卡核对不过是发现：停下报告，不重跑，不改门 [C14]。
5. 等待程序到上限没起、或起了没确认：报告原文，不要手动起跑；手动起要我另批 [C15]。
6. 跑完报我：各步的结果行、两张核对回执的摘要、卡上进程的采样文件摘要 [N01]。

## 2 走查里没有演练到的

- 队列程序的真实各步（核对、账本、孪生、零幅段）在 241 GPU1 上没有跑过真的；在 PC 上用合成数据过了，在 133、139 上同一份程序在等 [C01]。它们失败只停下，没有不能重来的花费，所以不挡批准 [C08]。
- 那条链的等待程序有一条返回路不写结束标记 [C16]。那种情形下本等待程序等到上限，卡会空着。06:44 之后你读一次状态；链已结束而没有完成标记的话立刻报我 [N01]。

## 3 第 6 节的发现（08 主证书 B 部）

- 接受为披露项：08 的 B 部换了机器、起段前没有做单动作逐位核对 [C01]。那一段是 12-12 算的，我要求起段前核对的补充是 12-13 才发的 [C17]。
- 你打算在 08 孪生开算前重算 08 主证书的 32 窗，我同意 [C01]。回执里请分开写：32 窗里落在 A 部和 B 部的各几窗、各自是否全同、做核对的是哪台机器。跨机的证据来自与核对机器不同的那一部 [N01]。
- 有任何一窗不同：停下报告，08 的孪生不开算 [N01]。

## 4 请顺手备好的下一项

06 这几本估计 12-14 11:18 至 15:51 之间跑完 [C01]。之后 GPU1 接什么，请现在就把“07、08 没领走的段移到 241”需要搬的东西和用时写一页给我；不搬也行的话写明理由。本件不批准搬 [N01]。

## 5 我读了什么，没读什么

- 读了：交付正文全文；`wait_241.py`、`run_241.sh`、`arm_241.sh`、`zero_queue.py`、`claim_row.py`、`card_check.py`、`host_check.py`、`zero32.py`、`cert_check.py`、`prepare_tree.py`、`preflight.py`、`preflight_241.sh`、241 配置与领取表全文；241 演练输出前 60 行；验收计划；那条链等待程序的结尾 [C01][C08]。
- 只扫了危险调用、没有逐行读：`order_ledger.py`、`zero_share.py`、`noise_share.py`、三个验证程序、`tools06` 下五个文件。扫描没有发现删除或发信号的调用 [N01]。它们是 133、139 上同一份程序 [C01]。
- 没读：PC 上两套演练的原始输出全文、估时脚本；241 现场是你的报告 [N01]。

**停下来报的：** 预检不过；核对不过；要碰访问块之外的路径；原因说不清。工程问题自己修了接着做，逐次列出；但改了批准的四个文件中任何一个字节，就要重新交我批准 [N01]。commit_gate 对你自己未交付草稿的拒绝，如果只涉及标注，算工程问题，不属纪律 A 第 6 类：补上标签或改写措辞而不改实质，重新过闸，保留被拒的回执，列出改了哪些地方；出现 MISMATCH 仍须停下 [N01]。检查纪律 v4 照旧 [C18]。

```access
READ   | pc  | T5\cl1149_approve_mtr_womd_s06_241_gpu1_waiter
READ   | pc  | T5\cl829_mtr_formal_training_entry
WRITE  | pc  | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\*
READ   | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
READ   | 241 | /home/thsxw/mtr_formal_241
WRITE  | 241 | /home/thsxw/mtr_formal_241/cl1138_gpu1
READ   | 241 | /home/thsxw/cl870_mtr_5090_short
READ   | 241 | /mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive
READ   | 241 | /mnt/evo/thsxw/unitraj_av2_v1/repos/ScenarioNet
READ   | 241 | /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages
READ   | 241 | /mnt/evo/thsxw/womd_eval/wf_p7_cl1020/waiter_s07_later/EXIT.json
FORBID | 241 | /mnt/evo/thsxw/womd_eval/formal_v1
```

```claims
C01 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\DELIVERY_CL1138_S06_LEG_241_GPU1_20261214.md | 17a79df5de27ea0cce3f3a9cb45f22d82fb7dd258e5ead39bc1a76d272613dd2
C02 | sha | T5\cl1138_supp_mtr_womd_s06_leg_on_241_gpu1\SUPP02_CL1124_CL1132_CL1123_MTR_WOMD_LEG_ON_241_GPU1.md | a7cdee2f7cadf5e9b081a6819d773da658d35313cac4e13d2ac39f486684e685
C03 | exec | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C04 | exec | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\wait_241.py | 131da3c6d94322a8bab8e2d6e2f26316ff3e30d7e4aef13888bcc723c3b26f42
C05 | exec | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\run_241.sh | ba038d594901cf23168d4e8be0584062246f0af4beb1e276197442d868b8714e
C06 | exec | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\build_03\arm_241.sh | 491a2b1382cc335d4cd0b34d283d9964447ea28c1933eafab17bc908a71c0d14
C07 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\build_03\pkg_241\PACKAGE_SHA256.txt | 18d3688d77e924d3abe215ecb510ce9fcacf4c9a5af24b386dbe3d288dd2cf82
C08 | sha | T5\cl1149_approve_mtr_womd_s06_241_gpu1_waiter\WALK_CL1149_MTR_WOMD_S06_241_GPU1_20261214.md | f4eae09352b7c399f9e0bae11f47fa311e4809510c86960d1ed47d2c67f65eca
C09 | sha | T5\cl1149_approve_mtr_womd_s06_241_gpu1_waiter\EVIDENCE_CL1149_MTR_WOMD_S06_241_GPU1_20261214.md | b2de95f8aced3622044e9df742b2f4d17b6a84f427f6e4891305f9f5463c8e31
C10 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\wait_241.py | 25 | contains "/mnt/evo/thsxw/womd_eval/wf_p7_cl1020/waiter_s07_later/EXIT.json"
C11 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\build_03\pkg_241\claim_row.py | 4 | contains "One exclusive lock file per row (created with O_EXCL), so a row has one owner"
C12 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\build_03\arm_241.sh | 7 | contains "PREFLIGHT_OK seed 20261006"
C13 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\wait_241.py | 90 | contains "a program of the Wayformer 07 chain is still alive"
C14 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\build_03\pkg_241\zero_queue.py | 202 | contains "it is not repeated"
C15 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\wait_241.py | 116 | contains "W_NOT_CONFIRMED"
C16 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7g\waiter.py | 200 | contains "return 7"
C17 | sha | T5\cl1133_supp_cl1124_cl1132_host_check_before_order_ledgers\SUPP01_CL1124_CL1132_HOST_CHECK_BEFORE_ORDER_LEDGERS.md | 90dba0e144d7daa78293d3d0a5f73fd4d5749783475e8b17b5a2b5f70ad2401a
C18 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
N01 | nocode | 统筹的决定、要求、范围、约束、未核事项与阅读说明
```