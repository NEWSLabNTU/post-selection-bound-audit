# MTR nuPlan 07（20261007）开发集：核对补完，两份生产账已出

Tier 2 - 错了会白占 118 GPU1 一两天；账本不读标签，能续跑，改了再跑一遍即可 [N01]。
Action: none

写于 2026-12-24 02:24。取代同一天生成、没有交付过的第一版 `REPORT_MTR_NUPLAN07_LEDGERS_118_20261224.md`。执行会话：Claude Code。服务器命令都经 `run118.py` 发出 [C01]。依据派发 [C02] 和负责人授权原话存档 [C03]。

## 结论

1. 07 的正式账和证书账都已跑完：各 2,915 个窗、2,563,170 个动作，缺 0，整份回读问题 0 [C40][C41][C42][C43]。没有读标签，没有评分 [C54]。
2. 四组超过 0.1 mm 的差异都查明了：单精度舍入，经地图折线选取放大。K7、K6b、K5、K6a 各自五条判据全过 [C10][C20]。
3. K1、K8 通过 [C22]。K5、K6、K7 按原来的 1 mm 界限照旧记“没过”，界限没有放宽 [C23]。
4. 全部 2,563,170 个动作里，正式账对证书账，首选 07 和 06 各换了 3 个。首选差超过 0.1 mm / 1 mm 的动作：07 有 152 / 13 个，06 有 128 / 15 个。保留六条：07 有 612 / 115 个，06 有 694 / 112 个。最大差：首选 07 是 965.4 mm、06 是 935.8 mm，都是换成了另一条候选；首选没换的，最大 8.789 mm 和 7.163 mm；保留六条最大 33.389 mm 和 27.280 mm [C80][C81]。
5. 07 换首选的 3 个动作里，2 个是概率几乎并列；另 1 个是真的变了：从正式账到证书账，原来的首选轨迹自己动了 33.4 mm，概率从 0.241 变成 0.118 [C84]。没有对它单独做双精度查因，原因没有证实 [N06]。06 换首选的 3 个都是几乎并列 [C85]。
6. 08 的整套文件已备好，等第 40 轮检查点和它自己的放行件；这次没有为 08 上服务器 [C60][N02]。

现在可以拿这两份账去申请评分。评分不在本次授权内 [C03]。

**请负责人定一件事：** 07 那个真的换了首选的动作，要不要单独做双精度查因。我建议不查，在评分申请里写明就行：它是 256 万个动作里的 1 个，放大的机制已在核对组里查明 [N06]。要查的话，得在 GPU1 上另跑一次，也要新的放行 [N06]。

## 第 0 步

派发摘要与给定值一致 [C02]，旁边的 CLAIMS 文件最后一行是 `RESULT: PASS` [C04]。没有发现与派发理由矛盾的文件或状态 [N02]。

## K7 查因

原因查明：单精度舍入，经地图折线选取放大（五条判据全过）[C10][C11]。对照：实现差异没有排除；原因只是舍入时，也有可能出现这种读数 [N03]。只换注意力函数、仍用单精度时，11 个超线窗里有 8 个再次超过 0.1 mm；71 个受检窗里有 4 个的折线选择变了 [C12][C13]。

措辞更正：r3 打印的 CONTROL 行里 “also expected” 说重了，以上面的“也有可能出现”为准 [C14]。原始输出没有改。

- 受检 71 个窗，列入查因 11 个 [C12]。其中 1 个超过 1 mm，折线选择变了 [C15]；10 个在 0.1 mm 以上而折线选择没变，最大 0.1952 mm [C16]。
- r3 只发过一次，绑定的是 `records\draft4` 里的存档 [C17][C18]。

## 其余核对

第 1、2、4 项用两进程补跑，退出码都是 0 [C21]。第 3、5、6、7 项按摘要沿用，没有重跑 [N04]。

|对照|超 0.1 mm / 超 1 mm 的动作（共 18,832）|单精度 → 双精度最大差（mm）|折线选择变了的动作：单精度 → 双精度|五条判据|
|---|---|---|---|---|
|K6b 正式对证书 [C24][C27][C73]|1,020 / 21|23.2701 → 2.46e-10|97 → 0|全过|
|K5 换批内次序 [C25][C28][C74]|1 / 1|4.2405 → 1.11e-10|1 → 0|全过|
|K6a 批 128 对 64 [C26][C29][C75]|47 / 16|12.3162 → 1.74e-10|43 → 0|全过|

