# NDPNet S5 正控　改用 DenseTNT 已跑通的提速代码和单进程做法

Tier 1 - 若代码移植有误，会得到一份不能用的正控。只在本机准备，退回重做即可恢复。
Action: read-only

2026 年 12 月 22 日，台北。写给科研（11）。Claude 对话起草，接续「主线总表（二）」。**负责人转发本件，即同意你在本机准备并用自造数据核对。上 241 启动不在本件范围，另等负责人确认一次。** 本件不涉及任何真实未来、训练私表、私有结果或 T1。

## 为什么做

NDPNet 是下一个能检验论文主张的架构。它的 S5 正控 12 月 22 日 14:17 停止，没有完整桶。停因没有查到，第一次报错的位置没有留下来。原会话在本机复现过一个风险，出在并行调度对资源样本的时效检查上，但不能证明这次就是它。〔[C01][C02]〕

**我核到的事。** NDPNet 的 S5 代码树里没有你为 DenseTNT K6 a03 装配的那几处提速。逐文件比对如下。〔[C03]–[C10]〕

|文件|NDPNet S5 现用|K6 a03|改了什么|
|---|---|---|---|
|cl240_core.py|00ddbf73|beca066f|距离计算改用单线程编译函数，形状和类型吻合才启用，否则走原算式 [C06]|
|menu28.c / menu28.so|没有|395f4d80 / ac6ce012|上述编译函数|
|draws.py|526e1b3d|edc4aee1|重抽样计数缓存|
|reader_r2.py|1201d3d0|54ec7b5f|逐动作误差改为一次成批计算 [C10]|

reader_r2.py 请用 DenseTNT 正式 T1 那一版 520f92d4。它比 K6 那版多了数组内存布局检查，布局不合就走原算式，正是你报告 2.5 节里 T1 前要解决的第 1 条。〔[C22]〕

后果是两边单组时间差很多。NDPNet 首组 6,833 秒，K6 a03 平均 1,239 秒。两边场景数、动作菜单、三颗两视图都相同。DenseTNT 的正式 T1 用的也是提速后的 cl240_core.py 和 menu28.so，所以这些代码已经在正式读取里用过。〔[C02][C07][C11][C12]〕

**我在负责人电脑的隔离环境里试过。** 取两棵树原字节，喂同一批自造窗口，只跑拟合与十三臂评分。60、240、240、600 窗四批，全部臂的逐窗数值、出手标志、动作编号和逐折选参的摘要都逐位相同。240 窗以上快 8.6 到 10.0 倍。把一个目标坐标挪动 1e-9 m，摘要就变，说明比对有分辨力。这只覆盖拟合与评分，没有覆盖供体对照、独算和联合归约。〔[C20][C21]〕

**预计省多少（推断）。** 首组 6,833 秒里，按计时号 a02 的分段，独立复算约 1,530 秒，两视图拟合由 06 一颗推到三颗约 3,944 秒，其余约 1,359 秒。独立复算不提速。换代码后每组约 2,000 到 3,300 秒。按原估时算式，三路总历时由 102 小时降到约 34 到 53 小时。真实值以首组为准。〔[C02][C13][C14]〕

## 请你准备什么

**保持不变的科学约束。** 107 组及其顺序、随机流 125705、三颗、两视图、每次干预重拟合、固定策略换目标、七项对照、1e-6 容差、无标签输入、解释器与 NumPy、Torch 版本、每进程 20 GiB 检查线。独立复算模块原字节不动，也不得调用上面的编译函数。〔[C02][C15]〕

**做法从简。** 沿用 K6 a03 已经走通的启动、计时、报错留存和收口方式。不修原来的父子调度，不再做动态放行。你可以选一个进程顺序跑完 107 组，或把 20 个桶事先分给三个各自独立的进程，桶内顺序不变。原串行和双进程在自造数据上的结果已经核过相同。首组跑完就能算出总时长，超出负责人给的上限就停。具体实现由你定，普通工程问题自行解决并事后记录。〔[C13][C16]〕

**交付时要能证明的性质。** 每项由你写检查，并给一个必须失败的反例。

|性质|保护什么|必须失败的情形|
|---|---|---|
|移植前后，107 组自造数据的逐组结果、七项对照、归约和故障检出相同|数值不因提速改变|任一组换用另一份目标|
|独立复算没有用到编译函数|主算与独算不共用同一段距离代码|独算中强行接入该函数|
|20 个桶各跑一次，缺桶、重桶都拒收|107 组完整|漏一桶或重复一桶|
|首次异常的阶段、类型和时刻留得下来|不再出现查不到原因的停止|在任一阶段人为抛错|

**请一并回答。** T1 入口若也换用同一批提速文件，还缺哪些绑定。原 S5 计时号 a02 自 12 月 21 日 09:50 起仍在 241 占一个核，它量的是 T1 里策略训练的时长，单线程跑了 31 小时还没完。DenseTNT 的 T1 平均用约 4.4 核，14.2 小时跑完。请按后者的运行方式给 NDPNet T1 估时。〔[C17][C18]〕

**交付后停下。** 交一份 Markdown，含差异清单、验收表、比对回执、拟用启动命令、首组时间上限和请求的路数。不接站、不占号、不动 a02 和原 S5 目录。

