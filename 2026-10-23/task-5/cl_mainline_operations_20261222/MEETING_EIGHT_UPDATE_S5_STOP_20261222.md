# 论文主线总表更正　NDPNet WOMD 的 S5 正控异常停止

Tier 3 - 本页覆盖会前总表中 NDPNet WOMD 的当前状态。原件保留。只使用本机已交的行政记录和代码，无新增站点读取、计算或接收许可。研究规范版本见 [C03]〔[C01][C02][C04]–[C10][C30]–[C39]〕。
Action: none
Kind: supplement

## 结论与影响

台北 2026 年 12 月 22 日，原号 E9-S5-125705-a01-r3 在 14:17:24 记录停止，外层退出码 1。15:10:18 至 15:10:19 的行政查询 #10477 才返回这件事。已启的 1、2、3 均退出 1，父端未登记任何完整桶，4 到 19 以及 0 未启，未见全局闭合。原先确认的资源交还、计时和进程内阶段进度仍有原证，均不能抵作验收。上一页对运行情况引用的是更早采样，现在以本页为准〔[C01][C02][C11] 201–214、307–320 [C27][C28][C30]–[C37]〕。

本次为无噪声正控 E9，不能形成 107 组验收、K6 通过或 T1 正式读取的依据。停止原号，不补开剩余桶，不重发或重读，不沿用已用票或借旧计时补组。DenseTNT 的四组验收由独立原件支持，不受本次结果变更影响。现有正式主表仍覆盖三种模型共四格〔[C01][C02][C04] 124–140 [C05]–[C08][C11][C12][C32][C35][C42]〕。

## 主线独立复核

- 以 #10360 的原受理和 #10477 的终态核对原票、上下文、父与监督进程身份、启动时刻。按原程序的序列化方式重建外层退出记录，摘要相同。该任务在外层结束时，剩余时限大于预留时长与预计一步之和。原授权到期无法解释本次退出〔[C04]–[C10][C19]–[C25][C30]–[C37]〕。
- 对比 #10463 与 #10477，两次请求的原字节相同。前者内部分步取样，启动时刻早于第一份退出记录，不能用该次通信的结束时刻证明进程仍在。两次均看到 capacity_001453 与同一 T1 交还摘要。读写条件 io_clear 为 false，原程序在快照有效时会等待。此前的额度采纳仍成立〔[C11] 69–85、162–171 [C13] 210–259 [C26]–[C35][C38][C39]〕。
- 从原行政字段重建 stopped 和三份退出记录，全部命中其原摘要。按正常完成路径加入空 packet_sha 后三份均不匹配。异常路径先要求停止并关闭管道，再依次等待并写出记录。第一份退出记录在 14:12:51 写下，不能确认该路最先失败，也不能将其余两路认定为独立故障〔[C11] 100–108、135–136、201–210、310–320 [C12] 136–142 [C30] 74–94 [C32][C34][C35]〕。
- 现场停止记录仅保存 ValueError 类别。原监督程序丢弃计算父进程的标准流，子进程也关闭常规输出。#10477 所见异常栈落在行政观察程序对已停任务的检查，不能定位原异常行。不得据此认定内存耗尽、某个种子失败、T1 交还引发故障或科学对照未通过〔[C11] 310–320 [C12] 136–142 [C15] 129–135 [C19] 82–108 [C20] 77–106 [C30] 124–133 [C32][C33]〕。

## 一条已复现的工程风险

按原文件摘要抽取计时与阶段核查函数，在本机用虚拟时间、内存写入、合成资源和进程身份核了六种情况，没有调用模型或真实站点。快照先记采样时刻，写入并同步后才验有效期。读写忙且快照年龄恰为 10 秒时进入等待。模拟耗时为 10000000001 ns 时，admission.py 第 63 行抛出 ValueError。若在第一个核验之后才超过时限，parent.py 第 70 行也会抛出同类异常。读写正常的过期快照同样可能触发。现场没有两次核对的实际耗时，快照时间和退出写入时间的差包含其他步骤，不能用于判定根因〔[C11] 69–85、137–143、162–171 [C13] 239–269 [C14] 60–67 [C16] 13–45 [C18][C35][C38][C39]〕。

后续工程建议保留原时限，过期样本永不放行，等待时必须另取新样本。单独记录首个故障的程序位置、阶段和核验时差，不保留参数或科学数值。其他校验失败仍停。需新方案独立验证并另行核准，原程序与原票不改〔[C04]–[C07][C11]–[C15][C35][C37]–[C39]〕。

