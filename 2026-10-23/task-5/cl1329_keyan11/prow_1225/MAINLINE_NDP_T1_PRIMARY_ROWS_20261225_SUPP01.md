# 给主线总表（二）（经统筹）：NDPNet WOMD T1 主表补导出 补件一（20261008 的非有限 N6_threshold，按种类、按折计数）

Tier 1 - 若这里有错，丢的是主线总表（二）一次判读；这次只读一个私表文件、只出个数，可在 241 原样重跑，不读真值，原目录没写 [N01]。
Action: none

科研（11），Claude Code，写于 2026-12-25 15:18，台北时间。接上一件 `T5\cl1329_keyan11\prow_1225\MAINLINE_NDP_T1_PRIMARY_ROWS_20261225.md` [C01]，答它第四节第 1 条 [C52]；统筹已定开这一个文件 [C02]（原文存档 [C50]）。本件没有 DenseTNT 的数 [N01]。

## 一、新的结果

1. **609 个全是 -inf，全在第 4 折。** 20261008 私表共 5,858 行，F0-29 视图的 N6_threshold 栏 [C33]：空 2,611，有限数 2,638，-inf 609，inf 0，nan 0，别的 0 [C05]。609 与补做那次数出的个数相同 [C30]。
2. **按折（个数；“可替换窗”指这一栏不为空的行，代码里空与不可替换一一对应 [C32]）：**

| 折 | 可替换窗 | 有限 | -inf | inf | nan | 有限值的种数 | 出处 |
|---|---|---|---|---|---|---|---|
| 0 | 630 | 630 | 0 | 0 | 0 | 1 | [C06] |
| 1 | 707 | 707 | 0 | 0 | 0 | 1 | [C07] |
| 2 | 635 | 635 | 0 | 0 | 0 | 1 | [C08] |
| 3 | 666 | 666 | 0 | 0 | 0 | 1 | [C09] |
| 4 | 609 | 0 | 609 | 0 | 0 | 0 | [C10][C20] |

3. **每折一个 τ。** 第 0–3 折的有限值各只有一种 [C06][C07][C08][C09]，与代码“同一外折每个可替换窗写同一个 τ”相合 [C24][C29]；第 4 折的 τ 写成了字符串 -inf [C10][C25]。各折 τ 的数值本件没出 [N02]。
4. **按代码，τ 为 -inf 时哪些窗出手。** 算这一栏时分数取内积的绝对值，内积为 0 或该层没有训练窗时分数记为 nan [C31][C27]；出手的条件是分数有限且大于 τ [C26]，并与主表那次的出手标记逐个核对 [C28]。所以第 4 折里分数有限的可替换窗都出手。第 4 折实际出手多少窗，本件没数：统筹只开了按种类、按折计数 [C02][N02]。这一折怎么读，归您 [N03]。

## 二、起止与实际阻塞（实测，台北时间）

- 验收计划补一写成 15:12:38（文件时间）[C40]，摘要 c665c3cf… [C04]；本机测试的记录 15:12:46 [C41]，5 例全过 [C23]；241 调用 15:12:57 开始 [C15]。计划在第一次运行之前 [N04]。
- 241 一次只读调用 #11707 [C17]：15:12:57 开始 [C15]，15:14:24 结束 [C16]。内嵌自测过 [C13]，故意改错的变体被分辨出来 [C14]；打开的就是那一个文件 [C11]；读前读后大小、inode、修改时间相同 [C12]；程序不写文件 [C34]。用我的八个核、nice 19 [C35]。没读真值 [N01]。
- 本机核对第一次（15:14:33）被拒在“打开的文件”一项 [C42][C22]：是我调用时 Git Bash 把 /home 开头的参数改写成了本机路径，不是数的问题。同一核对程序（摘要不变 [C46]）加上不改写路径的设置重跑，通过 [C19]。
- 实际阻塞：无 [N04]。

## 三、下一步

