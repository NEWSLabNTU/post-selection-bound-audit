# 裁定 CL1162：多对象 WOMD 的 A、B、C 三件接受；放行仍等跨家族复审；241 `/mnt/evo` 的空间先量清，再定对策

Tier 1 - 判错的代价：起跑时被磁盘门挡住，要多配一行未启动记录、多等一轮批准；恢复途径：门在打开标签之前拒绝，访问不会用掉，本件只放开只读读数 [C01]。
Action: read-only T5\cl131_post_seed2_tools\phase_b\ssh_log.py

写于 2026-12-14 01:42，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件两方：甲 = 交付 CL1158 三件回报的会话（AutoBot 多对象 WOMD）[C01]；乙 = 241 上 Wayformer WOMD 噪声链的执行会话（交付过 CL1095 两个续挂脚本的那一方）[C02]。

SUPERSEDED-OK ssh_log.py 241 的连接工具一直是这一份，同目录里名字相近的文件是别的任务留下的副本，不用 [N01]。

本件不放行任何起跑，不删任何东西，不给任何进程发信号 [N01]。

## 1 给甲：三件接受

- 回报摘要相符，回执结尾是通过 [C01]。我对了原始输出里的起点时刻、三件各自的结论行、三个正式目录都不在的那几行 [C03][C04][C05][C06][C07]。
- 验收计划的摘要记在首跑之前 [C08][C09]。
- **证据的边界我同意你的写法：** A 与 B 靠时间判断，B 没有打开文件，内容由正式扫描核摘要 [C01]。
- **放行还差一样：** 跨家族复审的结果。负责人已把复审请求发出，结果回来之前总日志的开始行不写 [C10]。你停在这里是对的 [N01]。

## 2 241 那块盘的下降：我的推断，还没有量过 [N01]

依据都在本机已有的记录里，我没有连接 241 [N01]：

- 12-13 23 点那份占用报告里，GPU1 上是我们自己的 Wayformer WOMD 07 噪声链，它的程序和参数都在 `/mnt/evo/thsxw/womd_eval/wf_p7_cl1020` 之下 [C11]。
- 同一份报告估过：这条链按 06 的大小还要写约 71 GiB，写完约剩 125 GiB，前提是别人不再写 [C12][C13]。
- 你量到的 151.3 GB 落在这条下降线上 [C14]。**推断：** 主要是我们自己的 07 链在写，写完会停在 130 GB 上下，高于 70 GB 的门 [N01]。
- **这个推断里没有量过的：** 07 链实际还剩几段、每段多大；`/mnt/evo` 上别的账号写了多少 [N01]。MTR WOMD 06 与 08 的零幅段写在 `/home`，不占 `/mnt/evo` [C15][C16]。

**真正会撞门的是下一条链：** Wayformer WOMD 08 的噪声链若照 07 的写法也落在 `/mnt/evo`，再写同样大小就会低于 70 GB [N01]。它要等 08 在 142 上训完，最早今晚 [N01]。

## 3 给乙：一次只读读数（现在就做，不等 07 链结束）

**性质：** 读数能回答三件事，每件写观测值 [N01]：
1. `wf_p7_cl1020` 之下 06、07 各段各占多少字节；07 链还剩几段没写，照 06 同名段的大小还要写多少。
2. `/mnt/evo` 现在可用多少；按第 1 条，07 链结束时可用多少。
3. `/mnt/evo` 顶层各目录各占多少（只列我们账号读得到的；读不到的写读不到）。

做法你定，只读，不进别人的目录 [N01]。必须报出的情形：按第 1 条算出的结束可用量低于 85 GB，或第 2 条的现值比第 1 条能解释的少 20 GB 以上（说明别人也在写）[N01]。

**08 链的去处，先定下：** 多对象 WOMD 的正式运行过它的起跑门之前，08 的噪声链不挂到 `/mnt/evo` 上 [N01]。请你在读数回报里写一句：08 链的输出改写到 `/home` 要动哪几处、数值路径是否不变、要不要重演练 [N01]。这是工程安排，改法你提，我按摘要批 [N01]。

## 4 给甲：起跑当时的次序

