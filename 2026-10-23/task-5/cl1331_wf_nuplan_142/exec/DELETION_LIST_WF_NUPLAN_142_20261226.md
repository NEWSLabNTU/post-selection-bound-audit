# Wayformer nuPlan（142）删除清单

Tier 3 - 删错了拿不回来；只交清单，删除要等负责人点名主机和路径 [N01]。
Action: none

写于 2026-12-26 00:44，「Wayformer nuPlan（142）」会话。按统筹 12-26 的要求写 [C01]。本轮只读，什么都没删 [N02]。

- **一共 34 条。** 建议点名 1 到 29 号，共 125.9 GB，其中正式密文 120.7 GB。30 到 34 号共 8.2 GB，建议先留 [N03]。
- **Lab Drive 那 27 个目录存在 NAS 140.112.28.100 的 `/home` 上，142 和 241 两台都挂着，挂载点都是 `/home/thsxw/labdrive_home`** [C03][C04]。两台看到的是同一份，在一台上删，另一台也就没了。建议点名在 142 上删，241 的硬盘正忙 [N03]。
- 142 的 `/tmp3/thsxw_wf/wf1206_walk_03` 是 W5 证据，没有列入 [C02]。
- 大小是文件字节数之和，1 GB 按 10 亿字节算。读数在 [C05][C06][C07][C08][C09]，本表由脚本从读数生成 [C33]。

## 一　Lab Drive，27 个目录

密文本身都没有第二份。除 15 到 17 号外，钥匙只在当时的进程里，密文已经解不开 [N05]。最后一栏写的是同样内容的明文在哪里。