- 统筹排的下一件是尺子表，然后校准位移与做深第一批 [C03]。尺子表我已开始读各格代码 [N05]。

## 四、验收计划补一逐行结果（摘要 c665c3cf… [C04]）

| 行 | 结果 | 依据 |
|---|---|---|
| B1 计数对，与补做那次相合 | 过：各折相加等于总数，非有限合计 609；自测变体被分辨；测试中期望总数差一被拒 | [C19][C30][C14][C38] |
| B2 只出个数 | 过：每行都合规定形状；测试中一行放小数被拒 | [C19][C36] |
| B3 只开这一个文件 | 过；测试中报两个打开被拒 | [C11][C37] |
| B4 原目录不写 | 过：读前读后相同；测试中改成不同被拒 | [C12][C39] |
| X4 每折一个 τ | 第 0–3 折各一种；第 4 折没有有限值 | [C06][C07][C08][C09][C10] |

## 五、没核的

- 第 4 折实际出手的窗数，以及这一折的 τ 为什么选成 -inf：本件没数也没查 [N02]。
- 判读归您 [N03]。

## 六、文件

- 241 记录：`T5\cl1329_keyan11\prow_1225\l241\count609_01_call01.txt` [C43]
- 本机核对：`prow_1225\count609_check_01_run02.txt` [C44]（第一次被拒的记录 `count609_check_01_run01.txt` [C51]）
- 程序：`prow_1225\count609_01.py` [C45]、`count609_check_01.py` [C46]、`test_count609_01.py` [C47]、`l241\count609_01.sh` [C48]、`build_count609_01.py` [C49]
- 验收计划补一：`prow_1225\ACCEPTANCE_PLAN_PRIMARY_ROWS_20261225_supp01.md` [C04]

本轮没用工作流和多代理 [N06]。

SUPERSEDED-OK MAINLINE_NDP_T1_PRIMARY_ROWS_20261225.md 本件是它的补件，不替代它；主表仍以它为准

