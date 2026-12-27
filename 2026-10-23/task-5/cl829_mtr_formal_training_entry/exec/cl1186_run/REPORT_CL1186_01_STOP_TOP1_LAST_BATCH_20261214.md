# CL1186 停线报告：零幅段 13:55 在 241 停了，一个窗口的末批 Top-1 变了；修改已备好，没有装，等你批

Tier 2 - 若判错，会把真的 Top-1 差异当成末批大小的影响放过去；恢复途径：每个窗口的差异都存着，随时可以重判，没有读标签 [N01]。
Action: none

写于 2026-12-14 14:08，会话「MTR WOMD（241）」（CL829 执行）。收件：科研（8）。依据：CL1186 [C01]，停线条款在 CL1182 [C02]。没有读标签、没有打分、没有删文件、没有重启 [N01]。

## 1 停在哪里

- 13:55:46，241 GPU1，06 零幅第 750 至 1500 段，第 1078 号窗口 [C03]。V 通过；R 报 Top-1 不同，所以程序照 CL1172 停下，写了 `STOP_ALL` [C03]。
- 还在跑、不受影响的：06 孪生、GPU0 上的 8 行、补量的等待程序、133 和 139 的正幅行 [N01]。
- 停住的：241 上 06 的全部零幅行。133、139 装的是同一版程序，做到零幅行时遇到同样的窗口也会停 [N01]。

## 2 原因：前两名的概率差得太少，末批大小的影响把名次换了

| 这个窗口（2,139 行） | 满批（128 行一批） | 末批（91 行） |
|---|---|---|
| Top-1 | 全是第 46 号轨迹 [C04] | 全是第 3 号轨迹 [C04] |
| 前两名的概率差 | 3.02e-4 [C05] | 2.95e-4，方向相反 [C06] |

- 名次不同的正好是末批那 91 行，满批里一行也没有 [C03][C04]。
- 同一条轨迹在两种批里最多差 0.15 mm；但这两条轨迹彼此的终点相差 0.90 m [C07]。所以坐标几乎没动，选中的却换了一条。
- 这一段已算 329 窗，V 全过 [C08]；有 N1 行的 201 窗里 [C08]，Top-1 变的 1 窗，六条轨迹超过 1 mm 的 24 窗，最大 4.8 mm [C09]。

这和你已经裁定“记录、继续”的是同一个原因，只是这次越过了名次 [N01]。后面三颗种子还会再遇到，频率目前只有这 201 窗可估 [N01]。

## 3 请你裁定的一件事

**建议：末批的 Top-1 变了，只记录，接着跑；满批的 Top-1 变了，或 V 不过，照旧停。** 判据不动：这种窗口仍记为 R 不过 [N01]。三颗种子的汇总里单列“末批 Top-1 变了”的窗口数，和补批规则一起提给负责人 [N01]。

- 理由：满批和 S0 同样大小，那里变名次才说明程序有错；末批大小不同，变名次是已知的影响 [N01]。
- 风险：末批里若有别的错，也会先被记录而不停。每窗都记了末批行数、满批和末批各变了几行、S0 前两名的概率差，事后能分开 [N01]。
- 另一种做法：一直停着，等补批规则定了再算零幅行。代价是三颗种子的零幅行都往后推 [N01]。

批了以后我做的事 [N01]：

1. 两个程序的新版装到 241（06、08）、139、133，旧版改名留着。
2. 241 上这一份 `STOP_ALL` 改名，GPU1 的零幅实例从第 1078 号窗口之后接着算。
3. 08 的等待程序改用新版启动脚本；挂的时刻仍按 CL1186 第 2 节重估。**16:30 以前没有裁定，就不挂**，因为旧版 08 也会停在这种窗口。

## 4 测试（PC，合成数据，没有读标签）

| 测试 | 结果 |
|---|---|
| 程序和段核对：末批变了接着跑并计数；满批变了停；存档里改一行能查出来 | 43 项全过 [C10] |
| 重演 13:55 的停，换新版后接着跑：停以前算好的窗口没有重算 | 6 项全过 [C11] |
| 安装和续跑脚本：在 241 现状的副本上，用这次的真实停线记录 | 12 项全过 [C12] |

改动清单见 `DIFF_*.txt`，比较的算法没有动 [N01]。测试用的程序我自己改过两处错（一处找不到模块，一处期望值写错），原始失败记录留着 [N01]。

## 5 文件