|号|主机|完整路径|大小|里面是什么|删掉之后还剩哪几份、在哪里|
|---:|---|---|---:|---|---|
|1|Lab Drive|`/home/thsxw/labdrive_home/CL1331_WF_formal01_2b4d513a7ea7f0ddf28df0d5d8b7ecc6b742163aa12293efb9abcd0c805cc0a0`|7.62 GB|留出历史输入的密文，去程 241→142|明文两份：142 `/tmp3/thsxw_wf/wf1206/cache`，241 `/home/thsxw/wf_nuplan_7b_241_a01/cache` [C10]|
|2|Lab Drive|`/home/thsxw/labdrive_home/CL1331_WF_formal01_f7a6daf1b3874a0cf4aefc3955b36cd8d270a70c948d6dbfab68fbb2ef1a66d6`|37.68 GB|留出 06 正式账的密文，回程 142→241|明文两份：142 `/tmp3/thsxw_wf/wf1206/s20261006`，241 `/home/thsxw/wf_nuplan_7b_241_a01/s20261006` [C11]|
|3|Lab Drive|`/home/thsxw/labdrive_home/CL1331_WF_formal01_f03c8062d5d0b12bf16eed9bb098cf0126fc603de97ea519f462223159120854`|37.68 GB|留出 07 正式账的密文，回程 142→241|明文两份：142 `/tmp3/thsxw_wf/wf1206/s20261007`，241 `/home/thsxw/wf_nuplan_7b_241_a01/s20261007` [C12]|
|4|Lab Drive|`/home/thsxw/labdrive_home/CL1331_WF_formal01_01c3f5d59559b86a5259a04e940d6528bb2e537b34551a0dc65ad3070840f13d`|37.68 GB|留出 08 正式账的密文，回程 142→241|明文两份：142 `/tmp3/thsxw_wf/wf1206/s20261008`，241 `/home/thsxw/wf_nuplan_7b_241_a01/s20261008` [C13]|
|5|Lab Drive|`/home/thsxw/labdrive_home/CL1331_WF_walk01_3e63f66be78d7310b529589c006313868694c6bb1b7607074730e3ec358fe595`|163 MB|走查 100 个开发窗输入的密文，第一次试传|输入原件：142 `/tmp3/thsxw_wf/cl788/full01_20261130_s05/full/receive` [C20]|
|6|Lab Drive|`/home/thsxw/labdrive_home/CL1331_WF_walk01_e1b0190da232c68c8279037d4f6ab1ddfd8bd3f1130137283becdbb918280287`|76 MB|走查 100 个开发窗输入的密文，断线重传演练，传到一半断开|输入原件：142 `/tmp3/thsxw_wf/cl788/full01_20261130_s05/full/receive` [C20]|
|7|Lab Drive|`/home/thsxw/labdrive_home/CL1331_WF_walk01_c413145f3c004390ec65861e4c2b4aec2b7980cbe3139bea0c7e6604d2a1f975`|163 MB|走查 100 个开发窗输入的密文，同一演练的重传|输入原件：142 `/tmp3/thsxw_wf/cl788/full01_20261130_s05/full/receive` [C20]|
|8|Lab Drive|`/home/thsxw/labdrive_home/CL1331_WF_walk01_436681ad6c857655d22e51cca34cfab522c481fcebe4a8327f0eba657a88c80b`|50 MB|走查 100 个开发窗输入的密文，第二次演练，传到一半断开|输入原件：142 `/tmp3/thsxw_wf/cl788/full01_20261130_s05/full/receive` [C20]|
|9|Lab Drive|`/home/thsxw/labdrive_home/CL1331_WF_walk01_ddfc0825a2a519ffd9f98a4b53e12dc261c8346ba066cdb8fceb7e20cfbc58bf`|163 MB|走查 100 个开发窗输入的密文，第二次演练的重传|输入原件：142 `/tmp3/thsxw_wf/cl788/full01_20261130_s05/full/receive` [C20]|
|10|Lab Drive|`/home/thsxw/labdrive_home/CL1331_WF_walk02_3509f86598d26926e32bfbe46af09be8c7ccdf8b6f0623ed37d2d252d743c3b5`|163 MB|走查 100 个开发窗输入的密文，走查去程|输入原件：142 `/tmp3/thsxw_wf/cl788/full01_20261130_s05/full/receive` [C20]|
|11|Lab Drive|`/home/thsxw/labdrive_home/CL1331_WF_walk02_b54788ec943ae1c87258d3a199c0a6a3fc3dd4a983b9bd6e0d4b2ea6ff2e589c`|1.13 GB|走查 06 预测账的密文，回程|同样的预测：142 `/tmp3/thsxw_wf/cl788/full02_20261130_r6/seed_20261006/formal` [C21]|
|12|Lab Drive|`/home/thsxw/labdrive_home/CL1331_WF_walk02_634119f7dc0214b0096027d577e11275bac0ec377e58d590282be3a892b3a169`|1.13 GB|走查 07 预测账的密文，回程|同样的预测：142 `/tmp3/thsxw_wf/cl788/full02_20261130_r6/seed_20261007/formal` [C22]|
|13|Lab Drive|`/home/thsxw/labdrive_home/CL1331_WF_walk02_8e6f3485ac7bc582e064b4278d26fdf1122387b787e4633ef2c8bbd59b82bc74`|1.13 GB|走查 08 预测账的密文，回程|同样的预测：142 `/tmp3/thsxw_wf/cl788/full02_20261130_r6/seed_20261008/formal` [C23]|
|14|Lab Drive|`/home/thsxw/labdrive_home/CL1331_WF_walk03_60ba798528e72c579d2cf1a3f2d052ca86ec6430327cc4a167fda3b79d1c6c9b`|163 MB|走查 100 个开发窗输入的密文，W5 重跑的去程|输入原件：142 `/tmp3/thsxw_wf/cl788/full01_20261130_s05/full/receive` [C20]|
|15|Lab Drive|`/home/thsxw/labdrive_home/CL1331_WF_walk01_setup`|163 MB|建走查根时用的 100 窗输入，加密包。钥匙还在 241 的 `/home/thsxw/wf_nuplan_7b_walk_01/setup/key.bin`，所以仍能解开 [C30]|输入原件：142 `/tmp3/thsxw_wf/cl788/full01_20261130_s05/full/receive` [C20]|
|16|Lab Drive|`/home/thsxw/labdrive_home/CL1331_WF_walk02_setup`|163 MB|建走查根时用的 100 窗输入，加密包。钥匙还在 241 的 `/home/thsxw/wf_nuplan_7b_walk_02/setup/key.bin`，所以仍能解开 [C30]|输入原件：142 `/tmp3/thsxw_wf/cl788/full01_20261130_s05/full/receive` [C20]|
|17|Lab Drive|`/home/thsxw/labdrive_home/CL1331_WF_walk03_setup`|163 MB|建走查根时用的 100 窗输入，加密包。钥匙还在 241 的 `/home/thsxw/wf_nuplan_7b_walk_03/setup/key.bin`，所以仍能解开 [C30]|输入原件：142 `/tmp3/thsxw_wf/cl788/full01_20261130_s05/full/receive` [C20]|
|18|Lab Drive|`/home/thsxw/labdrive_home/CL1331_WF_neg-intact_4e234214c94dea79fff576a7d63e58b3ed5053b7a628486ce041129189bdaa00`|5 MB|收发反例试验，不改动的一组；内容是 3 个开发窗的密文|输入原件：142 `/tmp3/thsxw_wf/cl788/full01_20261130_s05/full/receive` [C20]|
|19|Lab Drive|`/home/thsxw/labdrive_home/CL1331_WF_neg-intact_73e662f3fccaf98dfce474f90caa947291c2f82804bdb0bee473475688827354`|5 MB|收发反例试验，不改动的一组；内容是 3 个开发窗的密文|输入原件：142 `/tmp3/thsxw_wf/cl788/full01_20261130_s05/full/receive` [C20]|
|20|Lab Drive|`/home/thsxw/labdrive_home/CL1331_WF_neg-intact_86cf16c789f39ce17b1107555a938e8792232a0d5e4774e20ed49dee574b20c8`|5 MB|收发反例试验，不改动的一组；内容是 3 个开发窗的密文|输入原件：142 `/tmp3/thsxw_wf/cl788/full01_20261130_s05/full/receive` [C20]|
|21|Lab Drive|`/home/thsxw/labdrive_home/CL1331_WF_neg-flip_4faa66abd09a2cb5fe352f17d26061b0770812fa423d8c9c12a2ca247439a2a9`|5 MB|收发反例试验，密文改一位；内容是 3 个开发窗的密文|输入原件：142 `/tmp3/thsxw_wf/cl788/full01_20261130_s05/full/receive` [C20]|
|22|Lab Drive|`/home/thsxw/labdrive_home/CL1331_WF_neg-flip_72409cf51e34c88f18702a01186ae1ff1ea7ea0b5cd3cbe4c52433486a5410a2`|5 MB|收发反例试验，密文改一位；内容是 3 个开发窗的密文|输入原件：142 `/tmp3/thsxw_wf/cl788/full01_20261130_s05/full/receive` [C20]|
|23|Lab Drive|`/home/thsxw/labdrive_home/CL1331_WF_neg-flip_98b39240e0633bb34cce19abd77a8442f64a106b3a0019583bcd5b52ae6635bf`|5 MB|收发反例试验，密文改一位；内容是 3 个开发窗的密文|输入原件：142 `/tmp3/thsxw_wf/cl788/full01_20261130_s05/full/receive` [C20]|
|24|Lab Drive|`/home/thsxw/labdrive_home/CL1331_WF_neg-missing_1576d4587ad50649e733025153fdb572aeafafb73d9e359c71e75f0bb0f35608`|5 MB|收发反例试验，少一个文件；内容是 3 个开发窗的密文|输入原件：142 `/tmp3/thsxw_wf/cl788/full01_20261130_s05/full/receive` [C20]|
|25|Lab Drive|`/home/thsxw/labdrive_home/CL1331_WF_neg-missing_b8f4cc7d9da35a7dfbf1cc43fb9e368af139bad262edf9330467887d9222d394`|4 MB|收发反例试验，少一个文件；内容是 3 个开发窗的密文|输入原件：142 `/tmp3/thsxw_wf/cl788/full01_20261130_s05/full/receive` [C20]|
|26|Lab Drive|`/home/thsxw/labdrive_home/CL1331_WF_neg-missing_f7119f692fb75939652223a88d5d5c7937598bd2b8447538a5822ed0c6422e76`|4 MB|收发反例试验，少一个文件；内容是 3 个开发窗的密文|输入原件：142 `/tmp3/thsxw_wf/cl788/full01_20261130_s05/full/receive` [C20]|
|27|Lab Drive|`/home/thsxw/labdrive_home/CL1331_WF_bench01`|365 MB|测速用的随机字节，没有项目数据 [C31]|不留，也不需要|