## 同时段的独立任务

Wayformer nuPlan 的历史投影于 15:12:04 至 15:12:05 的 #10478 仍为 STARTED。本页未收到该阶段完成件，不据此报告已前向。MTR WOMD 的 08 C 在 15:00 行政记录中累计 3766 窗、2086286 动作。MTR nuPlan 的 07 保留原 K7 停止结论〔[C02][C40][C41][C43]–[C46]〕。

```claims
C01 | sha | T5\cl_mainline_operations_20261222\MEETING_EIGHT_1442_20261222.md | 8d9f8252ee34e3e18ca9de9afbc1a406fb49b08ceb2ee83b2a2ca0daae102dbe
C02 | sha | T5\cl_mainline_operations_20261222\MEETING_EIGHT_UPDATE_1457_20261222.md | 71af65e6a3379562dce4b935ed5018dda2762c43dedcbe9b2c9799f292ae3444
C03 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C04 | sha | T5\cl1330_keyan10\ndp\START_S5.md | feaeb234b03aa7d962cf7b33c24a14c3560778f8947e4ff6c262f4773c197ae3
C05 | sha | T5\cl1330_keyan10\ndp\DELEGATED_S5_EXECUTE.txt | d19fe0df515e5810d3d3b7fb97fe34de6c67caf6ab9c71487961fd0dca2ee17b
C06 | sha | T5\cl1330_keyan10\ndp\DELEGATED_S5_TRANSITION.txt | dd8534b4b85ae68ab4fa60bc074f464eed97d2a3a46b2de0d623609c3ac26c1c
C07 | sha | T5\cl1330_keyan10\ndp\DELEGATED_S5_STAGED.txt | 1f84f55a228b99936cd5fd0b745209b352cd305285adc7f2ccb8731cdd494a8b
C08 | sha | T5\cl1330_keyan10\ndp\s5_staged\E9-S5-125705-a01-r3\grant.json | c314084e78c067871a7581c3b71270591f48ad1bbfc74ff6f98287478de2e819
C09 | sha | T5\cl1330_keyan10\ndp\s5_staged\E9-S5-125705-a01-r3\review.json | 99204f32c64493f5e1c2c6a048b3323efba77c21608cf6f73753ba301d9a94db
C10 | sha | T5\cl1330_keyan10\ndp\s5_staged\code\FILES.json | b6dfe63e19d39df5188bdaae8eda574161beca047d452a36bcf27663c323e604
C11 | sha | T5\cl1330_keyan10\ndp\s5_staged\code\parent.py | 1aaf2658de607c9d1972bac0ced74200218dd53be3a49f1ffa29a5f5e7e82be9
C12 | sha | T5\cl1330_keyan10\ndp\s5_staged\code\lane.py | 8233c5f12419e99cc61910d28a7bc43e42f3d812c88a194f12ec6661b4dc60c3
C13 | sha | T5\cl1330_keyan10\ndp\s5_staged\code\site_resources.py | d2f3950250a3ba5896dc42a17553b5af52163f02986f143c4eae61d12022367b
C14 | sha | T5\cl1330_keyan10\ndp\s5_staged\code\admission.py | f396686acedeace6aeab85945385b4609e67dd3457d541a4c1132ae8ba7a4038
C15 | sha | T5\cl1330_keyan10\ndp\s5_staged\code\site_entry.py | 49759465dd84893996c6fff62bd18cbf3928ed90bd8c2438d4443fba2d485489
C16 | sha | T5\cl1330_keyan10\ndp\s5_staged\code\first_bucket.py | 883d81647a31617902ec5223dfb04b499f16968ce76dbde25602484b795b7ec9
C17 | sha | T5\cl1330_keyan10\ndp\s5_staged\code\bridge.py | a2c967a23c119c201aa2399860a2c7b84fab62ff96c98eae7bde2e4b889c3a08
C18 | sha | T5\cl1330_keyan10\ndp\s5_staged\code\site_custody.py | 93907e518680a82106396fa7458c5369ee71fca65149562218e80ebc109e7979
C19 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1330_ndp_s5\staged_pc\receive_241_b\prepare.py | 556eb445cf5f159f33c402d7b7ba09a59b4c1343ae703f65112464e6229f2420
C20 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1330_ndp_s5\site_final_pc\receive_241\remote.py | 6dbbba0676c5c1e4a7248581db1432ad2df7c43e1ff9e412d72919ba848de083
C21 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1330_ndp_s5\staged_pc\receive_241_b\E9-S5-125705-a01-r3\accept_once.sh | ab1be6d3602ef3aa626895f7e5ca156da793d613be01f4f19941928e19ba0a58
C22 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10360_10.4.42.241\request.txt | 3bdb49912ddddc6162a7a4fdd2de2a59c4c17d7aaca02b90e055242924a922e9
C23 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10360_10.4.42.241\meta.json | aab5527ad39e432aefa6f6855ce7539866e1d0f8a3b794a3c39064ded3e2effd
C24 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10360_10.4.42.241\stdout.txt | 28fdb2cf6e8c52578ebbc67ff125fd298b2a7a8f82d9d0de7cba3c760de58641
C25 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10360_10.4.42.241\stderr.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C26 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10463_10.4.42.241\request.txt | e680d05c430d6e36e8b9b556512f212622e6c5df02a1c091973e287198e91bb8
C27 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10463_10.4.42.241\meta.json | 888e83a66f7cd080bcfb4bd25c1908915014c7eb6fbb337405ec2c6ced728d5d
C28 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10463_10.4.42.241\stdout.txt | 8dc32d354cd345769a9414b47205cf39005a5ab5a2442cf5bca54d51601d23eb
C29 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10463_10.4.42.241\stderr.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C30 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10477_10.4.42.241\request.txt | e680d05c430d6e36e8b9b556512f212622e6c5df02a1c091973e287198e91bb8
C31 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10477_10.4.42.241\meta.json | 75bc87cf4e1962e71c3065856ff00ac82167be6cf7bbe903f84eb7a2f37fc6e0
C32 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10477_10.4.42.241\stdout.txt | 8fd4d31591502a9b5d2e65a734c5ae389baabdc2995e30dc1c3201ba01b8a35c
C33 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10477_10.4.42.241\stderr.txt | ea2a8496ef0da26ac9c9b681721b2e912ffe77e8e6e43a2dff8242fac9bba4bf
C34 | sha | T5\cl_mainline_operations_20261222\ndp_s5_admin_stop01.py | 528960aceb39e9f3f421bee10173f158037483b1ac566765b6cdadea89df4106
C35 | sha | T5\cl_mainline_operations_20261222\records\ndp_s5_admin_stop01.txt | 5274023b9669e158da6cff1acb8793491734d3da476a42fecee9a50cc2cd465b
C36 | sha | T5\cl_mainline_operations_20261222\ndp_s5_origin01.py | d86b7bc0e94bd4ac6a5218914cf9aeb0735d5336ab7598653beba011ca6f73b3
C37 | sha | T5\cl_mainline_operations_20261222\records\ndp_s5_origin01.txt | b564a00af85d63852dfb0cd402403b17082bceee16012e9a8a2b0d8795316f3f
C38 | sha | T5\cl_mainline_operations_20261222\ndp_s5_clock_probe01.py | 127a2b7ce09cbace7bd3e9b051004223aad46e81a9de55a25ef07c3d220e782f
C39 | sha | T5\cl_mainline_operations_20261222\records\ndp_s5_clock_probe01.txt | d2658fa633088605bbcc38dfddad543bdcd122c272413df2c84d8285c77a40db
C40 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10478_10.4.42.241\meta.json | b1c451cc712980da4288f6588a394aaf6c94ae5c36c22f61dc81234e56b32a19
C41 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10478_10.4.42.241\stdout.txt | a6feb05bdb438e40b75bb64b58099637a4606e0a024a1ef41137f1f598d02394
C42 | sha | T5\cl_mainline_operations_20261222\DENSE_FOUR_RECEIPT_20261222_r2.md | 8ff6ad15c48c623792e2ed6ad2268946b510eadff9738fd96e7c7d031dbcc49d
C43 | sha | T5\cl_mainline_operations_20261222\WF7B241_PROJECT_A01.md | 0f73c8c101f64202653595bd721045e7c83ba97f76a6369f56650919a2db3479
C44 | sha | T5\cl_mainline_operations_20261222\MTR07_LOC_K7_RECEIPT_20261222_r2.md | d7b8e9a2b2ef086c0a9a395c28c196618c2404a417ff76a7fa53cf4a78c2cf10
C45 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\link08prod\phaseC08_1500.out | b8ba063a87db5b42dff4bfd453ce784ec8b2b7b3329c78817ecbf19b34fea2d3
C46 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\link08prod\phaseC08_1500.status | f7c34d228fa4b72dfb2c8ef842b02244daa4a28fdba7916b7d4e2720e9af5100
```
