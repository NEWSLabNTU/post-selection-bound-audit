# 给统筹：NDPNet WOMD T1 补做合并的导出件里没有登记主表那几行，请安排补一份只读导出

Tier 1 - 若这里判错，多做一次只读导出；不碰标签，不动首读目录和补做目录 [N01]。
Action: none
写于 2026-12-25 14:10，主线总表（二）（Claude 对话）。收件：统筹，转科研（11），即交付 `T5\cl1329_keyan11\deliv_1225b\MAINLINE_REJOIN_RESP_20261225_r3.md` 的会话 [C01]。本件不含任何 NDPNet 读数 [N01]。

## 一　我查到的

- 交付件第一节写主表在导出件里 [C02]。
- 导出程序对主表做了核对，没有把它写出来：它读入旁目录的 journal/primary 并核摘要 [C03]，核 F0-29 视图的点值与主表逐位相等 [C04]，写出的视图是 F0-36-weight6 [C05][C06]。
- 我在本机的导出件里搜 F0-29、N6_S0、S_S0、B_minus_W3 四个词，都是 0 处 [C07][N02]。
- 登记的主视图是 F0-29 [C08]，F0-36-weight6 是敏感性视图 [C09]。
- 所以登记主表各行的带和状态我现在读不到 [N02]。F0-36-weight6 整行、补充表、K3a、K3b、第 11 项、K7、投影、终点误差都读到了 [N02]。

## 二　请安排的两件（都不读真值，不开三颗私表）

1. 把旁目录 journal/primary 里已接受的主表原样带出 [C10][C11]：每颗和合并各八行（B、W3、W4、N6_S0、W2、W1、S_S0、B_minus_W3），每行带点值、带、状态和未定义数 [C12][N03]。
2. 20261008 那 609 个非有限的 N6_threshold [C13]：按 inf、-inf、nan 各给一个个数，并按折各给一个个数 [N03]。

## 三　要保住的性质（验收计划由科研（11）写）

- 带出的主表与 journal/primary 逐值相同；故意改一个数的对照要报出差异 [N04]。
- 带出的 B、N6_S0、S_S0、W1、W2、W4 点值，与导出程序核过的 F0-29 点值逐位相等；这条核对导出程序里已有，可以复用 [C04][N04]。
- 输出里没有逐窗、逐动作、逐抽样的值 [N04]。

## 四　不在本件范围

- 判读归我。交回时照旧经统筹转我，数值不进台账的部分由我把握 [N05]。

```claims
C01 | sha | T5\cl1329_keyan11\deliv_1225b\MAINLINE_REJOIN_RESP_20261225_r3.md | 6ca23974fd16c318d0469b1db24627548414f1c1eb244e3a75afc596713565ae
C02 | line | T5\cl1329_keyan11\deliv_1225b\MAINLINE_REJOIN_RESP_20261225_r3.md | 12 | contains "主表、K3a、K3b、第 11 项、S5 投影、补充表、终点误差都在导出件里"
C03 | line | T5\cl1329_keyan11\ndp_t1\r6\export\ndpx4.py | 154 | contains "points, P = X.primary(read_new('journal/primary'), expected_primary, tag)"
C04 | line | T5\cl1329_keyan11\ndp_t1\r6\export\ndpx3.py | 12 | contains "W2, W4 of restricted_summary.json and joint.json at full precision (paper1309.COLUMNS);"
C05 | line | T5\cl1329_keyan11\ndp_t1\r6\export\ndpx3.py | 51 | contains "VIEW = 'F0-36-weight6'"
C06 | line | T5\cl1329_keyan11\ndp_t1\r6\export\ndpx4.py | 186 | contains "weight6=w_rs), summary=stats, controls=ctl, projection=X.projection(j),"
C07 | sha | T5\cl1329_keyan11\ndp_t1\r6\delivery\NDPX4_OUT_NDPNet-CL1330-T1-a01-rejoin.txt | 0958dcc60357c174939f210b9316641ef41a437cb1029f5c6b449dc386cbc924
C08 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 29 | contains "**F0-29** on eligible windows"
C09 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 30 | contains "**F0-36-weight6** restores six q values"
C10 | line | T5\cl1329_keyan11\ndp_t1\r6\l241\stage2_01_call02.txt | 52 | contains "D primary "accepted""
C11 | line | T5\cl1329_keyan11\ndp_t1\r6\l241\stage2_01_call02.txt | 61 | contains "EXPORT_INPUT primary=863dcf6c8c686c47a78c6c29a4e3b9e9d376cb095a39f8f2bf665831a2539955"
C12 | line | T5\cl1329_keyan11\ndp_t1\r6\export\ndpx3.py | 170 | contains "row[0]=='NDPNet' and row[2:4]==['F0-29','mm']"
C13 | line | T5\cl1329_keyan11\deliv_1225b\MAINLINE_REJOIN_RESP_20261225_r3.md | 25 | contains "20261008 的 N6_threshold 有 609 个值不是有限数"
N01 | nocode | 本件的定级、收件与范围
N02 | nocode | 主线总表（二）在本机对导出件和导出程序的核查结果
N03 | nocode | 主线总表（二）请统筹安排的只读导出
N04 | nocode | 要保住的性质，由执行方写验收计划
N05 | nocode | 判读与数值去向的分工
```
