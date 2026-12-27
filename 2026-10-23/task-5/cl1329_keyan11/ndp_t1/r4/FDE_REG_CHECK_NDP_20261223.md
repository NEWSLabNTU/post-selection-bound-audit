# NDPNet 终点误差：程序对照已签登记页

Tier 3 - 若程序与登记页不符而没在首读前查出，五项终点误差会按错的定义写出，读后补不回；首读前都能改 [N01]。
Action: none

科研（11），Claude Code。2026-12-23 11:37，台北时间。负责人 11:33 签了登记页，要求程序照这一页写，不符的在首读前报告 [C01][C02]。对照的程序是入口第 4 版的终点误差模块 fde33.py [C03] 和导出程序 ndpx2.py [C04]。只读代码和本机已有的验收结果，没有新跑程序，没有连服务器。

**结论：fde33 与登记页没有不符之处。** 登记页第 2 节第 3 条（W4_FDE、W2_FDE 只算主先验视图 F0-29）在代码里成立：模块只截 F0-29 那一次拟合 [C05]，并逐窗核对截到的拟合就是行里 F0-29 的值 [C06]；权重 6 视图没有终点误差。**签字记录 082df4f1… 我没有核**：转话没给路径，登记页所在目录里没有这个文件。

| 登记页 | 要求 | 程序里 | 结果 |
|---|---|---|---|
| 第 1 节、第 2 节第 2 条 | 第 30 帧（原始第 50 帧），毫米 | 第 30 帧取下标 29 [C07]；误差乘 1000 | 相符 |
| 第 2 节第 1 条 | Top-1 是存储分数的第一个最大值 | 每个动作 30 帧的平均距离须等于读本自己的 action_ade [C08]，读本的 Top-1 即合同所定 | 相符 |
| 第 1 节 E、H、Hdel；H 与 Hdel 按 FDE 重挑 | 用登记的 items18 函数，把 ADE 换成 FDE | cl152_quantities 用 FDE 作输入 [C09] | 相符 |
| 第 1 节 W4、W2；沿用 ADE 上的选择 | W4 = FDE(C) − FDE(N6)，W2 = FDE(N6) − FDE(S) | 第 141 行 [C10]；C、N6、S 由读本已打分的预测重建并逐窗核对增益 | 相符 |
| 第 2 节第 3 条 | W4_FDE、W2_FDE 只算 F0-29 | 见上 [C05][C06] | 相符 |
| 第 2 节第 5 条 | E、H、Hdel 三颗都算；W4、W2 只算过门的颗 | 过门才加两列 [C11][C12] | 相符 |
| 第 2 节第 5 条 | 未过门的颗只存档、不解读、不合并 | 合并只取过门的颗 [C13]；合并文件里该颗标“failed: archived, not interpreted” [C14]，该文件在受限目录 | 相符 |
| 第 2 节第 6 条 | 至少两颗过门才合并；两颗时标三中二 | [C13][C15] | 相符 |
| 第 3 节 | 每颗：点值、毫米、窗数、场景间标准误 | 登记的 endpoints.scene_summary [C16] | 相符 |
| 第 3 节 | 每颗存共用抽样矩阵前 2,000 行的重抽样均值 | [C07][C17] | 相符 |
| 第 3 节 | 合并带：过门颗的重抽样均值取平均，再取 0.025、0.975 分位 | 第 208 行 [C18] | 相符 |
| 第 3 节 | 各颗与合并一步须是同一份有序窗口清单，否则不出合并点和带，写明原因，各颗的值保留 | [C19] | 相符 |
| 第 3 节 | 合并行有点值、毫米、支持数、带，没有标准误 | 合并行只有 point、ci95、support、unit | 相符 |
| 第 5 节 | 不写单窗、单动作的 FDE | 只写聚合；验收里拒过加回一列的情形 [C20] | 相符 |
| 第 5 节 | 重抽样均值只留在颗的私有记录，不进合并文件，不导出 | 合并文件去掉 replicates [C14]；导出在自造数据上拒过带 replicates 的合并文件 [C21] | 相符 |
| 第 5 节 | 窗数不超过 4 的格，点值、标准误、重抽样均值都不出 | [C17][C22] | 相符 |
| 第 5 节 | 这一步出错不改别的产物，不要求再读 | 模块从不向读本抛错；验收里人为出错，主表照常 [C20] | 相符 |

**与登记页无关、但要说明的一处（导出程序）。** ndpx2 只在三颗都过门时导出 [C23]；若有一颗没过门，它整份不出（只报字段名），不会把未过门那颗的值打出来，所以不违背登记页第 2 节第 5 条。但三中二时就拿不到导出，要在读后另写。导出只读盘上文件，不读标签，读后补写不费读取；首读前若有时间，我会改成能处理三中二。

