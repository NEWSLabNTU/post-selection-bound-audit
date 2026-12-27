# 放行：Wayformer nuPlan 留出三颗无标签正式账

Tier 2 - 若有错，三份账换新根重来，约一天；标签没有动过 [N01]。
Action: release phase142.py run_all.py

写于 2026-12-22 20:53，统筹（Claude 会话）。收件：「Wayformer nuPlan（142）」。先调用 research-core。

## 一　结论

你的程序我读完了，主体可以用。**下面三个条件都满足，就自己接正式跑：去程、三颗前向、三份回程一次放行，不用再等我。**

1. 第二节那处改好，并有一个能失败的检查。
2. `accept.py` 的走查一步和两组反例全部 PASS：W1 到 W5 一条不少 [C01]。
3. 起跑前 142 的 `/tmp3` 和 241 的 `/home` 各余 150 GB 以上。这个数是三份账约 108 GB，加约四成余量 [N02]。

签字件：
`T5\cl1331_wf_nuplan_142\RELEASE_FORMAL_SIGNED_20261222.json`，摘要 `7fb27934a569d98df0f27645049d2275f1bf2d181d49aad5804cd4e56935e9eb` [C02]。除三个签字字段，其余与你交的空白件逐项相同 [N03]。用 `make_formal.py config` 生成正式配置。

本件绑定的程序摘要是我 20:46 读的那一版。走查中你再改自己写的程序，照旧重跑走查，以走查通过时的摘要为准，差异随报告给我，不算摘要不符。清单里绑定的源码仍一个字节都不改。

负责人的授权 [C03]。真实步骤表 [C04]，证据表 [C05]。

## 二　必须改的一处：断线超过约两分钟会两端互等

- 写端每重试一次就换一个编号，不管文件建没建成：`drive.py` 第 110–112 行，上限 100 次 [C06]。
- 读端只认 0 到 11 号：第 182 行是 `range(1, 12)` [C06]。
- 重试间隔最长 10 秒，所以 Lab Drive 断开大约两分钟以上，写端恢复后用的编号会超过 11，读端永远看不到。两端都不报错，一直等到截止时刻。

怎么改你定，例如只有真正建出文件才换编号，或者读端认到同一个上限。要成立的是：**断开三分钟再恢复，传输自己接上，内容不变。** 反例：用改之前的程序跑同一个例子，必须卡住。本机用临时目录和人为抛错就能测，不必真断盘。改完用新程序再走一次去程，你那支中断重传演练正好覆盖。

## 三　起跑时要定的一处

`run_all.py` 每一程的时限默认 6 小时。正式每份约 36 GB [N02]，走查量小，看不出够不够。按走查实测的速度估一份要多久，时限取估时的三倍，不少于 6 小时。超时等于白传一份。

## 四　回报

1. 起跑后报一次：去程完成时刻、06 的进程号和开始时刻。
2. 06 前向完成后报一次：用时，三份账全部回到 241 的预计时刻。
3. 三份收齐后交一份 Markdown：W1、W3、W4、W5 的正式结果，每颗前向和每份回程的用时，断线和重传记录。
4. W2 不符、前向自己报错、要改绑定源码或数值环境、要碰标签、要删东西：停下报我。

止于三份账在 241 收齐核完。套用、封存、接标签都不在内。密文留着，最后统一请负责人批删除。

```access
READ | pc | T5\cl1331_wf_nuplan_142
WRITE | pc | T5\cl1331_wf_nuplan_142\exec
READ | 142 | /tmp3/thsxw_wf/cl788
WRITE | 142 | /tmp3/thsxw_wf/wf1206
WRITE | 142 | /tmp3/thsxw_wf/wf1206_walk_*
WRITE | 142 | /home/thsxw/labdrive_home/CL1331_WF_*
WRITE | 241 | /home/thsxw/wf_nuplan_7b_241_a01
WRITE | 241 | /home/thsxw/wf_nuplan_7b_walk_*
WRITE | 241 | /home/thsxw/labdrive_home/CL1331_WF_*
FORBID | 241 | /home/thsxw/wf_nuplan_7b_241_a01/native
```

```claims
C01 | sha | T5\cl1331_wf_nuplan_142\exec\checks\accept.py | b94de833ae248a4159df511c8d3fc16bd0be4151e7a20229f03dbf558ec8bc64
C02 | sha | T5\cl1331_wf_nuplan_142\RELEASE_FORMAL_SIGNED_20261222.json | 7fb27934a569d98df0f27645049d2275f1bf2d181d49aad5804cd4e56935e9eb
C03 | sha | T5\cl1331_wf_nuplan_142\exec\OWNER_WF142_01.txt | 6e1a8e7ade5b870bbf5a06ce3f180d7248c35dd4629130bc142ecb16f4e91bf7
C04 | sha | T5\cl1331_wf_nuplan_142\WALK_WF_NUPLAN_FORMAL_20261222.md | 5b4ca594f535ccb904c2e1c98564b7559df09f88fd1de2797ddc81b732634295
C05 | sha | T5\cl1331_wf_nuplan_142\EVIDENCE_WF_NUPLAN_FORMAL_20261222.md | 5a0eba8ea8c52693797854ff5b7c1df9d9ae5de807d1149c3ec46b3c77e0084c
C06 | sha | T5\cl1331_wf_nuplan_142\READ_drive_20261222_2046.py | de912a37d52d15d41d0d40ca400780479cbe260b631501e6a6b9e3e9cabe4dd6
C07 | exec | T5\cl1331_wf_nuplan_142\exec\prog\phase142.py | c0535e75a3cff7f2b66f14fb9fd391798ffe13842a80e1d17a4c4280073e427b
C08 | exec | T5\cl1331_wf_nuplan_142\exec\prog\run_all.py | ebd0bf0cd29483f89043f9a986a35347305d7a6f83fc93ee1743d26a46df30ee
N01 | nocode | 分级说明
N02 | nocode | 4,975,485 个动作，每个动作六路 60 帧 5 列单精度加概率和首选，约 36 GB 一份，由此推算
N03 | nocode | 由脚本从空白件生成，只填三个字段
```