超过 1 mm 的动作，折线选择全都变了 [C76][C77][C78]。首选和保留轨迹的编号没有一个改变 [C24][C25][C26]。

**评分前值得知道：**

- K6b 超过 0.1 mm 的动作，07 有 1,020 个 [C24]，06 是 43 个 [C30]。07 的这些落在 9 个窗里，其中一个窗占 983 个 [C35]；975 个在 0.1 到 0.2 mm 之间 [C31]。
- 差异不全在保留轨迹之外，两颗都是这样：

|对照（各 18,832 个动作）|种子|首选差超 0.1 mm / 1 mm|首选最大差（mm）|保留六条差超 0.1 mm / 1 mm|保留六条最大差（mm）|
|---|---|---|---|---|---|
|K6b 正式对证书|07 [C35]|2 / 0|0.422|5 / 0|0.729|
|K6b 正式对证书|06 [C36]|3 / 0|0.588|13 / 4|2.001|
|K5 换批内次序|07 [C37]|0 / 0|0.031|1 / 1|1.182|
|K5 换批内次序|06 [C68]|0 / 0|0.031|0 / 0|0.038|
|K6a 批 128 对 64|07 [C38]|3 / 0|0.423|4 / 0|0.731|
|K6a 批 128 对 64|06 [C69]|2 / 0|0.584|11 / 2|2.001|

**作废：** 12-23 凌晨我在对话里报过的一组 07 保留轨迹差作废，以上表为准 [N05]。

|对照|作废的数：保留轨迹差超 0.1 mm 的个数 / 其中首选 / 最大差|
|---|---|
|K6b [C31]|至少 2 / 1 / 0.259 mm|
|K5 [C32]|至少 1 / 0 / 1.182 mm|
|K6a [C33]|至少 2 / 2 / 0.295 mm|

原因：当时用的分布程序每个动作只列差最大的 8 条查询，排在后面的保留轨迹漏了，所以个数和最大差都偏小；K5 那一行碰巧没有漏 [N05]。五条判据用的是全部 64 条轨迹，结论不受影响 [N05]。

## 全部 2,563,170 个动作：正式账对证书账（不读标签）

07 和 06 用同一支程序、同一格式 [C66]：

|正式账对证书账，各 2,563,170 个动作|07 [C80]|06 [C81]|
|---|---:|---:|
|首选换了的动作|3|3|
|　换了的动作里，正式账前两名概率差最大|0.058|3.4e-06|
|首选差超过 0.1 mm 的动作|152|128|
|首选差超过 1 mm 的动作|13|15|
|首选最大差（mm）|965.425|935.824|
|　其中首选没换的：超过 0.1 mm|149|125|
|　其中首选没换的：超过 1 mm|10|12|
|　其中首选没换的：最大差（mm）|8.789|7.163|
|保留六条的名单变了的动作|7|7|
|保留六条差超过 0.1 mm 的动作|612|694|
|保留六条差超过 1 mm 的动作|115|112|
|保留六条最大差（mm）|33.389|27.280|
|全部 64 条差超过 0.1 mm 的动作|13,668|10,080|
|全部 64 条差超过 1 mm 的动作|2,475|2,127|
|全部 64 条最大差（mm）|181.457|355.150|
|任一条轨迹的概率最大差|0.12|0.012|

换了首选的 6 个动作（明细程序只读首选差超过 0.1 mm 的窗，个数和上表一致 [C83][C85]）：

|种子|窗号前 8 位 / 动作行号|前两名概率差（正式账）|首选差（mm）|这两条候选自己动了（mm，取大）|
|---|---|---:|---:|---:|
|07 [C84]|`878e6a20` / 2917|0.058|965.4|33.4|
|07 [C83]|`eb92779e` / 763|3.0e-08|772.5|0.0210|
|07 [C83]|`ff32d9b4` / 867|1.7e-06|65.7|0.0002|
|06 [C85]|`41030099` / 955|1.5e-07|935.8|0.0153|
|06 [C85]|`ca4ccac6` / 205|7.2e-07|678.3|0.0114|
|06 [C85]|`0759e6e3` / 10|3.4e-06|13.7|0.0003|