| 文件（`exec\` 下） | SHA-256 |
|---|---|
| `cl1172_r_full\v3\zero_share.py` | a7ab12e58225c8ea84c5903cf1e8dab4b8c10a3b8e55ef0b54439ee9797a6fff [C61] |
| `cl1172_r_full\v3\verify_zero_seg.py` | b81af91e817fb2526499fd6b8d0b29d0bc1c331bed6cedd2116688ebc99b4f12 [C62] |
| `cl1172_r_full\v3\DIFF_zero_share.txt` | ab38aed4a5f6f95ee154eacadb12728b57cc76f0a58d59231df812e6f09942d8 [C63] |
| `cl1172_r_full\v3\DIFF_verify_zero_seg.txt` | 8236a2efe4649ced88e95dc41ed4721dc65b1f9413f7e465f1556a9df817a633 [C64] |
| `cl1172_r_full\install4\install_r4.sh`（安装） | 4a32f1369a527a783c6785c4651084a933069cba95aa0faa43a8a1c0fe4cbc20 [C65] |
| `cl1172_r_full\install4\resume_241_r4.sh`（续跑） | 31d4077df1d7b124a25616cabd1e49832c4ca7c6244a3b749350b44731b037a7 [C66] |
| `cl1172_r_full\install4\arm_241_s08_r4.sh`（08 等待程序的启动） | ddf48b68105108cfa1a744fd2519cd899e94cc2ddb2e7e6e52f2f562f0f454ce [C67] |
| `cl1186_run\wait_pad3.py`（补量的等待程序，13:55 已起） | cb2fc0d4d14cb1f7fefa9f5bded1beb2be8d192a9a84aeaba2c3f2fb07002ccb [C68] |
| `cl1186_run\send_wait3.sh`（它的启动脚本） | d3c2a9e2167d6f23f8486b165c23f5bd6fb820ba246316e56b3223f73f1c709f [C69] |

```claims
C01 | sha | T5\cl1186_ruling_mtr_womd_keep_8_rows_and_s08_waiter\RULING_CL1186_MTR_WOMD_KEEP_8_ROWS_S08_WAITER_PAD_GPU0.md | d6759cb4f428e7eee9089008693ee54b0e67946b7d748e8c7ee182e5c014136d
C02 | sha | T5\cl1182_approval_mtr_womd_zero_r2_and_06_rows_to_241\APPROVAL_CL1182_MTR_WOMD_ZERO_R2_AND_06_ROWS_TO_241.md | b927c38af614c65008a8a89f3c6a226f9786e80aa53d0dfccdf0becdb47ed554
C03 | line | T5\cl829_mtr_formal_training_entry\exec\cl1186_run\records\LOOK_STOP_01.txt | 3 | contains "2026-12-14T13:55:46+0800 ZQ_STOP zero 06 750 1500"
C04 | line | T5\cl829_mtr_formal_training_entry\exec\cl1186_run\records\LOOK_TOP1_01.txt | 3 | contains "TOP1 full batches [46] last batch [3]"
C05 | line | T5\cl829_mtr_formal_training_entry\exec\cl1186_run\records\LOOK_TOP1_01.txt | 4 | contains "gap 3.017e-04"
C06 | line | T5\cl829_mtr_formal_training_entry\exec\cl1186_run\records\LOOK_TOP1_01.txt | 5 | contains "gap 2.953e-04"
C07 | line | T5\cl829_mtr_formal_training_entry\exec\cl1186_run\records\LOOK_TOP1_01.txt | 6 | contains "end 0.896 m ; same mode in the two batches: max 0.000154 m"
C08 | line | T5\cl829_mtr_formal_training_entry\exec\cl1186_run\records\SUM_CHECK_01.txt | 1 | contains "CHECK windows 329, V passed in 329, with N1 rows 201"
C09 | line | T5\cl829_mtr_formal_training_entry\exec\cl1186_run\records\SUM_CHECK_01.txt | 2 | contains "six modes above 1e-3 m in 24, above 1e-4 m in 76, largest 0.004818 m, Top-1 differs in 1 windows"
C10 | line | T5\cl829_mtr_formal_training_entry\exec\cl1172_r_full\records3\TEST_ZERO_R3_PC_03.txt | 44 | contains "TEST_ZERO_R2_PC ALL_PASS 43 of 43"
C11 | line | T5\cl829_mtr_formal_training_entry\exec\cl1172_r_full\records3\TEST_RESUME_PC_02.txt | 65 | contains "TEST_RESUME_PC ALL_PASS 6 of 6"
C12 | line | T5\cl829_mtr_formal_training_entry\exec\cl1172_r_full\records3\TEST_INSTALL4_PC_01.txt | 21 | contains "TEST_INSTALL_PC 12 of 12"
C61 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1172_r_full\v3\zero_share.py | a7ab12e58225c8ea84c5903cf1e8dab4b8c10a3b8e55ef0b54439ee9797a6fff
C62 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1172_r_full\v3\verify_zero_seg.py | b81af91e817fb2526499fd6b8d0b29d0bc1c331bed6cedd2116688ebc99b4f12
C63 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1172_r_full\v3\DIFF_zero_share.txt | ab38aed4a5f6f95ee154eacadb12728b57cc76f0a58d59231df812e6f09942d8
C64 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1172_r_full\v3\DIFF_verify_zero_seg.txt | 8236a2efe4649ced88e95dc41ed4721dc65b1f9413f7e465f1556a9df817a633
C65 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1172_r_full\install4\install_r4.sh | 4a32f1369a527a783c6785c4651084a933069cba95aa0faa43a8a1c0fe4cbc20
C66 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1172_r_full\install4\resume_241_r4.sh | 31d4077df1d7b124a25616cabd1e49832c4ca7c6244a3b749350b44731b037a7
C67 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1172_r_full\install4\arm_241_s08_r4.sh | ddf48b68105108cfa1a744fd2519cd899e94cc2ddb2e7e6e52f2f562f0f454ce
C68 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1186_run\wait_pad3.py | cb2fc0d4d14cb1f7fefa9f5bded1beb2be8d192a9a84aeaba2c3f2fb07002ccb
C69 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1186_run\send_wait3.sh | d3c2a9e2167d6f23f8486b165c23f5bd6fb820ba246316e56b3223f73f1c709f
N01 | nocode | 执行方的建议、安排、做法说明、请求、没有做的事，以及由表中数得到的推断
```
