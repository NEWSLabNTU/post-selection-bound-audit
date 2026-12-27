# S5 收货回报，附统筹要补的两处（8 核空跑、第 10a 步）

Tier 1 - 若有错，首读前的起跑条件会按错的收货或错的检查走；首读之前都能改正 [N01]。
Action: none

科研（11），写于 2026-12-24 11:52，台北时间。答统筹 12-24 批复第 5 条 [C01] 和统筹验收里的补两处 [C02]，以及补充三第三节 [C03]。**首读没有批，本件不起首读，正式根不存在** [C21]。两处补查都不读标签，结果并在这一份里 [C02]。

## 一　新结果

1. **S5 三路正常结束，已用 receive5.py（b11cd40f…）[C04] 收货，全部对上** [C05]。

| 路 | 组数 | 退出码 | 外层用时 | 最大常驻内存 |
|---|---|---|---|---|
| A | 36 | 0 | 138,291.8 s | 10,840,560 KiB [C06] |
| B | 36 | 0 | 138,288.6 s | 10,848,364 KiB [C07] |
| C | 35 | 0 | 138,306.6 s | 10,833,736 KiB [C08] |

   合计 107 组；E9.json 2,235,869 字节，摘要 ac384d0f…，与 C 路合并时记下的封签相同 [C05][C09][C10]。receive5 还核了 20 个桶的使用记录和 19 个包的大小、摘要 [C11]；包和 E9.json 的内容没有看，收集只打印大小和摘要 [C12]。S5 根目录下已没有进程 [C13]。
2. **8 核空跑通过**：r10、kit05、32 GiB、写死的 8 个核 [C22][C68]，打印的数值清单摘要 aad37f41…，与放行件写死的相同 [C25][C26][C27]。
3. **第 10a 步通过**：kit05 原样的 FormalTruth.plan 在真实的名册和缓存上跑完 5,858 窗 [C33]；12 个必须不通过的改动都停在预定的那一行 [C46]；与 DenseTNT 首读用的名册字节相同 [C55]。定位文件只 stat 了一次，场景文件和定位文件都没打开 [C58][C59]。

## 二　起止