- 换了首选时，“首选差”是两条不同候选之间的距离，不是同一条轨迹动了这么多 [N10]。
- 窗 `878e6a20` 那个动作不是并列。核对组里超过 1 mm 的动作，折线选择全都变了 [C76][C77][C78]，它很可能也是这样；这是推断 [N06]。
- 全量比较里超过 1 mm 的动作，没有逐个查因，两颗都是 [N06]。
- 差：两份账各取自己的首选，或按编号对上的保留轨迹，在 30 个计分帧上取最大的平面距离 [N10]。
- 06 的查因报告写过“全量的差异要等两份账本出来再数” [C39]，之后没有数过。上表 06 那一列就是补上的这张表；那份报告本身不改 [N10]。
- 程序由 06 的比较程序和首选差程序 [C64][C65]，加上保留六条一栏组成 [C66]。两份全量比较的退出码都是 0 [C82]。程序先在两颗的 K6b、K5、K6a 六组核对账上跑过，个数和已有结果全部一致 [C67][C70]。换首选的明细是我自己加的，没有人要求；程序是 [C86]，只读两颗已有的账，只用 CPU，发过一次 [C87]。
- 06 的比较只读它已有的两份账，读之前核过摘要，只用 CPU，排在 07 的证书账、回读和比较全部结束之后才跑 [C71]。

## 两份生产账

|账|起止（服务器时间）|退出码|窗 / 动作 / 缺|回读|
|---|---|---|---|---|
|正式 [C40][C42][C44]|12-22 22:29:08 → 12-23 01:59:48|0|2,915 / 2,563,170 / 0|通过，问题 0|
|证书 [C41][C43][C45]|12-23 01:59:48 → 12-24 01:12:46|0|2,915 / 2,563,170 / 0|通过，问题 0|

- 主进程 245677，回读进程 245678 [C46][C79]。显存够，没有等卡，也没有因失败续跑 [C44][C45]。
- 全程平均：正式账每秒 203 个动作，证书账每秒 31 个 [C40][C41]。06 当时是空卡，07 是共用卡 [N01]。

## 验收

|条|结果|必须不过的例|
|---|---|---|
|M1 五条判据在 07 自己的数据上成立 [C50]|13 / 13|`weights`、`leak`、`residual` 都被拒|
|M2 生产作业和核对作业只差允许的字段 [C51]|6 / 6|批大小改成 64，被拒|
|M3 两份账的窗数、动作数和回读 [C52]|2 / 2|少一窗，被拒|
|M4 没有标签路径，`labels_read` 全是 false [C53][C54]|83 / 83|出现标签路径，被拒|

M4 查的是这次发出的作业、启动脚本和传回的记录，不是系统层面的读文件日志 [N05]。验收计划和脚本的摘要在发送核对之前记下 [C55]。

## 程序改动

派发限定四处：作业组与种子、程序换成 07 版、查卡改成可用显存够、环境变量里的种子 [C02]。差异清单四份，都在 `s07_r1` 里 [C56][C57][C58][C59]。

超出这四处的有一处，请过目：等显存的间隔从 120 秒改成 60 秒，次数从 720 改成 1440，总时长不变 [C57]。派发要求每分钟看一次 [C02]。核对链的重试也照此改成每分钟一次、最多一天 [C56]。

## 自己处理的工程问题

- 本机替身测试的桩程序有引号错误，改了再跑，旧版保留 [N07]。
- 08 生成器前两版各有一处错：一版拒绝了评估配置，一版把作业次序排反。第三版用 07 的数值重新生成，与已发文件逐字节相同 [N07]。
- 等 K6a 的本机等待到 100 分钟上限先返回，换新记录名接着等；服务器上的诊断没有中断 [N07]。
- 12-23 本机每 90 分钟一次的读数循环在 13:46 那次之后中断，18:14 发现，换新记录名重挂；服务器上的账没有受影响 [C48][N07]。
- 我在对话里报过两次偏早的完成时间，原因是直接套用了 06 空卡的用时 [N07]。

## 08 的准备

