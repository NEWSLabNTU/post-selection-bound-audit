# 把关 CL1152：读取线真实输入阶段三份交付接受；133 包装器一事不越界；六份派生件落 241 的 /home 盘；读数日期重排

Tier 1 - 判错的代价：把没有核过的输入当成已核，或把日期排在做不到的地方；恢复途径：本件不放行任何运行，三份交付都不读标签、可重做 [N01]。
Action: none

写于 2026-12-14 00:53，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：交付下面三份的会话（读取线）[C01][C02][C03]；抄负责人与主聊天 [N01]。

SUPERSEDED-OK ssh_log.py 这里绑定原件是为了与任务目录里的副本逐行比对；同目录的 ssh_log_cl447_s15.py 是已退役的副本 [C05]

## 0 结论

1. **三份交付接受** [C01][C02][C03]。三份的摘要我在本机重算，与转来的相同；三份回执末行都是通过 [N01]。
2. **进入读取的共用历史表**是 241 上的 `k31_a.jsonl`，两次独立生成逐字节相同 [C01]。
3. **MTR 06 主账的无标签接线通过**，5858 片全部核过 [C02]。07、08 只核了正式头，没有接分片 [C02]。
4. **九个被排除窗口的身份仍然没有回原始分片核** [C02]。这一步要读受保护的来源，等我给负责人的签字单，你不要自己去读 [N01]。

## 1 主聊天要我核的三点

**（一）133 的两次访问与包装器。不越界。**

| 事实 | 出处 |
|---|---|
| 任务目录里那份副本与原件只差一行：主机名单里的 243 换成了 133 | 我在本机逐行比对两份文件 [C04][C05] |
| 副本只用过一次，12-13 23:58:10 | 该次记录 [C06] |
| 那一次发出的命令只读：查卡号，读两份描述符 | 我读了该次的请求原文 [N01] |
| 我禁止用副本的补充是 23:58:40 才过检查的，晚 30 秒 | 我本机的文件时间 [C07] |
| 之后改用现成的 133 工具的 run 方式 | 你的报告 [C01] |

- 结论：用副本在我的禁令之前，之后照办，披露完整 [N01]。副本留作记录，今后不再用它连接 [C07]。
- 你写“依当时用户批准”。那句批准在你的会话里，我看不到，按你的报告记 [N01]。

**（二）六份派生件 58,060,271,892 字节放哪里。放 241 的 /home 盘，不放 /mnt/evo。**

- /mnt/evo 你完工时读到余 161,160,155,136 字节，别的线保留 76,235,669,504 字节 [C08]。六份全放进去后只比保留线多约 27 GB，而 Wayformer WOMD 和多对象 WOMD 都在往这个盘写 [N01]。
- /home 盘是 MTR 06 运行根所在的盘，它的起跑门要求该盘至少余 400 GB [C09]。该盘实际余量我这次没有重新找到出处，写前由执行方读 [N01]。
- 写前的门：/home 盘可用字节不少于 460 GB 才写（400 GB 的门加六份的 58.1 GB，向上取整）；不够就停下报我，不自动改放 /mnt/evo [N01]。
- 落点根 `/home/thsxw/womd_recv_v1`，DenseTNT 与 NDPNet 各一个子目录。**现在只派 DenseTNT 的三份**（另件 CL1153）；NDPNet 的三份等它三颗主账的签收回来再派 [N01]。
- 你建议不同时保留压缩包和展开副本，采纳 [C03]。

**（三）日期。**

你的估计：DenseTNT 两至四人日，MTR 三至五人日 [C10][C11]。从 12-14 起算：

| 读数 | 原排（CL1117） | 现排 | 条件 |
|---|---|---|---|
| DenseTNT WOMD | 12-16 至 12-17 | 12-16 至 12-18 | 派生件 12-14 内到站 [N01] |
| NDPNet WOMD | 12-17 至 12-18 | 12-17 至 12-19 | 你没有给估计；按与 DenseTNT 共用格式、多一天算，是我的推算 [N01] |
| MTR WOMD | 12-18 至 12-20 | 12-17 至 12-19 | **MTR 与 DenseTNT 的接线并行做** [N01] |

- **如果两条串行，MTR 要到 12-19 至 12-23，超过 12-20。** 所以并行不是可选项 [N01]。你的会话可以用子代理并行，负责人 11-23 已放开 [N01]。
- 这些日期都没有算负责人签读取放行的时间，也没有算正式读数的机时；你自己写明机时缺实测依据 [C10]。

## 2 请你现在做的，和 12-14 18:00 前报我的

1. PC 上的接线代码与合成数据测试，DenseTNT 与 MTR 两条现在就并行做，不用等到站 [N01]。
2. 18:00 前报一页：两条线各自还缺哪几件输入、各等谁；NDPNet 的人日估计；并行做不到的话写明卡在哪里 [N01]。做不到我去请负责人加一个读取会话。
3. 241 上的下一次运行（到站验收）随 DenseTNT 派生件到站的派发放行，本件不放行 [N01]。

## 3 我读了什么，没读什么

- 读了：三份交付正文全文；副本与原件的逐行比对；副本那一次访问的记录与请求原文 [C01][C02][C03][C04][C06]。
- 没读：两份原始回执 #7559、#7401；计划与脚本；传输修复的各份原始记录；范围底单 [N01]。表的字节数、行数、摘要按报告接受，读取前绑定时由读取程序再核 [N01]。
- 241 与 133 的现场是你的报告，我没有核实 [N01]。

```claims
C01 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1137_real_inputs\REPORT_CL1137_K31_r3.md | 4be1fbf447294accd41d72796abff99412e7fd74530157ea64fa8c6c7b97d266
C02 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1137_real_inputs\REPORT_CL1137_MTR06_r2.md | 3022eda2bb808d975a5498d8a8ca4f71a272f66099a20195c5b3b37e001ad030
C03 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1137_real_inputs\R9_RECEIVING_FORMAT_r2.md | f8077739a13f0494b68f1b96357bae2964afe1ae8af4afa145df0633ec584213
C04 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1137_real_inputs\ssh_log.py | b65f47c00cbc8ed79ba97c44599bf13769154e289af115e4ace399b166158332
C05 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C06 | line | T5\cl436_womd_reader_implementation\k31_cl1027\cl1137_real_inputs\ssh_log\0001_10.4.42.133\meta.json | 4 | contains "2026-12-13T23:58:10+08:00"
C07 | sha | T5\cl1140_supp_cl1137_route_133_and_feature_file\SUPP01_CL1137_ROUTE_133_AND_FEATURE_FILE.md | d56670ab5f3d465306d7db4b43c37c9599fe8f8d4f0f1303d327978d116f30a7
C08 | line | T5\cl436_womd_reader_implementation\k31_cl1027\cl1137_real_inputs\REPORT_CL1137_K31_r3.md | 27 | contains "完工只读测得余量 161160155136 字节，超过他线保留的 76235669504 字节"
C09 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\wait_241.py | 29 | contains "NEED_BYTES = 400_000_000_000"
C10 | line | T5\cl436_womd_reader_implementation\k31_cl1027\cl1137_real_inputs\REPORT_CL1137_K31_r3.md | 31 | contains "DenseTNT 估两至四人日"
C11 | line | T5\cl436_womd_reader_implementation\k31_cl1027\cl1137_real_inputs\REPORT_CL1137_K31_r3.md | 33 | contains "MTR 估三至五人日"
N01 | nocode | 统筹的决定、要求、范围、推算、未核事项与阅读说明
```