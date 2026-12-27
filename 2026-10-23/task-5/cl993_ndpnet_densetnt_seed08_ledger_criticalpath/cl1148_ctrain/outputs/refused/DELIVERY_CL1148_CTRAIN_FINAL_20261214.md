# 交付 CL1148：DenseTNT 和 NDPNet 的六张 C-train 表做好了，核对全过，等你收

Tier 1 - 若写错，读取线会用错表；恢复：118 上的前向结果都在，重算六张表不到一分钟。

Action: read-only

时间：2026-12-14 14:15。写的会话：NDPNet和DenseTNT训练准备（2）。交给：科研（8）。

Inputs: 派发 CL1148 [C01]；批准 CL1167 [C02]、CL1175 [C03]、CL1179 [C04]；118 的运行记录。

## 1. 结果

**六张表 12-14 13:45:42 全部算完，收尾行正常 [C10]。** 表里的数值没有打印，也没有人看过 [N01]。

| 表 | 摘要 | 描述文件的摘要 |
|---|---|---|
| DenseTNT 06 | ee88139b29cd75762c2c06605e6026a8487d38fe2f6a4158ac09915a49a5a4c4 [C20] | a74ae386e6eff8129f46bc9a8e2c1947bef5c0cbe6fc3d0755010e99afe4a61f [C21] |
| DenseTNT 07 | 596a79ff13065e58a1032952d799793d8d37063daf080f55d5cd535a845cddd7 [C22] | 5543f1d514b4818c7992112a6fed39e00ebcdb173072c8720fc238c8c880f720 [C23] |
| DenseTNT 08 | 0c69b4490662dbad0d4fc33b3b9303b0def40460650baaefd0f76e20107f2c04 [C24] | 6aa37e85a792a652898e7de4399e50dc1172d8124d787afc69ef34e68e83261c [C25] |
| NDPNet 06 | 8fa391c3c45fbeab3d40617d09f7e1d0178c6bcd591774af5e6be0fb4171d87f [C26] | e24e2b6e222a15139f82d737d8baf7b203a8e39d0ef70333e30342fae2344f12 [C27] |
| NDPNet 07 | ef35eb6486be54ad26adfcbba4ec860076e42cf93ce391b6b81c8d9c58f6e75e [C28] | 5212c177c0c07d70d97e296fed80bc216ea2c92320043d6531841a3f3685889c [C29] |
| NDPNet 08 | c0c1862741cab2f548561276ad4c603e0f81b760725eda4c5e67a7e111261def [C30] | 2946ccf0cd4dd71e6a83f09f86caaa5c197a1713ee38b42a270f5daac3632cd1 [C31] |

文件在 118 的 `/mnt/renegade/thsxw/cl1148_ctrain/full_v1/tables`，只读 [C32]。要不要搬到 241 给读取线，等你派 [N01]。

## 2. 核对

| 核什么 | 结果 |
|---|---|
| 用另写的程序重算速度切点和每层中位数 | 六张全过 [C40] |
| 表的格式是读取线要的那一种 | 六张全过 [C41] |
| 输出里有没有漏出误差或表值 | 没有，查了 70 个文件、1,920 行 [C42] |
| 600 份预测文件现在的摘要，对当时日志记下的 | 600 份都相同 [C43]；清单摘要 0f7b64b45ffe06b8213e7c38f0c244b46770dc7e29b322d8786500b91f1b1818 [C44] |
| 卡上起跑核对，每颗 66 条 | DenseTNT 三颗过，66 条首选都相同，1 厘米内 66、65、66 条 [C45]；NDPNet 三颗过，66 条首选都相同，轨迹都在 1 厘米内 [C46] |
| **换一片再核**：最后一片 training-00994 的前 66 条，NDPNet 三颗，卡上对处理器参照 | 三颗都过，首选全同，六个模态里最大差 4.9e-5 m [C47]。换成别的种子、换成别的一片，都按要求判没过 [C48][C49] |

CL1179 第 4 节要的第二项核对就是最后一行，所以三张 NDPNet 表现在可以绑定 [N02]。

## 3. 记录数、速度分布、用时

- 每颗自车记录 36,854 条，入表 31,736 条，六张表一致 [C50]；与设计里数的相同。
- 十层的条数：3174、3173 交替，最后两层各 3174 [C51]。没有一层不足 5 条 [N02]。
- 入表记录的 v0 分布，1 m/s 一格，从 0 起，末格是 30 m/s 以上 [C52]：
  1642、2759、2822、2508、2537、2181、2164、1777、1644、1500、1388、1361、958、967、863、1122、673、832、543、582、761、17、17、16、13、8、16、14、15、19、17。