## 二　两个空目录

|号|主机|完整路径|大小|里面是什么|删掉之后还剩哪几份、在哪里|
|---:|---|---|---:|---|---|
|28|142|`/tmp3/thsxw_wf/wf1206_walk_mount_try`|0|空目录，试挂载时留下的 [C07]|没有内容|
|29|241|`/home/thsxw/wf_nuplan_7b_walk_mount_try`|0|空目录，试挂载时留下的 [C08]|没有内容|

## 三　走查根，建议先留

|号|主机|完整路径|大小|里面是什么|删掉之后还剩哪几份、在哪里|
|---:|---|---|---:|---|---|
|30|142|`/tmp3/thsxw_wf/wf1206_walk_01`|667 MB|走查 100 窗输入；收发反例的收发目录；`failed_01` 到 `failed_04` 四次没成的记录|输入原件：142 `/tmp3/thsxw_wf/cl788/full01_20261130_s05/full/receive` [C20]；142 `/tmp3/thsxw_wf/wf1206_walk_03/cache` 也有一份。回执和失败记录：**这些只有这一份**|
|31|142|`/tmp3/thsxw_wf/wf1206_walk_02`|3.61 GB|走查 100 窗输入；06、07、08 三颗走查预测账（W2 的依据）；反例；`failed_01` 到 `failed_03`|预测账：241 `/home/thsxw/wf_nuplan_7b_walk_02` 有相同文件 [C24]，数值又与 142 `/tmp3/thsxw_wf/cl788/full02_20261130_r6` 的存档账逐位相同 [C21][C22][C23]。输入原件：142 `/tmp3/thsxw_wf/cl788/full01_20261130_s05/full/receive` [C20]。回执和失败记录：**这些只有这一份**|
|32|241|`/home/thsxw/wf_nuplan_7b_walk_01`|166 MB|走查根的 241 一侧：100 窗输入、发送回执、`failed_01` 到 `failed_04`|输入原件：142 `/tmp3/thsxw_wf/cl788/full01_20261130_s05/full/receive` [C20]。回执和失败记录：**这些只有这一份**|
|33|241|`/home/thsxw/wf_nuplan_7b_walk_02`|3.56 GB|走查根的 241 一侧：100 窗输入、收到的三颗走查预测账、回执|预测账：142 `/tmp3/thsxw_wf/wf1206_walk_02` 有相同文件 [C24]；两边都删的话，还剩 142 `/tmp3/thsxw_wf/cl788/full02_20261130_r6` 的存档账，数值逐位相同 [C21][C22][C23]。输入原件：142 `/tmp3/thsxw_wf/cl788/full01_20261130_s05/full/receive` [C20]。回执：**这些只有这一份**|
|34|241|`/home/thsxw/wf_nuplan_7b_walk_03`|165 MB|W5 重跑的 241 一侧：100 窗输入、发送回执|输入原件：142 `/tmp3/thsxw_wf/cl788/full01_20261130_s05/full/receive` [C20]；142 `/tmp3/thsxw_wf/wf1206_walk_03/cache` 也有一份。回执：**这些只有这一份**|

