# 派发：MTR WOMD 首读的收尾准备，兼答父进程交付第六节

Tier 1 - 若有错，首读会晚，或某一颗的一次读取白白花掉；首读之前都能改正 [N01]。
Action: run

写于 2026-12-23 20:16，统筹（Claude 会话）。收件：MTR WOMD（241）。答的是你 19:21 的交付 [C01]。先调用 research-core。

**这不是首读放行。** 不接、不打开真标签和标注；登记页和签字件不改；S5 和 NDPNet 演练的进程、核、目录不碰。

父进程、私有存储和放行检查收下，两份 O_CERT 收下。程序第二节以后还要改，改完一次交齐，不再分批。

## 一　三个取值：两项早有定例，一项照 Wayformer

|项|定为|依据|
|---|---|---|
|可用性检查的匀速预测|`latest_consecutive_pair`|AutoBot 首读的读取程序就是这条 [C02]；MTR 方案写明沿用原登记的可用性检查 [C03]|
|没有标注的窗|`no_label_rows`|AutoBot 是这样 [C04]；Wayformer 首读用的读本在同一处改过，没有标注就是空值 [C05]。你照它写：来源说“有标注”和手里有集合，两者必须一致，不一致就拒|
|两套拟合的容差、特征的差|0.0000001 毫米、1e-10|Wayformer 首读冻结的就是这两个数 [C06]，两套拟合的程序与你的逐字节相同 [N02]。你在整套规模上量到的最大差约 5e-11 毫米 [C07]，离得很远。免标签那一遍照旧按十分之一先试|

**顺带数一件事：** 用 241 上真的无标签输入，数两条匀速规则结果不同的窗有几个，报个数。Wayformer 用的是另一条 [C08]，DenseTNT 和 NDPNet 共用的读本也是 [C09]。个数是 0，对谁都没有影响；不是 0，我转主线总表。

## 二　改程序，一次改完

1. **C 出错改成停下等人：** 同意。
2. **每颗多存三个逐窗的量。只有负责人转发时写明“要”，这一条才生效；没有写，就跳过。** 理由：这几个量只在拟合时存在，读完就没有了 [C10]。存进该颗的一份新私有记录：
   - N6 的带符号投影，取过门槛之前的值，连同该折的门槛；
   - N6 所选那次拟合的预测残差，逐帧长度的平均，毫米；
   - S 所选那次拟合的预测残差，同样的量。
   - S 所选替换的位移不必存：选了哪一个已经在记录里 [C11]，读完用账本就能算。
   - 评分程序里已有一个只收引用、不改计算的口 [C12]，可以用它。

|要成立的|护住什么|该拒的例子|
|---|---|---|
|C 停下时，F 已封存的几份原样不动；整段重算出的 F 与它们逐字节相同，不同就停|主结果|重算时改一个数，必须停|
|C 重算只用内存里的标签|每颗只读一次|重算时标签源再被叫到，必须拒|
|多存的量取自评分那一刻的数，不由收益反推|记的是真实决策|把投影换成由收益算出的值，验收不过|
|加上这份记录前后，其余各份记录和主表逐字节相同|登记的读数|任一处不同，验收不过|
|这份记录写不成，只记缺，不停，不影响别的|读取|人为报错，主表照常收下|
|它只在私有记录里，合并件和导出里没有|保管边界|合并件里出现，验收不过|

## 三　接标签源：现在写，只用自造文件测

第八节你说这件没有接。要用的东西本机都有：

- Wayformer 首读的真值和标注读法：`T5\cl1315_wf_first\native_provider.py` [C13]，标注文件和它的解码在 `T5\cl1316_wf_main\bound.py` [C14]。
- 场景清单，也就是你问的那一份：241 上 `/mnt/evo/thsxw/womd_eval/formal_v1/stage0/windows.jsonl` [C15]，摘要见 [C16]。
- 场景文件的定位表和标注的摘要在同一份 `RELEASE.json` 里 [C17]，摘要见 [C18]。

写成一个新的来源类，加进放行检查。**你列的几条之外，我补一条最要紧的：坐标系。**