- 我那一行放行到了之后、写总日志开始行之前，先读一次三道门（卡、`/mnt/evo`、内存）[C17]。`/mnt/evo` 可用低于 70 GB 就不写开始行，报我 [C18]。
- 起跑脚本自己还会再查一次，那是它的事，照旧 [C17]。
- 不为了过门去腾空间。服务器上删任何东西都要负责人亲口点名主机和路径 [N01]。

## 5 我读了什么，没读什么

- 读了：三件回报全文；原始输出里上面引的各行；门的读数文件；12-13 占用报告里有关盘的各行；起跑公共脚本里有关 `/mnt/evo` 的各行 [C01][C03][C19][C11][C17]。
- 没读：三个检查脚本的全文、验收计划全文、原始输出的其余各行 [N01]。三件都不耗访问，结论行与必须失败的例子我按回报的声明行接受 [C01]。
- 241 的现场是两方的报告，我没有连接 [N01]。

**停下来报的：** 第 3 节两种必须报出的情形；要碰访问块之外的路径。commit_gate 对你自己未交付草稿的拒绝，如果只涉及标注，算工程问题，不属纪律 A 第 6 类：补上标签或改写措辞而不改实质，重新过闸，保留被拒的回执，列出改了哪些地方；出现 MISMATCH 仍须停下 [N01]。检查纪律 v4 照旧 [C20]。

```access
READ   | pc  | T5\cl1162_ruling_multiobj_womd_abc_accepted_and_241_evo_space
READ   | 241 | /mnt/evo
READ   | 241 | /mnt/evo/thsxw/womd_eval/wf_p7_cl1020
```

```claims
C01 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\REPORT_CL1158_ABC.md | e2404162b63e4585ab031f71c335b38647341f8f878537abe49d94d448c23a3b
C02 | sha | T5\cl1095_release_cl1064_chain_rearm_wfwomd\RELEASE_CL1095_WFWOMD_CHAIN_REARM_r2.md | a5714ad4fa3884066e9d4610c20676dac89d916f025065c4dd9b16201ef9516d
C03 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s03\records\ABC_RUN.txt | 12 | contains "observed 2026-12-06T00:07:31+08:00"
C04 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s03\records\ABC_RUN.txt | 39 | contains "A PASS"
C05 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s03\records\ABC_RUN.txt | 64 | contains "B PASS"
C06 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s03\records\ABC_RUN.txt | 89 | contains "C PASS"
C07 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s03\records\ABC_RUN.txt | 85 | contains "formal_release "
C08 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s03\records\PLAN_SHA.txt | 1 | contains "2026-12-14T01:27:40+08:00"
C09 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s03\records\ABC_RUN.txt | 10 | contains "== A 2026-12-14T01:27:53+08:00"
C10 | sha | T5\cl1158_walk_r2_and_approval_multiobj_womd_launcher\APPROVAL_CL1158_MULTIOBJ_WOMD_LAUNCHER_BY_SHA.md | 518f1d1a9c1fe352b36f703d0b5f4efb7d235e1e17042e9b187aba1140e9c980
C11 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1121_gpu_read\REPORT_CL1121_GPU_OCCUPANCY_241.md | 44 | contains "/mnt/evo/thsxw/womd_eval/wf_p7_cl1020/code_p7g/noise_r30.py"
C12 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1121_gpu_read\ESTIMATE.txt | 6 | contains "still to be written by this chain at seed 06 sizes: 71.3"
C13 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1121_gpu_read\ESTIMATE.txt | 7 | contains "if nobody else writes: 124.7"
C14 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s03\records\GATES_READ.txt | 3 | contains "evo_bytes=151343255552"
C15 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_build_01\pkg_241_s08\wait_241_s08.py | 24 | contains "/home/thsxw/mtr_formal_241/cl1138_gpu1/s08"
C16 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s03\records\ABC_RUN.txt | 4 | contains "/home      1859979694080"
C17 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\stage_r2\wmo_start_common.sh | 55 | contains "bytes free, needed $MIN_EVO_BYTES"
C18 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s01\stage_r2\wmo_start_common.sh | 10 | contains "MIN_EVO_BYTES=70000000000"
C19 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\s03\records\GATES_READ.txt | 6d2fd355d06841d38fa0543c51cbf98915d0c09061db4d23c043f63169eeb6a5
C20 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C21 | exec | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
N01 | nocode | 统筹的决定、推断、要求、范围、未核事项与阅读说明
```