生成器、测试和步骤都在 `kit`，步骤见 `STEPS_SEED08.md` [C60]。用占位检查点试生成一套，替身测试 26 / 26 [C61]。用 07 的数值跑同一测试也是 26 / 26 [C62]。08 和 07 相比，有两处写法不同：七项核对一次跑全，原始输入那一项由三进程改成两进程 [C60]。

## 前提文件节

底单由共用扫描脚本从本会话记录生成 [C72]。下面是前提行；底单里其余的行是背景或工具 [N08]。

|前提文件|如果它不同，哪条不成立|
|---|---|
|`k7cause07_wait_r3_01.txt` [C10]|结论 2 的 K7 部分|
|`s07_checks_wait_02.txt` [C20]|结论 2 的其余三组，结论 3|
|`s07_all_watch_09.txt` [C41][C80][C81]|结论 1、4|
|`s07_s06_detail_top1_01.txt` [C83][C85]|结论 5|
|`START_PROD_S07.sh` [C47]|两份账用的是派发放行的作业|
|`judge07.py` [C34]、`check_m.py` [C55]|结论 3 和验收表|

应有却不存在的文件：无 [N08]。服务器读数的时刻写在各记录首行 [N08]。

## 破坏性命令扫描

扫描输出原样放在 `SCAN_s07_02.txt` [C72]。真正的删除有一次：删掉本机上我自己造的临时文件 `wait_checks_s07.sh.tmp`。没有移动文件，没有终止进程，没有删服务器上的任何东西；其余标出的是写自己的新文件、丢弃错误输出，以及检查脚本里出现的命令名。 [N09]

## 文件