## 需要负责人另行确认的

1. 这一个 NDPNet S5 新号在 241 的原端工作，是否像 12 月 19 日 K6 那次一样交给科研（11）代办。当时的原话是“交给你代办 (Recommended)”，只限那一个号，不能自动延用。〔[C19]〕
2. 在 NDPNet 的 S5 入口里正式绑定上表四处文件。K6 那次也是经批准后才绑定。〔[C12]〕
3. 新号的总时长上限。建议 64 小时，与 K6 a03 相同。

```access
READ | pc | T5\cl1330_keyan10\ndp\*
READ | pc | T5\cl1329_keyan11\*
READ | pc | T5\cl1303_keyan10_mainlines\womd\*
READ | pc | T5\cl436_womd_reader_implementation\k31_cl1027\cl1330_ndp_s5\*
WRITE | pc | T5\cl1329_keyan11\ndp_s5_port\*
```

```claims
C01 | sha | T5\cl_mainline_operations_20261222\MEETING_EIGHT_UPDATE_S5_STOP_20261222.md | 0dc7724069b041290ad64750f75b242fb7f48c4fc3ef3106bd9df0cf0d34a446
C02 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10477_10.4.42.241\stdout.txt | 8fd4d31591502a9b5d2e65a734c5ae389baabdc2995e30dc1c3201ba01b8a35c
C03 | sha | T5\cl1330_keyan10\ndp\s5_staged\code\tree\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\cl240_core.py | 00ddbf7367f935c97ba439d2f36a9a82341636ab2982a99c7040cc7191f7af40
C04 | sha | T5\cl1330_keyan10\ndp\s5_staged\code\tree\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\draws.py | 526e1b3dfff77039b788549c89ddf8bb434d821c0dbb253629118506928d2b85
C05 | sha | T5\cl1330_keyan10\ndp\s5_staged\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\candidate\reader_r2.py | 1201d3d09145ccc3246f1a40233f230f4171d30547502c36fcfb78860a501bcd
C06 | sha | T5\cl1329_keyan11\newnum\a03\r0\numeric_a03\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\cl240_core.py | beca066fc2fb5d3f193d3e5d080d1c359fffa7c20d23f235f4ab51027a5ad138
C07 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\tree\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\menu28.so | ac6ce0125627f3d97ac9b668ba06835c26aca2f92cea1a2be0e006194104a459
C08 | sha | T5\cl1329_keyan11\newnum\a03\r0\numeric_a03\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\menu28.c | 395f4d8000aa57024d13e7e542d9d3dd839a9ea9745d9dac0a81e0a207de77c4
C09 | sha | T5\cl1329_keyan11\newnum\a03\r0\numeric_a03\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\draws.py | edc4aee1d9daab37eff39e51bbb8edecc86116e95ad5dfdb9976284e34c1ee90
C10 | sha | T5\cl1329_keyan11\newnum\a03\r0\numeric_a03\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\candidate\reader_r2.py | 54ec7b5fbdca31d224443836ac086b1bfdcd02e346e5e5b43e977aa4aea63a77
C11 | line | T5\cl1329_keyan11\REPORT_TOTAL_KEYAN11_20261221.md | 84 | contains "平均 1,239.1 秒"
C12 | line | T5\cl1329_keyan11\REPORT_TOTAL_KEYAN11_20261221.md | 46 | contains "正式绑定这两件"
C13 | sha | T5\cl1330_keyan10\ndp\START_S5.md | feaeb234b03aa7d962cf7b33c24a14c3560778f8947e4ff6c262f4773c197ae3
C14 | sha | T5\cl_mainline_operations_20261222\NDP_S5_REVIEW_BEFORE_NEW_ATTEMPT_20261222_r3.md | 54f4b903fc2c395817b26662b76c0fb15de76686d1b5c7595f31ef2f5df90d12
C15 | sha | T5\cl1303_keyan10_mainlines\womd\independent.py | bd861b52f2688d01e3a152749c9c51a2fbd74a1107e90b9ebe6e5e7e92e31021
C16 | sha | T5\cl1330_keyan10\records\s5_serial_01.txt | 98af7519df897098baf49da812e65c2e6d6af709bfc1d95dadf6e87afcf4495d
C17 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\10484_10.4.42.241\stdout.txt | 5 | contains "Dec 21 09:50:11 2026"
C18 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\10457_10.4.42.241\stdout.txt | 1 | contains "51143879438474"
C19 | line | T5\cl1329_keyan11\OWNER_RULING_20261219_1404.txt | 12 | contains "交给你代办 (Recommended)"
C20 | sha | T5\cl_mainline_claude_takeover_20261222\port_check.py | a8e25974ce195bad6ea0c73e43c61c225bb2d77c2403200d6a0284aac55a991c
C21 | sha | T5\cl_mainline_claude_takeover_20261222\PORT_CHECK.txt | f5378f5288f1fa99042ca4c105b5d81b0396ee2c80013d20f2a8d5f99b7541ba
C22 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_dense\join30\tree\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\candidate\reader_r2.py | 520f92d4f31bf653d0872ed0b2630c73815e634de444cbfebb7ae8f64d48ca5e
```
