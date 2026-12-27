# 派发：NDPNet T1 首读，趁 S5 在跑把剩下的准备做完

Tier 1 - 若有错，S5 收完后 T1 起不来，或读完才发现缺一项；首读之前都能改正 [N01]。
Action: run

写于 2026-12-23 10:18，统筹（Claude 会话）。收件：科研（11）。依据是你 02:32 的走查表和证据清单两份草稿 [C01][C02]。先调用 research-core。

**这不是首读放行。** 不接标签，不改 p01 读本，不动 S5 的进程、核和目录。首读仍由负责人批。

## 一　原端代码

你写“原端代码不在我手上”。DenseTNT T1 用过的那一套，本机有副本，就在你自己的目录里：`T5\cl1329_keyan11\dense_t1_sum\join_supp\code241\`，其中 `worker24.py` [C03]、`provider24.py` [C04]、`custody24.py` [C05]、`entry24.py` [C06]。

请照它派生 NDPNet T1 的启动、取数、保管和收件，只换模型、尝试号、目录、读本和入口第 3 版的钉值。走查表里写“未核”的几步，读完代码后补上。要特别写明：某颗在花费之前停下，会不会被记成用过。

## 二　运行设置（写进放行件，由负责人签）

我建议照 S5 的设置跑，不照代码默认：

|项|T1 建议|依据|
|---|---|---|
|策略训练线程|1|S5 在进程里设成 1 [C07][C08]，正控才在同一数值环境下作证|
|拟合内存上限|20 GiB|S5 也改过这个上限 [C09]；你报的 S5 峰值约 10.3 GiB，离默认的 12 GiB 太近 [N02]|
|核|单核，绑定，不用 S5 的三个核|同上|

合同 r3 没有写策略训练的线程数，我查过全文 [N03]。DenseTNT T1 的策略训练用的是代码默认值，读本里默认是 8 [C10]。这一处两个模型不同，只影响策略对照，不影响主表，放行件里照实披露。

## 三　在 241 上从头走一遍，用自造的真值

你走查表第四节第 4 条说得对，这一步要做 [C11]。我批它占用 241 的一个核和约 11 GiB 内存 [N02]，S5 在跑也可以做。

|要成立的|护住什么|该拒的例子|
|---|---|---|
|由真实的启动方起，经正式入口，读真实的无标签输入，真值是自造的|首读那天才第一次走到的路|任何一步打开真实标签，立即停|
|用新的一次性目录和假的尝试号；结果文件写明是自造真值|不和首读混|用首读的号或目录，启动前必须被拒|
|三颗、合并、主表、补充表、逐窗出手标志都写出|一次性步骤不出错|拿掉增补文件，合并投影必须单独报失败|
|报总时长、内存峰值、写盘大小|首读的排期和磁盘|—|

S5 的回执还没有，正控一项用标明是假的替身。这次的数值不看、不外传，跑完只报状态、时长、内存和文件大小。

241 上要写的目录名请先查不存在，再在交付里写明。空余内存或磁盘不够，就等，不挤别人的进程。

## 四　另外三件

1. **导出程序：** 照首读字段的清单写好 NDPNet 版，在自造数据上收、拒各试一次。
2. **读后补合并：** 三颗已写盘、合并或主表失败时，怎样只用盘上的三颗补做，不再读标签。照 DenseTNT 投影补做的办法写，并在自造数据上试一次。
3. **登记文件逐词过一遍：** 补上证据清单里没做的那一项。

## 五　终点误差五项（负责人同意才做）

NDPNet 的读本和入口都没有算终点误差，读完补不回来，你的证据清单第 20 号也写到了 [C12]。**只有负责人转发时写明“要”，这一节才生效；没有写，就跳过。**

做法与 MTR 相同，定义照补充件四第一节 [C13]：`E_FDE`、`H_FDE`、`Hdel_FDE`、`W4_FDE`、`W2_FDE`，只算汇总，不写任何逐窗或逐动作的终点误差。

- 读本不改，在入口加一个模块，像逐窗出手标志那样在评分时接住所需的量。出错只记缺，主表照常走。
- 点值、窗数、标准误、合并和 2,000 次均值的带，都调用 MTR 用的那几个登记函数；窗口清单不同就不出合并值。
- 必须拒的例子：沿用 ADE 选出的赢家；用第 29 帧代替第 30 帧；合并文件里出现逐窗的数。
- 登记补充由主线总表写，负责人签。

做这一节，入口会有新摘要；第三节的走一遍要用最终的入口。

## 六　交付

总报第 7 版现在就可以交，不等本机的全步数走查；走查跑完再补一句结果。

本件的交付时间你先报。目标是 S5 收货之前交齐，这样 S5 一核完就能请负责人批首读。普通工程问题自己解决，事后记录；碰到真标签、数值环境或拿不准的，停下来问。

```access
READ | pc | T5\cl1329_keyan11
READ | pc | T5\cl1334_first_read_fields
READ | pc | T5\cl829_mtr_formal_training_entry
WRITE | pc | T5\cl1329_keyan11
```

```claims
C01 | sha | T5\cl1329_keyan11\ndp_t1_prelaunch\WALK_NDP_T1_DRAFT01_20261223.md | 04a01dec57d9e03836f10395eb58cd409b97a5d000bc20da322300a276d13df3
C02 | sha | T5\cl1329_keyan11\ndp_t1_prelaunch\EVIDENCE_NDP_T1_DRAFT01_20261223.md | f1245aee1f73dbd26fba9089e3d434151d1f5f9da878b318e4eae149beeb9a72
C03 | sha | T5\cl1329_keyan11\dense_t1_sum\join_supp\code241\worker24.py | 758a3cc314b2ce863f9bab6e84d8f7dd8a7e917b71f30c137d8c802470700f40
C04 | sha | T5\cl1329_keyan11\dense_t1_sum\join_supp\code241\provider24.py | 17f514aac952e014e839c6f8a369f9f0e529fa3d2f6df8ea220cec8c0a9f4709
C05 | sha | T5\cl1329_keyan11\dense_t1_sum\join_supp\code241\custody24.py | 1276443eeb0b9fd591dba0bcf423a1cf68757a2018142f90cc2389793dce127f
C06 | sha | T5\cl1329_keyan11\dense_t1_sum\join_supp\code241\entry24.py | 959e6b7faca79b5b814747bab4bab5bce5898fdde5a52b68266d24d9bbdc2fd8
C07 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\entry5.py | 125 | contains "torch.set_num_threads(1)"
C08 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\entry5.py | 137 | contains "threads=1"
C09 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\entry5.py | 142 | contains "kernel.RSS_LIMIT_GB = t.worker_bytes"
C10 | line | T5\cl1329_keyan11\dense_t1_sum\join_supp\code241\cl829_mtr_formal_training_entry\exec\mtr_apply_20261212\r3\code\cl162\core.py | 336 | contains "threads=8"
C11 | line | T5\cl1329_keyan11\ndp_t1_prelaunch\WALK_NDP_T1_DRAFT01_20261223.md | 75 | contains "241 上真实钉值和真实证据从没经入口跑过"
C12 | line | T5\cl1329_keyan11\ndp_t1_prelaunch\EVIDENCE_NDP_T1_DRAFT01_20261223.md | 33 | contains "逐窗的真值轨迹"
C13 | sha | T5\cl1334_first_read_fields\SUPP04_MTR_WOMD_FDE_AGGREGATES_20261222.md | 20ccf52c46569ddeada9c6a32914cd6f3ef5a39c94bb6a935ac1d219c6042b81
C14 | exec | T5\cl1329_keyan11\ndp_t1\r3\entry30\entry30.py | 4d10f33d7ad141ca026b531ac2265bfb3e1313aef631479f17df70ed1dec15ad
N01 | nocode | 分级说明
N02 | nocode | 执行方报的 S5 内存峰值，取自走查表第三节和 12 月 23 日上午的状态报告；11 GiB 是据此取整的预留
N03 | nocode | 统筹用脚本在合同 r3 全文里检索 thread，没有命中
```