```
T5\cl1332_mtr_nuplan_118\exec\s07_r1\SUMS.txt  9ce732f4a77cd7e88e5cb71cdce7412af1d77a6eb2a1876e7ce36217a9fa2662
T5\cl1332_mtr_nuplan_118\exec\s07_r1\start\START_CHECKS_S07.sh  5b4aaa92f4e71ed5372f8c08574a07c6cb38ff8c166d5b0b92af7ad8504e1629
T5\cl1332_mtr_nuplan_118\exec\s07_r1\start\START_PROD_S07.sh  b18328bc2761e65f540808e9c827f5069ec402b6ea6bbc4d53b6b7b794e646a4
T5\cl1332_mtr_nuplan_118\exec\compare_s07\START_FULL_COMPARE_S07_r2.sh  e55ae74076312ad17ecf134a11c11143155f4b61da224358d163065c7dfc1004
T5\cl1332_mtr_nuplan_118\exec\compare_s06\START_FULL_COMPARE_S06.sh  cea1be49db4a2480b2f85a1fe6a18ee5c158f6e3c3633205d7220a42fcbab83c
T5\cl1332_mtr_nuplan_118\exec\compare_s07\full_compare_r2.py  0e9b8e4b93d6f7694f2b54e40f37d25f9a540b6db6815934117244c128c6913b
T5\cl1332_mtr_nuplan_118\exec\kit\check_m.py  4d0ac94b9c326847e7afd9d2fd9b409be400b8de36db706a674f9da2741d9cd6
T5\cl1332_mtr_nuplan_118\exec\kit\STEPS_SEED08.md  ffcdcfa5094021c5d839112203060032587d2f57ef7df438edd75825fea1ed1f
T5\cl1332_mtr_nuplan_118\exec\ACCEPTANCE_PLAN_S07.md  f9072191a579afcb8df808950708fee844cb9543cb5fe2ec4ecfba3824a966d2
T5\cl1332_mtr_nuplan_118\exec\records\PRE_RUN_SHA_s07.txt  ee48a58c57b7e3280627bbd384fc8c0454343d98c737e49ce52a802054b35da8
T5\cl1332_mtr_nuplan_118\exec\records\CHECK_M1_s07.txt  1ee388fb64f70966d3c33f5f0c3f14385b804efddd4c47263c5f1139eaeb90e7
T5\cl1332_mtr_nuplan_118\exec\records\CHECK_M2_s07.txt  c6883678c1702e34e302b7340e4a9e05b7a3d3e3e7fac36f6751d77b6768aff7
T5\cl1332_mtr_nuplan_118\exec\records\CHECK_M3_s07.txt  26efd49f9d6d9d24249182d956fa913a30151d26f3c2e02330d3876db76c81bc
T5\cl1332_mtr_nuplan_118\exec\records\CHECK_M4_s07_02.txt  4fd464885c84359ae8e1da40df1498a0cded9c290416585576a364053338b4e1
T5\cl1332_mtr_nuplan_118\exec\records\JUDGE07_s07_wait_02.txt  cc5bbc2736445b82e8434294e4773d77b7bd092bed61b394c511a01b1239521b
T5\cl1332_mtr_nuplan_118\exec\s07_r1\DIFF_chain_checks_s07.sh.txt  36ecb11ff5826dd698a0161e1ca116faee4677aec0f7cb68839907a1cf35d360
T5\cl1332_mtr_nuplan_118\exec\s07_r1\DIFF_chain_prod_s07.sh.txt  519f00bce3e932e263e709de8772e85dd67df6b1efe44273825608e3e987b280
T5\cl1332_mtr_nuplan_118\exec\s07_r1\DIFF_diag_float64_s07.py.txt  c0ad1ed2c355dbb42e4cd426c5e6f0972b2d2582d96bef01930aeeb1ed580cc1
T5\cl1332_mtr_nuplan_118\exec\s07_r1\DIFF_diag_map_selection_s07.py.txt  90e1e3c74f08021dd7de034a9b0e540096ea587877dba8237984496f13545f1f
T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\k7cause07_wait_r3_01.txt  8e8d97762d5362e6187bf87dcfbe0040e0896369835e20d5911fecde3a2168f9
T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\s07_checks_wait_02.txt  465943cd853a0abc591c2ec62ed077480ef16294d7e3c38bc496dd6fb895e89a
T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\s07_profiles_read_03.txt  bfa30feb6254e61841a06dae1d69e25d9ee417ccb6372fae48bfae13f0e150ef
T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\s07_prod_start_01.txt  05661bf04aea573d1bce464581319766ed30a8fd5a6fb731825f39f123c743a6
T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\s07_full_compare_start_01.txt  c08df379b865a5393be44fe13ba5ede99237e707bc9e19e743f2e2586adfcbc7
T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\s06_full_compare_start_01.txt  7ddeac73bdd40db978b6e438536c779c401a4d0b07ea820f0c3327083cb173cc
T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\s07_all_watch_09.txt  1af2e3255dd9c5a13d5007421e597da16b0575f9e196c05d62c0df439fbe4e97
T5\cl1332_mtr_nuplan_118\exec\detail_top1\detail_top1.py  b760d1e67768923b4d0bc22bd9ef03d6646b1c17d0ab3e6a7984d0fb40cc098b
T5\cl1332_mtr_nuplan_118\exec\detail_top1\START_DETAIL_TOP1.sh  50887f2b453121b1d205024cd9c0115460bb025f6b95c47f2df2d66fdd24487c
T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\s07_s06_detail_top1_01.txt  bd80e0dc6910528bc235fda1d3705de1583515efae73ce539102f5ba50a93f0f
T5\cl1332_mtr_nuplan_118\exec\records\SCAN_s07_02.txt  4c18e4c6cf077391736931e044f1d3b207b8c363f9afc9d2cc25d2996c960acc
```

