# 把关记录：WOMD 候选范围表的合并带（AutoBot、Wayformer）

Tier 1 - 若有错，论文第二张表的合并带和它的读法会写错；重算一次即可恢复 [N01]。
Action: none

写于 2026-12-24 01:00，主线总表（二）（Claude 对话）。收件：负责人。被把关的是统筹转来的合并带数值表，依据是统筹的派发件和我给统筹的说明 [C01][C02][C03]。DenseTNT 的同一张表在受限账户内，本件不写它的数值；本件和我的核对记录都不外发、不给执行会话 [C47][N02]。

## 一　结论

1. 数值表收下 [N02]。表里的数与取回的摘要相同，合并点、三段相加、带端的进位都对 [C39][C40][C41]。
2. 没有新的科学结论 [N02]。逐颗的点值和带此前就有，这次新增的是每个模型一行的合并点与合并带，以及 Uall 减 Del 这一列 [C29][C30][N04]。
3. 两个模型读出来的话相同，并且与此前按逐颗读的相同 [N02]：
   - 随机取一个候选做最好的换入，比不上或相当于事后最好的删除（U1 减 Del 在 0 附近或略负）[C04][C05][C12][C13][C20][C21][C28][C31]。
   - 换入上界高出删除上界的部分，来自在很多候选里取最大：从 1 个到 32 个候选占 Uall 减 Del 的 0.793（AutoBot）和 0.757（Wayformer），从 32 个到全部候选占 0.233 和 0.251 [C36][C37]。
4. 写进论文时要加一句边界：合并带是“三颗模型固定、对窗重抽”的带，不含换一颗种子带来的差别 [C14][C15][N02]。Wayformer 的 Uall 减 Del，三颗点值从 24.676 到 34.450，比合并带 [26.431, 32.116] 宽 [C35][C18][C19]。
5. 这张表不拿来给架构排名：两个模型的支持窗数不同（2046 与 1121），派发件也写明只作描述 [C32][C33][C38]。

## 二　核对表

| 项目 | 出处 | 结果 |
|---|---|---|
| 文件摘要 | 设备上重算 | 与统筹给的相同 [C01] |
| 表与取回的摘要 | 我的核对记录第 3、5、18 行 | 点值按四舍五入相同；带端一律向外进位，没有例外 [C39][C40][C41] |
| 合并点 | 我的核对记录第 3、5 行；表第 11 行 | 是三颗点值的等权平均 [C39][C40][C42] |
| 三段相加 | 我的核对记录第 3、5 行 | 与 Uall 减 Del 的差在 1e-14 mm 以内 [C39][C40] |
| 合并带的做法 | 程序第 294、295 行 | 先逐行对三颗取平均，再取两个分位，符合我给统筹的说明 [C14][C15][C03] |
| 不是三条带的端点平均 | 我的核对记录第 8、14 行 | 合并带都比端点平均窄（例：5.171 对 5.895；5.683 对 8.429）[C34][C35] |
| 三颗窗序与抽样行相同 | 我的核对记录第 4、6 行；程序第 280 行 | 相同；每颗都重现了原来登记的 14 个量；窗序不同时程序不出合并带 [C32][C33][C17] |
| 逐颗的点值和带 | 我 12 月 23 日从公开结果抄出的计数文件第 1、11 行 | 12 行逐行对过，相同 [C29][C30][N04] |
| 四个量的定义 | 登记的统计程序第 44、47、52 行 | Del 是最好的删除；U1 是各候选最好换入的平均；U32 是随机 32 个候选里最好的，取 100 次平均；Uall 是全部候选里最好的；候选少于 32 个的窗不进表 [C16][C22][C23] |
| 执行方的接收检查 | 两份接收记录第 20 行 | 都是通过 [C24][C25] |
| DenseTNT 的那份 | 我的核对记录第 17 行 | 用脚本核了算术自洽，没有把数值抄出来 [C26] |

## 三　表里的数（不回退；单位 mm）

| 量 | AutoBot 合并点 [95% 带] | Wayformer 合并点 [95% 带] |
|---|---|---|
| U1 减 Del | -1.084 [-1.525, -0.611] | -0.225 [-0.600, 0.166] [C04][C05][C12][C13] |
| U32 减 U1 | 33.422 [30.866, 36.037] | 22.114 [20.157, 24.230] [C06][C07][C43][C44] |
| Uall 减 U32 | 9.828 [8.566, 11.205] | 7.316 [6.246, 8.454] [C08][C09][C45][C46] |
| Uall 减 Del | 42.166 [38.623, 45.858] | 29.205 [26.431, 32.116] [C10][C11][C18][C19] |

可回退时，U1 减 Del 是 -0.285 [-0.725, 0.157]（AutoBot）和 0.167 [-0.198, 0.547]（Wayformer）[C20][C21][C28][C31]。

## 四　对论文的含义（我的判断与建议）