```claims
C01 | sha | T5\cl1329_keyan11\prow_1225\MAINLINE_NDP_T1_PRIMARY_ROWS_20261225.md | 7f2a4848d2bffa696e91ba43167468a1192e5affff22258a1a8731a0e4991e42
C02 | line | T5\cl1329_keyan11\ORDER_TONGCHOU_ITEM2_RULER_ORDER_20261225.md | 15 | contains "统筹：第 2 项开。只读 restricted/20261008/actions.jsonl 这一个文件，只按种类和按折计数，不出逐窗的值，不读真值，原目录不写。"
C03 | line | T5\cl1329_keyan11\ORDER_TONGCHOU_ITEM2_RULER_ORDER_20261225.md | 16 | contains "做完接着排：尺子表，然后校准位移与做深第一批。"
C04 | sha | T5\cl1329_keyan11\prow_1225\ACCEPTANCE_PLAN_PRIMARY_ROWS_20261225_supp01.md | c665c3cfafcbc16033245872497195e894acf528ab48b3fc6a709b600a775e6e
C05 | line | T5\cl1329_keyan11\prow_1225\l241\count609_01_call01.txt | 7 | contains "COUNT rows=5858 none=2611 finite=2638 inf=0 -inf=609 nan=0 other_string=0 other=0"
C06 | line | T5\cl1329_keyan11\prow_1225\l241\count609_01_call01.txt | 8 | contains "FOLD 0 none=528 finite=630 inf=0 -inf=0 nan=0 other_string=0 other=0 distinct_finite=1"
C07 | line | T5\cl1329_keyan11\prow_1225\l241\count609_01_call01.txt | 9 | contains "FOLD 1 none=554 finite=707 inf=0 -inf=0 nan=0 other_string=0 other=0 distinct_finite=1"
C08 | line | T5\cl1329_keyan11\prow_1225\l241\count609_01_call01.txt | 10 | contains "FOLD 2 none=486 finite=635 inf=0 -inf=0 nan=0 other_string=0 other=0 distinct_finite=1"
C09 | line | T5\cl1329_keyan11\prow_1225\l241\count609_01_call01.txt | 11 | contains "FOLD 3 none=488 finite=666 inf=0 -inf=0 nan=0 other_string=0 other=0 distinct_finite=1"
C10 | line | T5\cl1329_keyan11\prow_1225\l241\count609_01_call01.txt | 12 | contains "FOLD 4 none=555 finite=0 inf=0 -inf=609 nan=0 other_string=0 other=0 distinct_finite=0"
C11 | line | T5\cl1329_keyan11\prow_1225\l241\count609_01_call01.txt | 6 | contains "OPENED 1 /home/thsxw/cl1330_ndp_t1_NDPNet-CL1330-T1-a01/restricted/20261008/actions.jsonl"
C12 | line | T5\cl1329_keyan11\prow_1225\l241\count609_01_call01.txt | 5 | contains "STAT_SAME yes"
C13 | line | T5\cl1329_keyan11\prow_1225\l241\count609_01_call01.txt | 2 | contains "SELFTEST PASS"
C14 | line | T5\cl1329_keyan11\prow_1225\l241\count609_01_call01.txt | 3 | contains "MUTANT DETECTED"
C15 | line | T5\cl1329_keyan11\prow_1225\l241\count609_01_call01.txt | 1 | contains "STEP host newslab-server-241 2026-12-25 15:12:57 +0800"
C16 | line | T5\cl1329_keyan11\prow_1225\l241\count609_01_call01.txt | 16 | contains "DATE 2026-12-25 15:14:24 +0800"
C17 | line | T5\cl1329_keyan11\prow_1225\l241\count609_01_call01.txt | 18 | contains "[ssh_log] #11707 host=10.4.42.241 rc=0"
C19 | line | T5\cl1329_keyan11\prow_1225\count609_check_01_run02.txt | 9 | contains "CHECK PASS"
C20 | line | T5\cl1329_keyan11\prow_1225\count609_check_01_run02.txt | 6 | contains "FACT fold 4 replaceable=609 nonfinite=609 inf=0 minus_inf=609 nan=0 finite=0 distinct_finite=0 nonfinite_part=whole"
C22 | line | T5\cl1329_keyan11\prow_1225\count609_check_01_run01.txt | 1 | contains "CHECK REFUSED opened"
C23 | line | T5\cl1329_keyan11\prow_1225\test_count609_01_run01.txt | 6 | contains "TESTS 5/5 PASS"
C24 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\win35.py | 9 | contains "that outer fold's N6 threshold tau;"
C25 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\win35.py | 50 | contains "return 'nan' if math.isnan(x) else ('inf' if x > 0 else '-inf')"
C26 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\win35.py | 77 | contains "acted = np.isfinite(sc) & (sc > ch['tau'])"
C27 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\win35.py | 76 | contains "sc = np.where(ok, np.abs(ip), np.nan)"
C28 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\win35.py | 78 | contains "if not np.array_equal(acted, act6[te]):"
C29 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\win35.py | 87 | contains "out[int(k)] = (_num(ip[j]), tau, _num(g6[j]), _num(gs[j]))"
C30 | line | T5\cl1329_keyan11\ndp_t1\r6\l241\stage2_01_call02.txt | 68 | contains "N6_threshold:string=609"
C31 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\win35.py | 75 | contains "ok = np.asarray(F['has'], dtype=bool)[pte] & (ip != 0)"
C32 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\win35.py | 88 | contains "if any((v is None) == bool(repl[k]) for k, v in enumerate(out)):"
C33 | line | T5\cl1329_keyan11\prow_1225\count609_01.py | 23 | contains "VIEW, FIELD = 'F0-29', 'N6_threshold'"
C34 | line | T5\cl1329_keyan11\prow_1225\count609_01.py | 13 | contains "Writes nothing."
C35 | line | T5\cl1329_keyan11\prow_1225\l241\count609_01.sh | 10 | contains "nice -n 19 taskset -c 8,11,15,16,17,18,21,22"
C36 | line | T5\cl1329_keyan11\prow_1225\test_count609_01_run01.txt | 2 | contains "U2 float in a line PASS REFUSED line shape"
C37 | line | T5\cl1329_keyan11\prow_1225\test_count609_01_run01.txt | 3 | contains "U3 two opened PASS REFUSED opened"
C38 | line | T5\cl1329_keyan11\prow_1225\test_count609_01_run01.txt | 4 | contains "U4 total off by one PASS REFUSED non-finite total 14"
C39 | line | T5\cl1329_keyan11\prow_1225\test_count609_01_run01.txt | 5 | contains "U5 stat changed PASS REFUSED stat"
C40 | line | T5\cl1329_keyan11\prow_1225\times_count609_01.txt | 1 | contains "2026-12-25 15:12:38.210995300 +0800 ACCEPTANCE_PLAN_PRIMARY_ROWS_20261225_supp01.md"
C41 | line | T5\cl1329_keyan11\prow_1225\times_count609_01.txt | 2 | contains "2026-12-25 15:12:46.975999800 +0800 test_count609_01_run01.txt"
C42 | line | T5\cl1329_keyan11\prow_1225\times_count609_01.txt | 5 | contains "2026-12-25 15:14:33.930582700 +0800 count609_check_01_run01.txt"
C43 | sha | T5\cl1329_keyan11\prow_1225\l241\count609_01_call01.txt | 7c98f3a45ffd985739e6ed814edd58a015c29583993ffaaf5f0eec6b91767c1f
C44 | sha | T5\cl1329_keyan11\prow_1225\count609_check_01_run02.txt | 585ca29db694537e3185cd0c8ce434ffb3da50dce12bf2a647a96ead621f9599
C45 | sha | T5\cl1329_keyan11\prow_1225\count609_01.py | abf1046028bfc645341d79e4eda3de2ad21e559d658b7b0e94fcd8f88cd0c2ba
C46 | sha | T5\cl1329_keyan11\prow_1225\count609_check_01.py | a490f0188bf1e3acdf9add32460b031d62f8b2f6a16bf218e15a2b773ed04433
C47 | sha | T5\cl1329_keyan11\prow_1225\test_count609_01.py | 57ec810502b7afe60072fb318d47f95eddfa37c5dbde6b1988fc8cf8ce381e9f
C48 | sha | T5\cl1329_keyan11\prow_1225\l241\count609_01.sh | ef6c619ff0537b65920306a6c6e5b4004661b62bd6b866755c78affd225b090d
C49 | sha | T5\cl1329_keyan11\prow_1225\build_count609_01.py | 479361075b2e3dcfeab8f3b56587d17989ba7909b53e2246b725549999ac5bde
C50 | sha | T5\cl1329_keyan11\ORDER_TONGCHOU_ITEM2_RULER_ORDER_20261225.md | cd9a6178e7a9e5c51a6d3edb3e6a41c7c643681432e331d9b1f5d8fc8049d0d8
C51 | sha | T5\cl1329_keyan11\prow_1225\count609_check_01_run01.txt | 6223bcf480ab032a1408bdd200ae1d570d67641b525b359b8d2d1941323be5a7
C52 | line | T5\cl1329_keyan11\prow_1225\MAINLINE_NDP_T1_PRIMARY_ROWS_20261225.md | 42 | contains "便条第二节第 2 项要不要开"
N01 | nocode | 本件的定级、范围，没读真值、没有 DenseTNT 的数
N02 | nocode | 本件没数的：各折 τ 的数值、第 4 折出手窗数、τ 为何是 -inf
N03 | nocode | 判读归主线总表（二）
N04 | nocode | 计划早于第一次运行（文件时间对 241 开始时间）；实际阻塞无
N05 | nocode | 下一步
N06 | nocode | 本轮没用工作流和多代理
```