|要成立的|护住什么|该拒的例子|
|---|---|---|
|真值和 MTR 账本在同一个坐标系、同一个单位，第一帧对应 0.1 秒|坐标系错了，误差会很大，那一颗过不了可用性检查，看起来像模型不行，读取白白花掉|朝向转 1 度；时间错一帧；两种都必须被抓住|
|窗名单、次序、本车编号与评测名单一致，一个不少|对不上就整颗作废|换两行的次序|
|三十个未来时刻都有效|同上|少一个有效位|
|标注的物体编号是文字|数字会一个也对不上，而且不报错|编号写成数字|

- 坐标系这一条，用同一份自造的场景文件走两条路：MTR 输入的构建程序，和你的标签源。两边的历史坐标要逐位相同，差多少报多少。
- 三十个未来时刻有效这一条，Wayformer 首读已经证过一次，用它的资格回执作证，不为此开标签。找不到就写“没找到”，告诉我。

## 四　账本搬运：批准，今晚就起

- 07、08 各四本，从 139 搬到 241 的 `/home`。今天中午那里还有 896 GB [C19]，起之前再看一次。
- 用现有的登录方式，不新建钥匙，不问密码。两台之间直接连不上，就走 Lab Drive。
- 可以断点续传，优先级调低。先看一眼 S5 和 NDPNet 演练的速度，明显被拖慢就限速。
- 到货后逐个文件核摘要，与各本自己的清单相符才算收到。139 上的原件不删、不动。
- 核摘要时顺便记下 241 那块盘的读取速度。首读要排多久，差的就是这个数。

## 五　真账本上的免标签预跑

账本到齐、程序定稿以后，在写正式放行件之前做一次：三颗的免标签那一遍，读真的十二本账本，用新的一次性目录，不接任何标签源。

- 护住：代码在真数据上才出的错，不要等负责人签完才发现。
- 该拒的例子：这次运行里任何一步去叫标签源，必须立即停。
- 报总时长、内存峰值、读盘速度、三颗的状态。不报、不外传任何读数。
- 正式读取时这一遍会再跑一次，那是登记的步骤，不省。

## 六　其余各件

|件|答复|
|---|---|
|到 241、139 只读取三个核对摘要|同意|
|`accept` 留不留|两种用法都留。停在“验收说不对”的，只由负责人本人回话；你先把 `CHECK` 文件里是哪一份、哪一条不符报出来|
|06 开过标签后，放行期不管 07、08|由负责人定；转发时没有另写，就照你的建议|
|共用访问日志|由你的会话写，不由程序写。文件是 `T5\cl250_womd_eval_ledger_forward\WOMD_EVAL_TRUTH_ACCESS_LOG.md` [N04]：开始前写一条意图，每颗结束后写一条结果，带程序自己那份访问记录的摘要。日志只加，不改旧行|
|误差半径|不进放行件。三颗的 C 都在，两种分批可以直接比，用不到它。哪一颗丢了 C，交付里写明没有算和原因|
|阳性对照|不进放行件。拟合和评分的 23 个程序文件与 Wayformer 首读的逐字节相同 [N02]，那一套已用全人工数据试过，植入的信号认得出来 [C21]。交付里引用它，不重跑|
|解除科学锁|主线总表起草，负责人签|
|起跑以后谁看|你的会话看。见到 `HOLD`，或查看脚本自己退出码不是 0，都当作有事，马上报。今天 08 C 的看守把非零退出当成“读不到”，晚报了约 50 分钟 [N03]|

还欠一个数：07、08 和 06 的正式账本与证书账本在 S0 上的位移，每颗的平均、中位、最大（三十帧平均距离，毫米）。不用标签，账本到齐后算。

## 七　交付

今晚先起第四节，取三个摘要，数第一节的个数。第二、三节改完，用 60 窗自造数据在 241 上走一遍新写法，再做第五节。最后交一份合并报告和第二版放行草稿，时间你先报。

普通工程问题自己解决，事后记录。碰到真标签、登记读数会变，或拿不准的，停下来问。你自己草稿的核对被退回、只差标注的，补上重核即可，不算停。