- S5：12-22 21:12:19 起，12-24 11:37:08（B）、11:37:11（A）、11:37:26（C）止（由退出记录的 start_ns、end_ns 换算）[C06][C07][C08]。
- 11:17 的整点查看：A、B 都在第 35 组上，还差最后一组；C 的 35 组已做完，在等另两路 [C14][C15][C16][C17]。11:46 空跑前的列表里，0、1、3 核上已没有 S5 进程，负载 0.04 [C18]，所以没等 12:17 的整点查看，11:47 手动只读看了一次 (#11448) [C19]，确认三路都已退出，随即收货 (#11449) [C20]。
- 空跑 11:46:11 起、11:46:13 止 [C23][C24]；第 10a 步 11:48:11 起、11:48:13 止 [C28][C21]。

## 三　第一处：8 核空跑（验收第 1 条 [C29]）

- 新演练号 r10。r09 留给 r08 按规停下后的接替；r08 没有按规停，r09 没起过。
- 包和工具箱两层摘要都对 [C30][C31]；--dry 退出码 0 [C23]；空跑后 journal、admin 都空，restricted 不存在，正式根不存在 [C24]。
- 打印的摘要与放行件草稿第三节写死的 aad37f41… 相同 [C25][C26][C27]，所以放行件草稿（59c5b9f7…）[C32] 不用改数。草稿第 46 行写的“没在 241 上算过”[C34]，现在由这次空跑实测补上；已交的草稿不改，定稿时换新文件，写进实测结果。

## 四　第二处：第 10a 步（验收第 2 条 [C35]）

**做法。** 在 r10 里用 kit05 原样的 t1_site.py（5e1ee5e0…）[C36]，用生产解释器，按 t1_run 的导入次序，开着演练的标签护栏（真值根和定位文件夹一开就拒）。只换了定位文件的来源：plan 第 159 行读定位文件那一步 [C37] 换成由名册造的替身（5,858 个窗号和各自的 sdc_id，另补 9 个填充名凑够 5,867 个，路径指向不存在的 STANDIN 文件夹）。所以第 165、181–185 行那几条依赖定位文件的检查，这次不算数 [C37]。名册和缓存用绑定摘要原样读入 [C38][C39]，各 5,858 行 [C40]。没有借 main.bind 的覆盖，每条都直接改 t1_site 那一行要查的字段 [C46]。

| 检查（t1_site.py 行） | 真实输入 | 必须不通过的改动（第 100 行）[C75] | 结果 |
|---|---|---|---|
| 名册 anchor 为 20（170） | 通过 [C33] | anchor 改成 21 | 停在 170 行 [C41] |
| sdc_id 是整数（171） | 通过 [C33] | sdc_id 改成同值的浮点数 | 停在 171 行 [C42] |
| sdc_id 等于 roster 第一项（171） | 通过 [C33] | sdc_id 改成 roster 第一项加 1 | 停在 171 行 [C43] |
| 缓存 status 为 cached（178） | 通过 [C33] | 改成 pending | 停在 178 行 [C44] |
| 下标不重复（179） | 通过 [C33] | 改成第 200 行的下标 | 停在 179 行 [C45] |
| 下标在 0 到 5866 之间（179） | 通过 [C33] | 改成 5867；改成 -1 | 都停在 179 行 [C47][C48] |
| 缓存的窗号都在名册里（180） | 通过 [C33] | 换成名册里没有的名字 | 停在 180 行（KeyError）[C49] |
| 两边都是 5,858 窗、窗号集合相同（190） | 通过 [C33] | 缓存少一窗；两边各少同一窗 | 都停在 190 行 [C50][C51] |
| 顺序摘要（192），也不依赖定位文件 | 通过 [C33] | 两行的下标对调 | 停在 192 行 [C52] |
| 折号摘要（193），也不依赖定位文件 | 通过 [C33] | 绑定的折号摘要改一个字 | 停在 193 行 [C53] |

**与 DenseTNT 首读的名册逐窗相同。**
- DenseTNT 首读的 provider24.py（17f514aa…）[C54] 写死了名册、缓存的路径和摘要 [C56][C57][C60][C61]，首读那一步就是按这两个摘要读的 [C62]。
- NDPNet 这边的配置是同样的路径和摘要 [C63][C64]，241 上现在读到的字节摘要也一样 [C38][C39][C55]。
- 字节相同，所以 5,858 窗的窗号和 sdc_id 逐窗相同；窗号加 sdc_id 的摘要是 16b67c79… [C33]。
- 改掉一个 sdc_id，字节摘要就对不上 [C65]。
- 241 上 DenseTNT 部署的 provider24.py 摘要也是 17f514aa… [C66]。

**定位文件和场景文件。**
- 定位文件只 stat 了一次：4,888,633 字节，修改时间 2026-12-06 00:06:05（+0800）[C58]。
- 护栏拒绝 0 次；根目录和解释器之外只打开了名册和缓存两份 [C59][C69][C70]。
- 替身被调用 13 次（基线 1 次，加 12 个改动）[C46]。

## 五　偏离和自己的错

- 用新号 r10，原因见第三节。
- 在每小时的查看之外，多做了一次手动只读查看 S5 (#11448) [C19]。
- 这一轮自己的脚本没有出错重跑。
- 241 上留下 r10 的根目录（解开的 kit05、空跑和第 10a 步的输出），没有删任何东西。

## 六　还要多久，依据是什么；下一步

- **S5**：已收完，不再等。
- **正式 T1 的起跑条件**（批复第 3 条 [C67]），逐项如下：
  - S5 经统筹验收：等你验收。
  - MTR 让出这 8 个核：起跑前按我提的办法只读查一次。
  - 内存和磁盘：11:46 时 /home 可用 581,911,576 KiB、内存可用 123,274,956 KiB [C71]，高于 20 GiB 和 40 GiB 两个门槛 [C72]。
  - 首读：要负责人批，现在没批。
- **时长**：照批复第 4 条，参考值是 DenseTNT 实测的 14.2 小时 [C73]；正式跑起来后，按第一颗已完成的拟合再推算 [C74]。
- **整点查看**：本机那个每小时的查看，下一次（约 12:17）看到退出记录就会自己结束，不用管它。

## 七　要裁定的

没有新的。只等两件已经定了要走的事：统筹验收 S5；负责人批首读。

```claims
C01 | line | T5\cl1329_keyan11\ORDER_TONGCHOU_R08_RULINGS_20261224.md | 8 | contains "S5 跑完立刻收货，单独报。"
C02 | line | T5\cl1329_keyan11\ORDER_TONGCHOU_ACCEPT_DRY_10A_20261224.md | 4 | contains "放行前补两处，都不读标签，结果并进 S5 收货那份回报"
C03 | line | T5\cl1338_ndp_t1_prep\SUPP03_NDP_T1_WALK36_AND_C_DRIVE_20261224.md | 40 | contains "收，收完立刻回报，不等别的。"
C04 | sha | T5\cl1329_keyan11\ndp_s5_port\l241\receive5.py | b11cd40f426367d07e5a60492a1151d8229129eca3ee5a0d9406f0f91863f014
C05 | line | T5\cl1329_keyan11\ndp_s5_port\l241\receive5_run01.txt | 1 | contains "{"attempt": "E9-S5-125705-p01", "buckets": 20, "e9_bytes": 2235869"
C06 | line | T5\cl1329_keyan11\ndp_s5_port\l241\collect_end_s5_call01.txt | 4 | contains ""elapsed_ns": 138291816420789, "end_ns": 1798083431535235081, "lane": "A", "maxrss_kib": 10840560, "pid": 2099191, "rc": 0, "start_ns": 1797945139718817439"
C07 | line | T5\cl1329_keyan11\ndp_s5_port\l241\collect_end_s5_call01.txt | 62 | contains ""elapsed_ns": 138288577947791, "end_ns": 1798083428298906372, "lane": "B", "maxrss_kib": 10848364, "pid": 2099193, "rc": 0, "start_ns": 1797945139720959143"
C08 | line | T5\cl1329_keyan11\ndp_s5_port\l241\collect_end_s5_call01.txt | 120 | contains ""elapsed_ns": 138306594057565, "end_ns": 1798083446312884521, "lane": "C", "maxrss_kib": 10833736, "pid": 2099192, "rc": 0, "start_ns": 1797945139718827841"
C09 | line | T5\cl1329_keyan11\ndp_s5_port\l241\receive5_run01.txt | 1 | contains ""e9_sha256": "ac384d0f8e68f6bbb7967d5a69d80fcbb456c1e8a99b4f6e44a2970a31073c27", "groups": 107"
C10 | line | T5\cl1329_keyan11\ndp_s5_port\l241\collect_end_s5_call01.txt | 173 | contains ""groups":107,"lane":"C","seal":"ac384d0f8e68f6bbb7967d5a69d80fcbb456c1e8a99b4f6e44a2970a31073c27","t":"reduced""
C11 | line | T5\cl1329_keyan11\ndp_s5_port\l241\receive5.py | 4 | contains "three lane exit codes, 107 groups in the fixed lanes, the 20 bucket use records, the 19 packet records with each"
C12 | line | T5\cl1329_keyan11\ndp_s5_port\l241\collect_end_s5.sh | 5 | contains "Never prints the content of a packet or of E9.json."
C13 | line | T5\cl1329_keyan11\ndp_s5_port\l241\collect_end_s5_call01.txt | 234 | contains "PROC 0"
C14 | line | T5\cl1329_keyan11\ndp_s5_port\l241\look_v1224111736.txt | 5 | contains "== LANE A lines=669 stage=618 group=35"
C15 | line | T5\cl1329_keyan11\ndp_s5_port\l241\look_v1224111736.txt | 11 | contains "== LANE B lines=669 stage=618 group=35"
C16 | line | T5\cl1329_keyan11\ndp_s5_port\l241\look_v1224111736.txt | 17 | contains "== LANE C lines=658 stage=609 group=35"
C17 | line | T5\cl1329_keyan11\ndp_s5_port\l241\look_v1224111736.txt | 20 | contains ""stage":"wait_peers""
C18 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\dry_t1s10_01_call01.txt | 3 | contains "BEFORE LOAD 0.04 0.54 2.92"
C19 | line | T5\cl1329_keyan11\ndp_s5_port\l241\look_m1224114712.txt | 42 | contains "[ssh_log] #11448 host=10.4.42.241 rc=0"
C20 | line | T5\cl1329_keyan11\ndp_s5_port\l241\collect_end_s5_call01.txt | 237 | contains "[ssh_log] #11449 host=10.4.42.241 rc=0"
C21 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_chk10a_01_call01.txt | 30 | contains "11:48:13 AFTER real_root=ABSENT restricted=ABSENT journal=0 admin=0"
C22 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\dry_t1s10_01_call01.txt | 8 | contains ""cpus": [8, 11, 15, 16, 17, 18, 21, 22]"
C23 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\dry_t1s10_01_call01.txt | 9 | contains "11:46:13 DRY rc=0 seconds=2"
C24 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\dry_t1s10_01_call01.txt | 11 | contains "11:46:13 AFTER_DRY journal=0 admin=0 restricted=ABSENT real_root=ABSENT"
C25 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\dry_t1s10_01_call01.txt | 10 | contains ""numeric_inventory": "aad37f41e1d141f8017f0a7a96cea5fcfbfc17d3026cd053ba05ab384fa3f880""
C26 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\dry_t1s10_01_call01.txt | 13 | contains "INVENTORY_MATCH yes aad37f41e1d141f8017f0a7a96cea5fcfbfc17d3026cd053ba05ab384fa3f880"
C27 | line | T5\cl1329_keyan11\ndp_t1_prelaunch\RELEASE_NDP_T1_DRAFT01_20261224.md | 58 | contains "aad37f41…（全长见 C60"
C28 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_chk10a_01_call01.txt | 1 | contains "11:48:11 CHK10A start"
C29 | line | T5\cl1329_keyan11\ORDER_TONGCHOU_ACCEPT_DRY_10A_20261224.md | 6 | contains "上只空跑一次（--dry）。"
C30 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\dry_t1s10_01_call01.txt | 5 | contains "TGZ b35037e94d2237af583270f725ebd439b8bf3bc2994a4b4b3a96ca06abb68e10 ae411dcf1cb14fd26d13a003be674733e6b5f04f33efb26c3205e3c36b3d4294"
C31 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\dry_t1s10_01_call01.txt | 6 | contains "FILES_JSON 4ec1182aa3009f6aee162391c804f0f5c7c59d11e0f0212b30ba04160c21a952 ad788ba155265eb8c74ba2f0284a59800352fbb469db9f550aaabdaa18576af6"
C32 | sha | T5\cl1329_keyan11\ndp_t1_prelaunch\RELEASE_NDP_T1_DRAFT01_20261224.md | 59c5b9f7dd3e3772f65c7eebf2a824676bde91d59b26816de0520fa35f01635e
C33 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_chk10a_01_call01.txt | 11 | contains "BASE plan passed rows 5858 window_sdc_digest 16b67c79d2703acd2d0e1b414144b7a9ce331410919299515be077fff8b5699b"
C34 | line | T5\cl1329_keyan11\ndp_t1_prelaunch\RELEASE_NDP_T1_DRAFT01_20261224.md | 46 | contains "kit05 下同一组核为什么还是这个摘要（读代码得出，没在 241 上算过）"
C35 | line | T5\cl1329_keyan11\ORDER_TONGCHOU_ACCEPT_DRY_10A_20261224.md | 8 | contains "第 10a 步（FormalTruth.plan，t1_site.py 157–193 行）里不依赖定位文件的检查"
C36 | sha | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_site.py | 5e1ee5e0fc25201fdeb60917b8c156e11014ab1186b57c624ff1f51522390b0b
C37 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_site.py | 159 | contains "release = bound_bytes(LOCATOR_FILE, RELEASE)"
C38 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_chk10a_01_call01.txt | 9 | contains "READ native_bytes 3375408 sha 7ebad77db0aa01e62e54ea1ddfd7ac60b07f1ac62f667f02bea2df6a30daff90"
C39 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_chk10a_01_call01.txt | 9 | contains "cache_bytes 3006216 sha cde6c99cc984b1c58acd0a17cfa688e6e4ef6d65f1e4149d4a48e1a96ca7058f"
C40 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_chk10a_01_call01.txt | 10 | contains "LINES native 5858 cache 5858"
C41 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_chk10a_01_call01.txt | 12 | contains "MUSTFAIL anchor_21 REFUSED RuntimeError line 170 expected RuntimeError 170"
C42 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_chk10a_01_call01.txt | 13 | contains "MUSTFAIL sdc_id_float REFUSED RuntimeError line 171 expected RuntimeError 171"
C43 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_chk10a_01_call01.txt | 14 | contains "MUSTFAIL sdc_id_not_roster0 REFUSED RuntimeError line 171 expected RuntimeError 171"
C44 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_chk10a_01_call01.txt | 15 | contains "MUSTFAIL cache_status_pending REFUSED RuntimeError line 178 expected RuntimeError 178"
C45 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_chk10a_01_call01.txt | 16 | contains "MUSTFAIL cache_index_duplicate REFUSED RuntimeError line 179 expected RuntimeError 179"
C46 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_chk10a_01_call01.txt | 29 | contains "CHK10A_RESULT PASS base True mustfail 12 of 12 dense True deny_opened 0 standin_calls 13"
C47 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_chk10a_01_call01.txt | 17 | contains "MUSTFAIL cache_index_5867 REFUSED RuntimeError line 179 expected RuntimeError 179"
C48 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_chk10a_01_call01.txt | 18 | contains "MUSTFAIL cache_index_minus1 REFUSED RuntimeError line 179 expected RuntimeError 179"
C49 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_chk10a_01_call01.txt | 19 | contains "MUSTFAIL cache_window_not_in_roster REFUSED KeyError line 180 expected KeyError 180"
C50 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_chk10a_01_call01.txt | 20 | contains "MUSTFAIL cache_one_window_missing REFUSED RuntimeError line 190 expected RuntimeError 190"
C51 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_chk10a_01_call01.txt | 21 | contains "MUSTFAIL both_one_window_fewer REFUSED RuntimeError line 190 expected RuntimeError 190"
C52 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_chk10a_01_call01.txt | 22 | contains "MUSTFAIL cache_two_indices_swapped REFUSED RuntimeError line 192 expected RuntimeError 192"
C53 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_chk10a_01_call01.txt | 23 | contains "MUSTFAIL folds_digest_one_char REFUSED RuntimeError line 193 expected RuntimeError 193"
C54 | sha | T5\cl1329_keyan11\dense_t1_sum\join_supp\code241\provider24.py | 17f514aac952e014e839c6f8a369f9f0e529fa3d2f6df8ea220cec8c0a9f4709
C55 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_chk10a_01_call01.txt | 24 | contains "DENSE paths_equal True True digests_equal True True bytes_equal True True"
C56 | line | T5\cl1329_keyan11\dense_t1_sum\join_supp\code241\provider24.py | 23 | contains "MENU_FILE = '/mnt/evo/thsxw/cl1137_reader_real_inputs/inputs/windows.jsonl'"
C57 | line | T5\cl1329_keyan11\dense_t1_sum\join_supp\code241\provider24.py | 24 | contains "CACHE_FILE = '/mnt/evo/thsxw/cl1137_reader_real_inputs/inputs/indexes/cache/WINDOWS.jsonl'"
C58 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_chk10a_01_call01.txt | 3 | contains "LOCATOR_STAT size=4888633 mtime=2026-12-06 00:06:05.408293361 +0800"
C59 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_chk10a_01_call01.txt | 26 | contains "GUARD refused [] outside_files 2"
C60 | line | T5\cl1329_keyan11\dense_t1_sum\join_supp\code241\provider24.py | 26 | contains "INDEX = '7ebad77db0aa01e62e54ea1ddfd7ac60b07f1ac62f667f02bea2df6a30daff90'"
C61 | line | T5\cl1329_keyan11\dense_t1_sum\join_supp\code241\provider24.py | 27 | contains "CACHE = 'cde6c99cc984b1c58acd0a17cfa688e6e4ef6d65f1e4149d4a48e1a96ca7058f'"
C62 | line | T5\cl1329_keyan11\dense_t1_sum\join_supp\code241\provider24.py | 207 | contains "bound_bytes(Path(MENU_FILE),INDEX),bound_bytes(Path(CACHE_FILE),CACHE))"
C63 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_chk10a_01_call01.txt | 7 | contains "CFG native /mnt/evo/thsxw/cl1137_reader_real_inputs/inputs/windows.jsonl cache /mnt/evo/thsxw/cl1137_reader_real_inputs/inputs/indexes/cache/WINDOWS.jsonl"
C64 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_chk10a_01_call01.txt | 8 | contains "CFG roster 7ebad77db0aa01e62e54ea1ddfd7ac60b07f1ac62f667f02bea2df6a30daff90 cache_sha cde6c99cc984b1c58acd0a17cfa688e6e4ef6d65f1e4149d4a48e1a96ca7058f"
C65 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_chk10a_01_call01.txt | 25 | contains "MUSTFAIL dense_one_sdc_changed REFUSED digest_differs True"
C66 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_chk10a_01_call01.txt | 4 | contains "DENSE_PROVIDER 17f514aac952e014e839c6f8a369f9f0e529fa3d2f6df8ea220cec8c0a9f4709"
C67 | line | T5\cl1329_keyan11\ORDER_TONGCHOU_R08_RULINGS_20261224.md | 6 | contains "起跑条件改成：S5 已收货并经我验收，MTR 已让出这 8 个核，内存和磁盘够。"
C68 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\dry_t1s10_01_call01.txt | 8 | contains ""worker_bytes": 34359738368"
C69 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_chk10a_01_call01.txt | 27 | contains "GUARD outside /mnt/evo/thsxw/cl1137_reader_real_inputs/inputs/indexes/cache/WINDOWS.jsonl"
C70 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_chk10a_01_call01.txt | 28 | contains "GUARD outside /mnt/evo/thsxw/cl1137_reader_real_inputs/inputs/windows.jsonl"
C71 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\dry_t1s10_01_call01.txt | 2 | contains "HOME_AVAIL_KIB 581911576 MEM_AVAIL_KIB 123274956"
C72 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\dry_t1s10_01.sh | 40 | contains "if [ "$AV" -lt 20971520 ] \|\| [ "$MA" -lt 41943040 ]"
C73 | line | T5\cl1329_keyan11\ORDER_TONGCHOU_R08_RULINGS_20261224.md | 7 | contains "参考值是 DenseTNT 实测 14.2 小时"
C74 | line | T5\cl1329_keyan11\ORDER_TONGCHOU_R08_RULINGS_20261224.md | 7 | contains "正式跑起来后，按第一颗已完成的拟合推算。"
C75 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\chk10a_01.py | 28 | contains "K, J = 100, 200"
N01 | nocode | 分级说明，不断言代码
```