```claims
C01 | sha | T5\cl1339_ndp_womd_fde_registration\REGISTRATION_SUPPLEMENT_NDPNET_WOMD_FDE_20261223.md | 69467957e9a2f6f94063384e8cbda8bc203d3ee906207cff0cbde4263a3c71c4
C02 | line | T5\cl1329_keyan11\ORDER_OWNER_FDE_REG_SIGNED_20261223.md | 3 | contains "程序照这一页写，不符时以这一页为准，并在首读前报告"
C03 | sha | T5\cl1329_keyan11\ndp_t1\r4\entry32\fde33.py | cb9293281c3e3270f6d00cdaeaa3485ae65e76924a0f78d9f3d36fa54a18a1a4
C04 | sha | T5\cl1329_keyan11\ndp_t1\r4\export\ndpx2.py | 32eb94303b49fc8b0c983c26f7261e09b2f0ea8007e8decbcefdd9f4e5b51fd9
C05 | line | T5\cl1329_keyan11\ndp_t1\r4\entry32\fde33.py | 59 | contains "VIEW = 'F0-29'"
C06 | line | T5\cl1329_keyan11\ndp_t1\r4\entry32\fde33.py | 150 | contains "need(v['C_eval'] == float(res.baseline[i]) and v['N6'] == float(res.totals["
C07 | line | T5\cl1329_keyan11\ndp_t1\r4\entry32\fde33.py | 56 | contains "FRAME, REPLICATES = 29, 2000"
C08 | line | T5\cl1329_keyan11\ndp_t1\r4\entry32\fde33.py | 105 | contains "for k in range(len(D)):"
C09 | line | T5\cl1329_keyan11\ndp_t1\r4\entry32\fde33.py | 108 | contains "q = I18.cl152_quantities(J, J, J, kind, None, int(L[i]))"
C10 | line | T5\cl1329_keyan11\ndp_t1\r4\entry32\fde33.py | 141 | contains "out[i] = f(eC) - f(eN), f(eN) - f(eS)"
C11 | line | T5\cl1329_keyan11\ndp_t1\r4\entry32\fde33.py | 168 | contains "if passed:"
C12 | line | T5\cl1329_keyan11\ndp_t1\r4\entry32\fde33.py | 169 | contains "X = np.column_stack((X, pairs(cap, rows, frame)))"
C13 | line | T5\cl1329_keyan11\ndp_t1\r4\entry32\fde33.py | 225 | contains "passers = [s for s in SEEDS if docs.get(s) and docs[s].get('gate') == 'passed']"
C14 | line | T5\cl1329_keyan11\ndp_t1\r4\entry32\fde33.py | 226 | contains "keep = lambda s, d: dict({k: v for k, v in d.items() if k not in ('replicates', 'columns')},"
C15 | line | T5\cl1329_keyan11\ndp_t1\r4\entry32\fde33.py | 230 | contains "label=TWO if len(passers) == 2 else None,"
C16 | line | T5\cl1329_keyan11\ndp_t1\r4\entry32\fde33.py | 173 | contains "cells = {k: EP.scene_summary(x, n) for k, x in zip(EP.NATIVE + EP.PAIRS, X.T)}"
C17 | line | T5\cl1329_keyan11\ndp_t1\r4\entry32\fde33.py | 176 | contains "replicates=[] if n <= C.SUPPRESS_AT else ["
C18 | line | T5\cl1329_keyan11\ndp_t1\r4\entry32\fde33.py | 208 | contains "out[k]['ci95'] = np.quantile(x, [.025, .975]).tolist()"
C19 | line | T5\cl1329_keyan11\ndp_t1\r4\entry32\fde33.py | 243 | contains "category='window_lists_differ'"
C20 | line | T5\cl1329_keyan11\ndp_t1\r4\check_fde33_r2_run01.txt | 62 | contains "RESULT: PASS (60 checks, 0 failed)"
C21 | line | T5\cl1329_keyan11\ndp_t1\r4\export\test_ndpx_02_run01.txt | 29 | contains "RESULT: PASS"
C22 | line | T5\cl1329_keyan11\ndp_t1\r4\entry32\fde33.py | 192 | contains "if n <= C.SUPPRESS_AT:"
C23 | line | T5\cl1329_keyan11\ndp_t1\r4\export\ndpx2.py | 149 | contains "body['passing']==list(map(int,SEEDS))"
N01 | nocode | 定级理由：终点误差只在首读里算一次
```