先留的理由：走查的回执和失败记录只有这一份，总共才 8.2 GB；34 号和 W5 证据是一次运行的两端 [N03]。核对脚本的输出另存在电脑 `D:\Codex\2026-10-23\task-5\cl1331_wf_nuplan_142\exec\records`，但那不是原始文件。

## 四　没查证的

- NAS 有没有回收站或快照，删了以后空间是否马上放出来，不知道 [N04]。
- 241 上走查输入这次没能重算摘要，硬盘太忙，超时了 [C35]。241 的 `/home` 现在用了 97%，余 250 GB [C32]。删 Lab Drive 的密文不会给 241 的硬盘腾出空间 [C04]。
- 走查 01 的失败目录名单在 [C34]。

SUPERSEDED-OK dl142.txt 读的是前 4 个 Lab Drive 目录，dl142_drive.txt 读其余 23 个，dl142_local.txt 读 142 本地目录，三份互补。
SUPERSEDED-OK dl241.txt 读的是 241 上看到的 27 个目录名和挂载，dl241_local.txt 读 241 本地目录，两份互补。

```claims
C01 | sha | T5\cl1331_wf_nuplan_142\exec\COORD_WF142_DELLIST_20261226.txt | 1d6233d717871a2098d4625ca6909f01ea6a20d03af7092ec562607399893e59
C02 | sha | T5\cl1331_wf_nuplan_142\exec\REPORT_WF_NUPLAN_142_SUPP01_W5_20261226.md | a640a1bdefa9c43bf12e4acbac08501d98e7a6315e3e649bc0e5319e3acf59ef
C03 | line | T5\cl1331_wf_nuplan_142\exec\records\dellist\dl142.txt | 2 | contains "thsxw@140.112.28.100:/home /home/thsxw/labdrive_home fuse.sshfs"
C04 | line | T5\cl1331_wf_nuplan_142\exec\records\dellist\dl241.txt | 2 | contains "thsxw@140.112.28.100:/home /home/thsxw/labdrive_home fuse.sshfs"
C05 | sha | T5\cl1331_wf_nuplan_142\exec\records\dellist\dl142.txt | 26498df4c72a83bc2c62558786501f956efc49e6d7d81ee54c12f006cc9d2086
C06 | sha | T5\cl1331_wf_nuplan_142\exec\records\dellist\dl142_drive.txt | 189bee036b03816c119684a83e3e04b984e2b37c941c7c9ff310959478bed0f2
C07 | sha | T5\cl1331_wf_nuplan_142\exec\records\dellist\dl142_local.txt | b75ed43dc4a500d6897e1a52369bb7b2d60291e3283f0068b58672992a39f257
C08 | sha | T5\cl1331_wf_nuplan_142\exec\records\dellist\dl241_local.txt | 73ed4fcd2be32ac3c53c139455641886db997b2fafaf7651da5fb36f226da313
C09 | sha | T5\cl1331_wf_nuplan_142\exec\records\dellist\dl241.txt | 088b27328d5e642af39ffc54f7efb0936a3fc920d1b78f2b30b079aca7322178
C10 | line | T5\cl1331_wf_nuplan_142\exec\records\accept_formal.txt | 1 | contains "W1 project: file table digest on both hosts"
C11 | line | T5\cl1331_wf_nuplan_142\exec\records\accept_formal.txt | 3 | contains "W1 s20261006: file table digest on both hosts"
C12 | line | T5\cl1331_wf_nuplan_142\exec\records\accept_formal.txt | 5 | contains "W1 s20261007: file table digest on both hosts"
C13 | line | T5\cl1331_wf_nuplan_142\exec\records\accept_formal.txt | 7 | contains "W1 s20261008: file table digest on both hosts"
C20 | output | T5\cl1331_wf_nuplan_142\exec\records\dellist\dl_cache142.txt | regex ^CACHE \S+ 5a727c9f0fc4cafe116115db4e6bfd081119608057d272005ba3493ae6b5f8fd | exactly 4
C21 | line | T5\cl1331_wf_nuplan_142\exec\records\walk02\accept_walk.txt | 38 | contains "W2 s20261006: arrays that differ in any bit"
C22 | line | T5\cl1331_wf_nuplan_142\exec\records\walk02\accept_walk.txt | 43 | contains "W2 s20261007: arrays that differ in any bit"
C23 | line | T5\cl1331_wf_nuplan_142\exec\records\walk02\accept_walk.txt | 48 | contains "W2 s20261008: arrays that differ in any bit"
C24 | output | T5\cl1331_wf_nuplan_142\exec\records\walk02\accept_walk.txt | regex PASS  W1 s2026\d+: file table digest on both hosts | exactly 3
C30 | output | T5\cl1331_wf_nuplan_142\exec\records\dellist\dl_ls241.txt | regex 32 Dec .*/setup/key.bin | exactly 3
C31 | line | T5\cl1331_wf_nuplan_142\exec\bench\bench_drive.py | 1 | contains "Random bytes only, no project data"
C32 | line | T5\cl1331_wf_nuplan_142\exec\records\dellist\dl_ls241.txt | 9 | contains "/dev/sdb1       7.3T  7.0T  250G  97% /home"
C33 | sha | T5\cl1331_wf_nuplan_142\exec\checks\make_dellist.py | 09741461d580a6d58464e0412ace709120f85f85401319a61472445cce7cc1d2
C34 | sha | T5\cl1331_wf_nuplan_142\exec\records\dellist\dl_ls241.txt | 3ac98dddfa0113623d36706fb10dbd07d481a19e0a4109f3cb0ab2c3e946aea1
C35 | line | T5\cl1331_wf_nuplan_142\exec\records\dellist\dl_cache241.txt | 3 | contains "rc=timeout"
N01 | nocode | 分级说明
N02 | nocode | 执行方自述：本轮只读，没有删除命令
N03 | nocode | 执行方的建议
N04 | nocode | 没有查证的事项，照实写明
N05 | nocode | 通道每次在进程里新生成密钥，见派发时的程序说明
```