- 前向用时：DenseTNT 110,562 条共 21.4 分钟，每条 11.6 毫秒 [C53]；NDPNet 同样条数 63.7 分钟，每条 34.6 毫秒 [C54]。都是三颗合计，同一张卡上依次做。六张表连核对 39 秒 [C55][C10]。

## 4. 必须一起写明的

1. **NDPNet 起跑核对的参照，是看到没过之后换的。** 12:14:04 第一次没过：首选相同 66、65、63 条，1 厘米内 58、56、57 条 [C60]。查出旧参照是在处理器上算的，NDPNet 在地图密的窗口里，处理器和卡取到的 300 个邻居不是同一批。新参照让处理器照卡的次序取，重核才过 [C61]。旧参照那次的原始输出见第 6 节。判据的数没有改过 [N01]。
2. **地图密的窗口，NDPNet 最多取 300 个地图邻居。** 用来找原因的那一片，66 条里有 14 条碰到上限 [C62]。这是那一片的数，不外推 [N01]。
3. NDPNet 的数用卡上的结果；换主机比对在卡与卡之间做 [N01]。之前在处理器上做的 NDPNet 小样表作废，不引用 [N01]。
4. 表是在 118 上算的，主账本在 133 和 243。NDPNet 在同一张卡上重跑也不逐位相同 [C63]。

## 5. 那 10 条只有训练包能看出无效的记录

这 10 条里，邻车在下面这些历史帧带着尺寸，只有 DenseTNT 的训练包看得出这一帧无效，没有第二个来源可对。CL1175 已接受，要求验收时列出 [C71]。每条一个邻车 [C70]：

| 片 | 场景 | 自车 | 邻车 | 历史帧 |
|---|---|---|---|---|
| 00558 | dd340e215f53f1e8 | 6365 | 3006 | 8、10 |
| 00219 | a94ffd87509b4cb3 | 1355 | 839 | 15、17 |
| 00300 | c2aa32b0d51cd66c | 5116 | 4646 | 20 |
| 00849 | 438b18525eca0726 | 1444 | 1359 | 7 |
| 00900 | 20184ebd608f558c | 1002 | 797 | 1 |
| 00239 | c19372ecc1805b8a | 1006 | 979 | 6 |
| 00904 | 6c2cf1e69264e3d2 | 4885 | 3012 | 12 |
| 00168 | ae47dc0967c1ba76 | 2039 | 1119 | 5 |
| 00604 | e41a204220b265fd | 2630 | 2507 | 10、14 |
| 00789 | 40789156d5c3ab9a | 7735 | 4300 | 0 |

## 6. 文件

| 文件 | 出处 |
|---|---|
| 收尾时一次取回的全部原始输出：完整日志、每张表的核对、最后一片的核对、摘要、用时、10 条清单 | [C80] |
| 旧参照那次没过、新参照重核的原始输出 | [C81] |
| 验收计划；作业脚本；第二项核对的脚本 | [C82][C83][C84] |

工程差错：中间停过两次，一次在开头的输入核对，一次就是第 4 节第 1 条，都已报过并经你批准续跑 [C03][C04]。没有读评估标签，没有删文件 [N01]。

```access
READ   | pc  | T5\cl1148_dispatch_ctrain_table_densetnt_ndpnet_118
READ   | pc  | T5\cl1167_approval_118_ctrain_full_waiter_by_sha
READ   | pc  | T5\cl1175_approval_118_dense_main_rewrite_ctrain_resume_ndp07_path
READ   | pc  | T5\cl1179_approval_118_ctrain_ndp_resume_04_by_sha
READ   | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath
WRITE  | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\*
WRITE  | 118 | /home/thsxw/cl1148_ctrain
WRITE  | 118 | /mnt/renegade/thsxw/cl1148_ctrain
```