```access
READ | pc | T5\cl829_mtr_formal_training_entry
READ | pc | T5\cl1315_wf_first
READ | pc | T5\cl1316_wf_main
READ | pc | T5\cl1315_wf_cursor_r2
READ | pc | T5\cl1328_wf_origin
READ | pc | T5\cl1328_keyan10
READ | pc | T5\cl1313_keyan10
READ | pc | T5\cl436_womd_reader_implementation
READ | pc | T5\cl722_mtr_trial_dispatch
READ | 241 | /mnt/evo/thsxw/womd_eval/formal_v1/stage0/windows.jsonl
READ | 241 | /home/thsxw/cl722_supp06_20261129/eval_history_map
READ | 241 | /home/thsxw/cl436_womd_reader/formal_dev35_evo20/bindings/RELEASE.json
WRITE | pc | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt
WRITE | pc | T5\cl250_womd_eval_ledger_forward\WOMD_EVAL_TRUTH_ACCESS_LOG.md
FORBID | 241 | /mnt/evo/thsxw/womd_probe/raw/causal_labels.tfrecord
FORBID | 241 | /mnt/evo/thsxw/womd_eval/formal_v1/converted
```

```claims
C01 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_parent\DELIVERY_FIRST_READ_PARENT_MTR_20261223.md | 0a77d4b877db5189d150716184c9e606d1c7c34e26da450a4d1336838791f1dd
C02 | line | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\scoring.py | 86 | contains "ES.RP.references"
C03 | line | T5\cl141_timestamp_repo\repo\push_cl858_2026-12-06_mtr_nuplan_v2\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 279 | contains "native-versus-constant-velocity usability"
C04 | line | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\seed_main.py | 258 | contains "sel = None"
C05 | line | T5\cl1341_mtr_first_read_prep\READER39_EXTRACT_20261223.txt | 1 | contains "need(m.has_annotation is (m.selected_ids is not None))"
C06 | line | T5\cl1328_wf_origin\grant28.py | 82 | contains "tol_mm=1e-7,tol_feature=1e-10"
C07 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_parent\records\trial_numbers41.txt | 11 | contains "thresholds 4.6e-11 mm"
C08 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_parent\ref\adapter.py | 191 | contains "cv_pred"
C09 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 99 | contains "cv_pred"
C10 | line | T5\cl_mainline_mechanism_20261223\NOTE_TO_COORDINATOR_DECISION_SCALARS_AND_SPEED_TABLE_20261223.md | 16 | contains "拟合结束时只在内存里"
C11 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_parent\code\staged_r10.py | 192 | contains "S_choice=z.fit.s_choice"
C12 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_parent\code\fit29\cl298_core.py | 438 | contains "_debug.update(BASEB=BASEB"
C13 | sha | T5\cl1315_wf_first\native_provider.py | c9d83fe799d5edce4c574df79462e6fc61a7cfb8e634e3c7cf5c5b4e7be3ce4a
C14 | sha | T5\cl1316_wf_main\bound.py | 75e76779c3403c9154518e1cb7f6a387cc97178392fe9c91d4fe471e146aed3a
C15 | line | T5\cl1314_wf9_parent\site.sh | 11 | contains "/mnt/evo/thsxw/womd_eval/formal_v1/stage0/windows.jsonl"
C16 | line | T5\cl1315_wf_cursor_r2\cursor.py | 15 | contains "968ef87069c6d46ab80eb243a2455bc9d039feb2e36bc44fff555be407f15bac"
C17 | line | T5\cl1316_wf_main\bound.py | 13 | contains "bindings/RELEASE.json"
C18 | line | T5\cl1315_wf_cursor_r2\cursor.py | 14 | contains "6477f2e2a488012f1b903c19820f81a4f8c277b2538e10da66bfc8ec9e607588"
C19 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\11122_10.4.42.241\stdout.txt | 103 | contains "896G"
C21 | line | T5\cl1314_keyan10\SUMMARY_CL1314.md | 11 | contains "植入的 W1 为 68.474235 mm"
C22 | exec | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_parent\code\parent41.py | 09ced09b239b0a464e6a226449bdee326e7590f641ce08b722982e30e4db5f7e
N01 | nocode | 分级说明
N02 | nocode | 统筹用脚本把 cl1328_keyan10\wf\cpu28\wf24\WF21_tree.zip 里的 readers39 与你的 fit29 逐字节比过：23 个相同；analysis_core、items18_k31、main、three 四个不同
N04 | nocode | 共用日志在本机的位置，统筹看过这个文件在；它现有的条目只记输入构建和摘要计算，没有已做的几次首读
N03 | nocode | 科研（11）报的看守迟报，取自它尚未核对的第 8 版草稿
```