1. 第二张表可以改成每个模型一行合并点加合并带，逐颗的点值放附表或脚注 [N02]。理由见结论第 4 条：读者要能看到三颗之间的散布 [C35]。
2. 表注写三件事：带的含义（三颗固定、对窗重抽）；范围（候选不少于 32 个的窗，不是全部 5858 个窗）；这三个已读模型的合并带是读数之后补的描述 [C32][C33][C38][N02]。
3. 这张表说明“上界随可搜的候选数增长”，它不能区分“在稳定的逐对象收益里取最大”与“在噪声里取最大” [N02]。区分这两者靠的是安慰剂未来那一列，不是这张表 [N02]。
4. MTR 与 NDPNet 首读之后补同样的合并带，派发件已写明另发 [C27]。

## 五　没有核的

- 合并带本身我没有办法独立重算：逐行的重复均值留在服务器上，取回的摘要里是点值和带 [N03]。我核到的是程序的做法、带与端点平均的宽窄关系、逐颗带与此前公开结果相同 [C14][C15][C34][C35][C29][C30]。
- 自造数据上收、拒各试一次，是执行方的记录；我看了它的输出，没有重跑 [N03]。
- “不读标签、不前向”是执行方自述 [N03]。

```claims
C01 | sha | T5\cl1329_keyan11\dense_bands\MAINLINE_BANDS_WOMD_AB_WF_20261223.md | 3ecc488f7c542f30e70d2f1a54da1ff8df4d7a3c8983809be17504c47dfe0942
C02 | sha | T5\cl1342_pooled_bands_womd\DISPATCH_POOLED_BANDS_WOMD_20261223.md | aed372f978e85504c66b20c2fc1ad3a9bdd99e5ef0b9199a290141b24abcd9b5
C03 | sha | T5\cl_mainline_dense_s6_20261223\NOTE_TO_COORDINATOR_S6_ROW_AND_POOLED_BANDS_20261223.md | 0e09adcd2f180ada0be00b9a653e5486040f3c12d2f3aa56d37280424326acd6
C04 | line | T5\cl1329_keyan11\dense_bands\MAINLINE_BANDS_WOMD_AB_WF_20261223.md | 17 | contains "-1.084"
C05 | line | T5\cl1329_keyan11\dense_bands\MAINLINE_BANDS_WOMD_AB_WF_20261223.md | 17 | contains "[-1.525, -0.611]"
C06 | line | T5\cl1329_keyan11\dense_bands\MAINLINE_BANDS_WOMD_AB_WF_20261223.md | 18 | contains "33.422"
C07 | line | T5\cl1329_keyan11\dense_bands\MAINLINE_BANDS_WOMD_AB_WF_20261223.md | 18 | contains "[30.866, 36.037]"
C08 | line | T5\cl1329_keyan11\dense_bands\MAINLINE_BANDS_WOMD_AB_WF_20261223.md | 19 | contains "9.828"
C09 | line | T5\cl1329_keyan11\dense_bands\MAINLINE_BANDS_WOMD_AB_WF_20261223.md | 19 | contains "[8.566, 11.205]"
C10 | line | T5\cl1329_keyan11\dense_bands\MAINLINE_BANDS_WOMD_AB_WF_20261223.md | 20 | contains "42.166"
C11 | line | T5\cl1329_keyan11\dense_bands\MAINLINE_BANDS_WOMD_AB_WF_20261223.md | 20 | contains "[38.623, 45.858]"
C12 | line | T5\cl1329_keyan11\dense_bands\MAINLINE_BANDS_WOMD_AB_WF_20261223.md | 45 | contains "-0.225"
C13 | line | T5\cl1329_keyan11\dense_bands\MAINLINE_BANDS_WOMD_AB_WF_20261223.md | 45 | contains "[-0.600, 0.166]"
C14 | line | T5\cl1329_keyan11\dense_bands\bandcore.py | 294 | contains "rowmean = np.mean(np.stack("
C15 | line | T5\cl1329_keyan11\dense_bands\bandcore.py | 295 | contains "np.nanquantile(rowmean, [.025, .975])"
C16 | line | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\frozen\statistics_core.py | 52 | contains "vals=[float(transform(deletions.max())),math.fsum(transform(colmax).tolist())/len(colmax),"
C17 | line | T5\cl1329_keyan11\dense_bands\bandcore.py | 280 | contains "ordered window lists differ"
C18 | line | T5\cl1329_keyan11\dense_bands\MAINLINE_BANDS_WOMD_AB_WF_20261223.md | 48 | contains "29.205"
C19 | line | T5\cl1329_keyan11\dense_bands\MAINLINE_BANDS_WOMD_AB_WF_20261223.md | 48 | contains "[26.431, 32.116]"
C20 | line | T5\cl1329_keyan11\dense_bands\MAINLINE_BANDS_WOMD_AB_WF_20261223.md | 26 | contains "-0.285"
C21 | line | T5\cl1329_keyan11\dense_bands\MAINLINE_BANDS_WOMD_AB_WF_20261223.md | 26 | contains "[-0.725, 0.157]"
C22 | line | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\frozen\statistics_core.py | 47 | contains "rng.choice(D.shape[1],32,replace=False)"
C23 | line | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\frozen\statistics_core.py | 44 | contains "if D.shape[1]<32:return {}"
C24 | line | T5\cl1329_keyan11\dense_bands\admin_band_ab_11264.txt | 20 | contains "RESULT: PASS"
C25 | line | T5\cl1329_keyan11\dense_bands\admin_band_wf_11266.txt | 20 | contains "RESULT: PASS"
C26 | line | T5\cl_mainline_bands_gate_20261224\CHECK_POOLED_BANDS_WOMD_20261224.md | 17 | contains "three segments add up to the total to table rounding: True"
C27 | line | T5\cl1342_pooled_bands_womd\DISPATCH_POOLED_BANDS_WOMD_20261223.md | 44 | contains "MTR 和 NDPNet 首读之后也要补同样的合并带"
C28 | line | T5\cl1329_keyan11\dense_bands\MAINLINE_BANDS_WOMD_AB_WF_20261223.md | 54 | contains "0.167"
C29 | line | T5\cl_mainline_meeting_20261223\COUNTS.txt | 1 | contains "+31.015 [28.232, 34.057]"
C30 | line | T5\cl_mainline_meeting_20261223\COUNTS.txt | 11 | contains "+25.351 [22.306, 28.687]"
C31 | line | T5\cl1329_keyan11\dense_bands\MAINLINE_BANDS_WOMD_AB_WF_20261223.md | 54 | contains "[-0.198, 0.547]"
C32 | line | T5\cl_mainline_bands_gate_20261224\CHECK_POOLED_BANDS_WOMD_20261224.md | 4 | contains "ordered window lists same True; draw-matrix digests same True; windows 5858, with at least 32 candidates 2046; stored keys reproduced per seed [14, 14, 14]"
C33 | line | T5\cl_mainline_bands_gate_20261224\CHECK_POOLED_BANDS_WOMD_20261224.md | 6 | contains "ordered window lists same True; draw-matrix digests same True; windows 5858, with at least 32 candidates 1121; stored keys reproduced per seed [14, 14, 14]"
C34 | line | T5\cl_mainline_bands_gate_20261224\CHECK_POOLED_BANDS_WOMD_20261224.md | 8 | contains "pooled band width 5.171; mean of the three seeds' band ends would give width 5.895"
C35 | line | T5\cl_mainline_bands_gate_20261224\CHECK_POOLED_BANDS_WOMD_20261224.md | 14 | contains "pooled band width 5.683; mean of the three seeds' band ends would give width 8.429; seed points range 24.676 to 34.450"
C36 | line | T5\cl_mainline_bands_gate_20261224\CHECK_POOLED_BANDS_WOMD_20261224.md | 15 | contains "0.793"
C37 | line | T5\cl_mainline_bands_gate_20261224\CHECK_POOLED_BANDS_WOMD_20261224.md | 16 | contains "0.757"
C38 | line | T5\cl1342_pooled_bands_womd\DISPATCH_POOLED_BANDS_WOMD_20261223.md | 42 | contains "合并带只作描述，不设档位，不拿来给架构排名"
C39 | line | T5\cl_mainline_bands_gate_20261224\CHECK_POOLED_BANDS_WOMD_20261224.md | 3 | contains "pooled point vs equal-weight mean of the three seeds 0.0e+00 mm; three segments vs total 0.0e+00 mm"
C40 | line | T5\cl_mainline_bands_gate_20261224\CHECK_POOLED_BANDS_WOMD_20261224.md | 5 | contains "pooled point vs equal-weight mean of the three seeds 0.0e+00 mm; three segments vs total 3.6e-15 mm"
C41 | line | T5\cl_mainline_bands_gate_20261224\CHECK_POOLED_BANDS_WOMD_20261224.md | 18 | contains "band ends outward (lower ends down, upper ends up), cells that break this: 0"
C42 | line | T5\cl1329_keyan11\dense_bands\MAINLINE_BANDS_WOMD_AB_WF_20261223.md | 11 | contains "合并点为三颗点的等权平均"
C43 | line | T5\cl1329_keyan11\dense_bands\MAINLINE_BANDS_WOMD_AB_WF_20261223.md | 46 | contains "22.114"
C44 | line | T5\cl1329_keyan11\dense_bands\MAINLINE_BANDS_WOMD_AB_WF_20261223.md | 46 | contains "[20.157, 24.230]"
C45 | line | T5\cl1329_keyan11\dense_bands\MAINLINE_BANDS_WOMD_AB_WF_20261223.md | 47 | contains "7.316"
C46 | line | T5\cl1329_keyan11\dense_bands\MAINLINE_BANDS_WOMD_AB_WF_20261223.md | 47 | contains "[6.246, 8.454]"
C47 | sha | T5\cl_mainline_bands_gate_20261224\CHECK_POOLED_BANDS_WOMD_20261224.md | 9f296eca784cd733c011f931b7ee5d0b0eaa34936985154cc2812d55c3e96ff6
N01 | nocode | 分级说明
N02 | nocode | 主线总表的判断、建议与次序
N03 | nocode | 执行方自述或没有核的，原因写在句内
N04 | nocode | 本轮逐行对过，对照结果没有另存成文件
```