```claims
C01 | sha | T5\cl1148_dispatch_ctrain_table_densetnt_ndpnet_118\DISPATCH_CL1148_CTRAIN_TABLE_DENSETNT_NDPNET_118.md | ed6df4ae6f1c0aa3a764e6db3bf491cc54de97f709fe59d59dd0d7c2ebdaf7a4
C02 | sha | T5\cl1167_approval_118_ctrain_full_waiter_by_sha\APPROVAL_CL1167_118_CTRAIN_FULL_BY_SHA_AND_243_NDPNET_REPEAT.md | e4970d7774c4dd63b150129a4fa003b2205985428271c97c697d743d891b7455
C03 | sha | T5\cl1175_approval_118_dense_main_rewrite_ctrain_resume_ndp07_path\APPROVAL_CL1175_118_DENSE_MAIN_REWRITE_AND_CTRAIN_RESUME_BY_SHA.md | fc6d94226aa1e913df24b96b9a24d343d4641f46038710cc5df9530b07872723
C04 | sha | T5\cl1179_approval_118_ctrain_ndp_resume_04_by_sha\APPROVAL_CL1179_118_CTRAIN_NDP_RESUME_04_BY_SHA.md | fe23321163ff5a6f047b495e3c6ba7c1eb778650651e7f9830252037cc97f2e9
C10 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1148_collect_01 | regex ^2026-12-14T13:45:42\+08:00 ALL_END densetnt rc=0 ndpnet rc=0 tables rc=0; nothing else is started$ | exactly 1
C20 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1148_collect_01 | regex ^ee88139b29cd75762c2c06605e6026a8487d38fe2f6a4158ac09915a49a5a4c4  C_TRAIN_densetnt_20261006\.npz$ | exactly 1
C21 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1148_collect_01 | regex ^a74ae386e6eff8129f46bc9a8e2c1947bef5c0cbe6fc3d0755010e99afe4a61f  C_TRAIN_densetnt_20261006_META\.json$ | exactly 1
C22 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1148_collect_01 | regex ^596a79ff13065e58a1032952d799793d8d37063daf080f55d5cd535a845cddd7  C_TRAIN_densetnt_20261007\.npz$ | exactly 1
C23 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1148_collect_01 | regex ^5543f1d514b4818c7992112a6fed39e00ebcdb173072c8720fc238c8c880f720  C_TRAIN_densetnt_20261007_META\.json$ | exactly 1
C24 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1148_collect_01 | regex ^0c69b4490662dbad0d4fc33b3b9303b0def40460650baaefd0f76e20107f2c04  C_TRAIN_densetnt_20261008\.npz$ | exactly 1
C25 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1148_collect_01 | regex ^6aa37e85a792a652898e7de4399e50dc1172d8124d787afc69ef34e68e83261c  C_TRAIN_densetnt_20261008_META\.json$ | exactly 1
C26 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1148_collect_01 | regex ^8fa391c3c45fbeab3d40617d09f7e1d0178c6bcd591774af5e6be0fb4171d87f  C_TRAIN_ndpnet_20261006\.npz$ | exactly 1
C27 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1148_collect_01 | regex ^e24e2b6e222a15139f82d737d8baf7b203a8e39d0ef70333e30342fae2344f12  C_TRAIN_ndpnet_20261006_META\.json$ | exactly 1
C28 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1148_collect_01 | regex ^ef35eb6486be54ad26adfcbba4ec860076e42cf93ce391b6b81c8d9c58f6e75e  C_TRAIN_ndpnet_20261007\.npz$ | exactly 1
C29 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1148_collect_01 | regex ^5212c177c0c07d70d97e296fed80bc216ea2c92320043d6531841a3f3685889c  C_TRAIN_ndpnet_20261007_META\.json$ | exactly 1
C30 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1148_collect_01 | regex ^c0c1862741cab2f548561276ad4c603e0f81b760725eda4c5e67a7e111261def  C_TRAIN_ndpnet_20261008\.npz$ | exactly 1
C31 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1148_collect_01 | regex ^2946ccf0cd4dd71e6a83f09f86caaa5c197a1713ee38b42a270f5daac3632cd1  C_TRAIN_ndpnet_20261008_META\.json$ | exactly 1
C32 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1148_collect_01 | regex ^C_TRAIN_\w+\.(npz)?(json)? \d+ -r--------$ | exactly 12
C40 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1148_collect_01 | regex ^RECOMPUTE (densetnt)?(ndpnet)? 2026100[678] cuts PASS values PASS records 31736$ | exactly 6
C41 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1148_collect_01 | regex ^FORMAT PASS$ | exactly 6
C42 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1148_collect_01 | regex ^SILENCE PASS files 70 lines 1920$ | exactly 1
C43 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1148_collect_01 | regex ^logged against now: same 600 of 600$ | exactly 1
C44 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1148_collect_01 | regex ^PRED files 600 list sha256 0f7b64b45ffe06b8213e7c38f0c244b46770dc7e29b322d8786500b91f1b1818$ | exactly 1
C45 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1148_collect_01 | regex ^START_CHECK densetnt 2026100[678] PASS records 66 same_choice 66 within_1cm 6[56]$ | exactly 6
C46 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1148_collect_01 | regex ^START_CHECK ndpnet 2026100[678] PASS records 66 same_choice 66 within_1cm 66$ | exactly 3
C47 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1148_collect_01 | regex ^LAST_ROOT training-00994 2026100[678] PASS records 66 same_choice 66 within_1cm 66 six modes: records over 1e-4 m 0 largest m (4\.88)?(3\.96)?(4\.58)?e-05$ | exactly 3
C48 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1148_collect_01 | regex ^2026-12-14T13:45:42\+08:00 CHECK2 \[--other-seed\] rc=1$ | exactly 1
C49 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1148_collect_01 | regex ^2026-12-14T13:45:44\+08:00 CHECK2 \[--other-root training-00218\] rc=1$ | exactly 1
C50 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1148_collect_01 | regex ^TABLE (densetnt)?(ndpnet)? 2026100[678] records 36854 selected 36854 used 31736$ | exactly 6
C51 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1148_collect_01 | regex ^PER_STRATUM 3174 3173 3174 3173 3174 3173 3174 3173 3174 3174$ | exactly 6
C52 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1148_collect_01 | regex ^V0_USED 1642 2759 2822 2508 2537 2181 2164 1777 1644 1500 1388 1361 958 967 863 1122 673 832 543 582 761 17 17 16 13 8 16 14 15 19 17$ | exactly 6
C53 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1148_collect_01 | regex ^FORWARD densetnt files 300 records 110562 forward_min 21\.4 ms_mean 11\.6 | exactly 1
C54 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1148_collect_01 | regex ^FORWARD ndpnet files 300 records 110562 forward_min 63\.7 ms_mean 34\.6 | exactly 1
C55 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1148_collect_01 | regex ^2026-12-14T13:45:03\+08:00 STEP table_densetnt_20261006 start 1 | exactly 1
C60 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1148_collect_01 | regex ^START_CHECK ndpnet 2026100(6 FAIL records 66 same_choice 66 within_1cm 58)?(7 FAIL records 66 same_choice 65 within_1cm 56)?(8 FAIL records 66 same_choice 63 within_1cm 57)?$ | exactly 3
C61 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1148_ref_05 | regex ^START_CHECK ndpnet 2026100[678] PASS records 66 same_choice 66 within_1cm 66$ | exactly 3
C62 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1148_diag_07 | regex ^records where a search meets its cap 14 | exactly 1
C63 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1147_118_abd\outputs\NUMBERS_ABD_01.txt | regex ^A \d+ rows 5858 bitwise_equal 0 | exactly 3
C70 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1148_collect_01 | regex ^PACK_ONLY training-\d+ scene | exactly 10
C71 | line | T5\cl1175_approval_118_dense_main_rewrite_ctrain_resume_ndp07_path\APPROVAL_CL1175_118_DENSE_MAIN_REWRITE_AND_CTRAIN_RESUME_BY_SHA.md | 21 | contains "10 条只有包能看出无效的记录，我接受，验收时列出"
C80 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1148_collect_01 | fe3095a87c84708de70ff88c52092cf266e15825c79c22b3f25a3a39384174a2
C81 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1148_ref_05 | f8142c34eba751e419e7044cb2a87d964d75b6af0907f8f36c312d7d3ad00213
C82 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\ACCEPTANCE_PLAN_CL1148.md | 406b4dbf2d3d3de4ec451aea5fc7e4c7bf6f0ba15598fa11d03d30fc6be94461
C83 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\code_07\full_job.sh | 6ca64401d9fb117364a20cff4a09dc8696800901f77fa4bc8f743aacf2ca45cc
C84 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1179_checks\code\check_last_root.py | 0de4eb8b70079ced01d09d84d1b70d684c3cddbc7b6ee922fac1ca86ed526fd0
N01 | nocode | 本会话这次的动作、设定和说明；如实列出
N02 | nocode | 由上面几行推出的判断
```