```claims
C01 | exec | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\tools\run118.py | 93539e52c6ca30c27ad929c420a6a795622567e7ae5ccc0c633a513a4d710bf6
C02 | sha | T5\cl1332_mtr_nuplan_118\DISPATCH_MTR_NUPLAN_118_20261222.md | ed96ae0291a6681f58e78781a91dbd07da1d7a81389f86472d855b480113ede4
C03 | ruling | T5\cl1332_mtr_nuplan_118\exec\OWNER_MT118_01.txt | 8 | contains "不读标签，不评分"
C04 | output | T5\cl1332_mtr_nuplan_118\CLAIMS_DISPATCH_MTR_NUPLAN_118_20261222.txt | regex ^RESULT: PASS$ | exactly 1
C10 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\k7cause07_wait_r3_01.txt | regex ^PASS F[1-5]$ | exactly 5
C11 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\k7cause07_wait_r3_01.txt | 67 | contains "VERDICT cause established: single-precision rounding, amplified by map selection"
C12 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\k7cause07_wait_r3_01.txt | 62 | contains "FACT windows tested 71, listed 11"
C13 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\k7cause07_wait_r3_01.txt | 65 | contains "FACT control: 8 of 11 listed windows above 0.1 mm again, 0 other windows above 0.1 mm, map selection changed by the functions alone in 4 windows"
C14 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\k7cause07_wait_r3_01.txt | 68 | contains "CONTROL implementation not ruled out, a reading also expected when only the rounding differs"
C15 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\k7cause07_wait_r3_01.txt | 63 | contains "FACT single precision: 1 windows above 1 mm, 1 of them with a changed map selection"
C16 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\k7cause07_wait_r3_01.txt | 64 | contains "FACT single precision: 10 windows above 0.1 mm without a changed map selection, largest 0.1952 mm"
C17 | sha | T5\cl829_mtr_formal_training_entry\exec\k7_s07_cause_release_20261222\records\draft4\launch_k7cause07_r3.sh | 1064e2af5667bdf5aa12f802fdfd5b66e269e9c211b9073f091fbff1f319874c
C18 | sha | T5\cl829_mtr_formal_training_entry\exec\k7_s07_cause_release_20261222\records\draft4\run_cause07.py | 33566b481dc89d0f46f2d9a415cc4e8a54eb57ea2cfbb6f2b053036628a8ad74
C20 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\s07_checks_wait_02.txt | regex ^PASS F[1-5]  | exactly 15
C21 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\s07_checks_wait_02.txt | regex ^\S+ end gpu1_.*_s07 rc 0$ | exactly 3
C22 | output | T5\cl1332_mtr_nuplan_118\exec\records\JUDGE07_s07_wait_02.txt | regex ^PASS K[18]  | exactly 2
C23 | output | T5\cl1332_mtr_nuplan_118\exec\records\JUDGE07_s07_wait_02.txt | regex ^FAIL K[567] .*within 1 mm$ | exactly 3
C24 | line | T5\cl1332_mtr_nuplan_118\exec\records\JUDGE07_s07_wait_02.txt | 15 | contains "top1 0 keptset 0 >0.1mm 1020 >1mm 21"
C25 | line | T5\cl1332_mtr_nuplan_118\exec\records\JUDGE07_s07_wait_02.txt | 13 | contains "top1 0 keptset 0 >0.1mm 1 >1mm 1"
C26 | line | T5\cl1332_mtr_nuplan_118\exec\records\JUDGE07_s07_wait_02.txt | 14 | contains "top1 0 keptset 0 >0.1mm 47 >1mm 16"
C27 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\s07_checks_wait_02.txt | 51 | contains "FACT largest gap between the packings, mm: single 23.2701 double 2.46e-10"
C28 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\s07_checks_wait_02.txt | 72 | contains "FACT largest gap between the packings, mm: single 4.2405 double 1.11e-10"
C29 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\s07_checks_wait_02.txt | 93 | contains "FACT largest gap between the packings, mm: single 12.3162 double 1.74e-10"
C73 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\s07_checks_wait_02.txt | 52 | contains "FACT changed selections: single 97 actions, double 0 actions"
C74 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\s07_checks_wait_02.txt | 73 | contains "FACT changed selections: single 1 actions, double 0 actions"
C75 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\s07_checks_wait_02.txt | 94 | contains "FACT changed selections: single 43 actions, double 0 actions"
C76 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\s07_checks_wait_02.txt | 53 | contains "FACT above 1 mm in single: 21, of these with a changed selection 21"
C77 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\s07_checks_wait_02.txt | 74 | contains "FACT above 1 mm in single: 1, of these with a changed selection 1"
C78 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\s07_checks_wait_02.txt | 95 | contains "FACT above 1 mm in single: 16, of these with a changed selection 16"
C30 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\records\judge_checks_final_01.txt | regex ^PAIR K6b .*>0\.1mm 43 >1mm 22$ | exactly 1
C31 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\s07_profiles_read_03.txt | 7 | contains ""kept_above": 2, "kept_max_mm": 0.25939996874667565"
C32 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\s07_profiles_read_03.txt | 8 | contains ""kept_above": 1, "kept_max_mm": 1.1818793173358957"
C33 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\s07_profiles_read_03.txt | 9 | contains ""kept_above": 2, "kept_max_mm": 0.2954088216463421"
C34 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_nuplan_pc_20261222\s07\prod_r1\tools\judge07.py | c0620b9be9a33968ce01684b90b6f9a99a4bd0995774dc55d034d8b48cdba889
C35 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\s07_full_compare_start_01.txt | 21 | contains ""labels_read": false, "name": "K6b""
C37 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\s07_full_compare_start_01.txt | 23 | contains ""labels_read": false, "name": "K5""
C38 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\s07_full_compare_start_01.txt | 25 | contains ""labels_read": false, "name": "K6a""
C36 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\s06_full_compare_start_01.txt | 24 | contains ""labels_read": false, "name": "K6b""
C68 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\s06_full_compare_start_01.txt | 26 | contains ""labels_read": false, "name": "K5""
C69 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\s06_full_compare_start_01.txt | 28 | contains ""labels_read": false, "name": "K6a""
C39 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212\REPORT_CL1017_21_PACKING_CAUSE_20261212.md | 32 | contains "全量的差异要等两份账本出来再数"
C40 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\s07_all_watch_09.txt | 19 | contains ""job": "prod_formal_s07""
C41 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\s07_all_watch_09.txt | 27 | contains ""job": "prod_certificate_s07""
C42 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\s07_all_watch_09.txt | regex ^READBACK PASS .*"n_problems": 0.*"packing": "formal".*"windows": 2915 | exactly 1
C43 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\s07_all_watch_09.txt | regex ^READBACK PASS .*"n_problems": 0.*"packing": "certificate".*"windows": 2915 | exactly 1
C44 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\s07_all_watch_09.txt | 12 | contains "end prod_formal_s07 rc 0"
C45 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\s07_all_watch_09.txt | 14 | contains "end prod_certificate_s07 rc 0"
C46 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\s07_prod_start_01.txt | 12 | contains "CHAIN_PID 245677"
C79 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\s07_prod_start_01.txt | 13 | contains "READBACK_PID 245678"
C47 | sha | T5\cl1332_mtr_nuplan_118\exec\s07_r1\start\START_PROD_S07.sh | b18328bc2761e65f540808e9c827f5069ec402b6ea6bbc4d53b6b7b794e646a4
C48 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\s07_prod_watch_06.txt | 36 | contains "PC_END 2026-12-23T13:46"
C50 | output | T5\cl1332_mtr_nuplan_118\exec\records\CHECK_M1_s07.txt | regex ^ALL_HOLD 13 of 13 | exactly 1
C51 | output | T5\cl1332_mtr_nuplan_118\exec\records\CHECK_M2_s07.txt | regex ^ALL_HOLD 6 of 6 | exactly 1
C52 | output | T5\cl1332_mtr_nuplan_118\exec\records\CHECK_M3_s07.txt | regex ^ALL_HOLD 2 of 2 | exactly 1
C53 | output | T5\cl1332_mtr_nuplan_118\exec\records\CHECK_M4_s07_02.txt | regex ^ALL_HOLD 83 of 83 | exactly 1
C54 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\s07_all_watch_09.txt | regex "labels_read": true | exactly 0
C55 | sha | T5\cl1332_mtr_nuplan_118\exec\records\PRE_RUN_SHA_s07.txt | ee48a58c57b7e3280627bbd384fc8c0454343d98c737e49ce52a802054b35da8
C56 | sha | T5\cl1332_mtr_nuplan_118\exec\s07_r1\DIFF_chain_checks_s07.sh.txt | 36ecb11ff5826dd698a0161e1ca116faee4677aec0f7cb68839907a1cf35d360
C57 | sha | T5\cl1332_mtr_nuplan_118\exec\s07_r1\DIFF_chain_prod_s07.sh.txt | 519f00bce3e932e263e709de8772e85dd67df6b1efe44273825608e3e987b280
C58 | sha | T5\cl1332_mtr_nuplan_118\exec\s07_r1\DIFF_diag_float64_s07.py.txt | c0ad1ed2c355dbb42e4cd426c5e6f0972b2d2582d96bef01930aeeb1ed580cc1
C59 | sha | T5\cl1332_mtr_nuplan_118\exec\s07_r1\DIFF_diag_map_selection_s07.py.txt | 90e1e3c74f08021dd7de034a9b0e540096ea587877dba8237984496f13545f1f
C60 | sha | T5\cl1332_mtr_nuplan_118\exec\kit\STEPS_SEED08.md | ffcdcfa5094021c5d839112203060032587d2f57ef7df438edd75825fea1ed1f
C61 | sha | T5\cl1332_mtr_nuplan_118\exec\records\TEST_SET_s08_placeholder_01.txt | b9878dc852d141ffd92490d4ffae5e961ce47c1b0911841f2c3b7b3c828d143a
C62 | sha | T5\cl1332_mtr_nuplan_118\exec\records\TEST_SET_s07_r1_03_with_r4.txt | 03850c55f9656ebf5ec1c400ea55c7bee8111aba619a8363dea780134f71ad51
C64 | sha | T5\cl1332_mtr_nuplan_118\exec\compare_s07\compare_ledgers.py | 8d20eafa65ae0f46eaa4f262df420dcb50429e61ab47493ac48dcec598538a0d
C65 | sha | T5\cl1332_mtr_nuplan_118\exec\compare_s07\top1_gap.py | f08e0d197af12bcc7c15649537c78da030792837e617a65798ae0cde5e08fff8
C66 | sha | T5\cl1332_mtr_nuplan_118\exec\compare_s07\full_compare_r2.py | 0e9b8e4b93d6f7694f2b54e40f37d25f9a540b6db6815934117244c128c6913b
C67 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\s07_full_compare_start_01.txt | regex ^NAMED_VALUES 7 of 7 hold | exactly 3
C70 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\s06_full_compare_start_01.txt | regex ^NAMED_VALUES 7 of 7 hold | exactly 3
C71 | sha | T5\cl1332_mtr_nuplan_118\exec\compare_s06\START_FULL_COMPARE_S06.sh | cea1be49db4a2480b2f85a1fe6a18ee5c158f6e3c3633205d7220a42fcbab83c
C72 | sha | T5\cl1332_mtr_nuplan_118\exec\records\SCAN_s07_02.txt | 4c18e4c6cf077391736931e044f1d3b207b8c363f9afc9d2cc25d2996c960acc
C80 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\s07_all_watch_09.txt | 47 | contains ""labels_read": false, "name": "formal_vs_certificate_s07""
C81 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\s07_all_watch_09.txt | 61 | contains ""labels_read": false, "name": "formal_vs_certificate_s06""
C82 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\s07_all_watch_09.txt | regex  FULL_EXIT 0$ | exactly 2
C83 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\s07_s06_detail_top1_01.txt | 32 | contains "DETAIL formal_vs_certificate_s07 AGREES_WITH_FULL"
C84 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\s07_s06_detail_top1_01.txt | 18 | contains ""window": "878e6a207fb5cddfcbf35a1a89c0565abb63c8f3bc1250200c9f6be06fa6f383""
C85 | line | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\s07_s06_detail_top1_01.txt | 53 | contains "DETAIL formal_vs_certificate_s06 AGREES_WITH_FULL"
C86 | sha | T5\cl1332_mtr_nuplan_118\exec\detail_top1\detail_top1.py | b760d1e67768923b4d0bc22bd9ef03d6646b1c17d0ab3e6a7984d0fb40cc098b
C87 | sha | T5\cl1332_mtr_nuplan_118\exec\detail_top1\START_DETAIL_TOP1.sh | 50887f2b453121b1d205024cd9c0115460bb025f6b95c47f2df2d66fdd24487c
N01 | nocode | 分级说明和共用卡状况的转述
N02 | nocode | 本次没有做的事和第 0 步的结果，由我逐条核过派发后写下
N03 | nocode | 负责人给定的措辞，来源是本会话 12-22 的消息，存在 NOTES_REPORT_K7_WORDING.md
N04 | nocode | 派发规定的沿用范围
N05 | nocode | 作废的范围、原因和 M4 查验范围的说明
N06 | nocode | 说明哪些动作没有查过原因；推断和已证实分开写
N07 | nocode | 执行过程的记述
N08 | nocode | 底单各行的分类由我判断
N09 | nocode | 对扫描输出的归类说明
N10 | nocode | 量的定义和报告之间的关系
```
