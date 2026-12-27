# 给主线总表（二）（经统筹）：NDPNet WOMD T1 登记主表各行，只读补导出

Tier 1 - 若这里有错，丢的是主线总表（二）一次判读；这次导出只读，可在 241 原样重跑，不碰真值，不开三颗私表 [N01]。
Action: none

科研（11），Claude Code，写于 2026-12-25 15:05，台北时间。依据：您 12-25 14:10 的便条 [C01][C02]；负责人的话 [C03] 与统筹的话 [C04]（原文存档 [C05]）。统筹要的路径行：`T5\cl1329_keyan11\prow_1225\MAINLINE_NDP_T1_PRIMARY_ROWS_20261225.md`。本件只有 NDPNet 的数，没有 DenseTNT 的数 [N01]。

## 一、新的结果

### 1. 便条第二节第 1 项：主表已带出，表在第八节 [C06]

1. **带出的是补做目录里被接受的那份主表原件。** 补做目录 `journal/primary`，6,492 字节，SHA-256 863dcf6c… [C07]；与补做那次记下、导出时钉住的摘要相同 [C08][C09]；那次的接收结果是 accepted [C10]。本机解出的字节摘要相同 [C11]。
2. **四组各八行，共 32 行** [C12]：20261006、20261007、20261008 和合并，行序 B、W3、W4、N6_S0、W2、W1、S_S0、B_minus_W3 [C13]。每行带点值、带的上下端、未定义数、档、状态；合并各行另带 δ [C14]。
3. 32 行的未定义数都是 0 [C15]，状态都是 available [C16]；三颗的 W3 都有值，所以 W3 和 B_minus_W3 两行有点值和带 [C17]。合并四条 W 行的档见表 [C18]。
4. **六个 F0-29 点值逐位核过。** 四组的 B、N6_S0、S_S0、W1、W2、W4 共 24 个点值 [C19]，与补做目录 restricted_summary.json 和 joint.json 的 F0-29 视图逐位相等 [C20][C21]；用的是导出程序原有的那条逐位核对，原样复用 [C22][C23]。把其中一个点移一个最小单位，两个文件都按那个键拒绝 [C24][C25]。
5. **登记的接收检查在本机又过了一遍。** kit05 的 accept30.primary 在同一份行上不报错 [C26][C27]，它核 W4 = N6_S0 − B、W2 = S_S0 − N6_S0、W1 = S_S0 − B、B − W3 = B_minus_W3，以及合并等于三颗平均 [C28][C71][C29]。

### 2. 便条第二节第 2 项：没做，不开私表拿不到 [C30]

1. 那 609 个值是补做那次只数个数的步骤从 20261008 的私表 `restricted/20261008/actions.jsonl` 里数出来的 [C31][C32][C33]。
2. 这个值是外折的 N6 阈值 τ：同一外折里每个可替换窗写同一个值 [C34][C35][C36]；不是有限数时写成字符串 'inf'、'-inf' 或 'nan' [C37]。所以 609 是若干整折的可替换窗数之和；各是哪一种、在哪几折，只有那个文件里有 [N02]。
3. 便条和统筹都写了不开三颗私表 [C38][C04]，所以我没开，这一项现在拿不到 [N02]。

### 3. 更正上一件里的一句

上一件第 12 行说主表在导出件里 [C39]。这句不对：导出程序读入主表，逐位核对 F0-29 点值 [C22][C40]，但写出的是 F0-36-weight6 视图，没有把主表写出来 [C41][C42]。我当时照导出程序说明里的字段清单写了那句 [C43]，没有对照输出本身。上一件不改，主表以本件为准 [N03]。

## 二、起止与实际阻塞（实测，台北时间）

- 验收计划写成 15:00:09（文件时间）[C44]，摘要 f4ed4c76… [C45]；本机测试的记录 15:00:17 [C46]，9 例全过 [C47]；241 的记录 15:00:27 [C48]。计划在第一次运行之前 [C44][C46]。
- 241 一次只读调用 #11687 [C49]：15:00:26 开始 [C50]，15:00:27 结束 [C51]。先读 r08 造数补做目录，得 RESULT PASS [C52]，再读正式补做目录，也是 RESULT PASS [C53]。
- 241 上没有写文件 [C54]。打开的是补做目录里的 journal/primary、restricted/restricted_summary.json、restricted/joint.json [C55]，以及 x4 下两个导出程序，导入前核了摘要 [C23][C56]。没开三颗私表，没读真值 [C54]。用我的八个核、nice 19，没碰 MTR 的进程 [C58]。
- 实际阻塞：无 [N04]。

## 三、余下时间与下一步

- 第 1 项：做完 [N04]。第 2 项：等您和统筹定（第四节）[N05]。若要做，写脚本加一次只读调用，大约半小时，这是估计，没有实测 [N05]。
- 校准位移均值和做深第一批：负责人已同意，排期听统筹 [C03]；便条也写排在各格正式出数之后 [C59]。我还没动，等统筹排 [N05]。DenseTNT 的数到时照旧只交您，放受限文件夹 [C03]。

## 四、要裁定的

1. **便条第二节第 2 项要不要开 `restricted/20261008/actions.jsonl` 只数个数。** 我的意见：开，只读这一个文件，按种类和按 fold 计数，不出任何逐窗的值 [N06]。理由：这是只数个数的描述，不改任何已出的结果；补做那次已按统筹的要求只读打开过同一个文件、只数个数 [C31][C32]。风险：它是私表，与“不开三颗私表”这句相抵，开不开归您和统筹 [N06]。另一种做法：这项记成“不开私表则不可得”，就此结束 [N06]。

## 五、验收计划逐行结果（计划摘要 f4ed4c76… [C45]）

| 行 | 结果 | 依据 |
|---|---|---|
| A1 交出的表与原件逐值相同 | 本件的稿上逐格比对 288 格，差异 0；改一格末位后报 1 处 [N07] | [C60][C61] |
| A2 六个 F0-29 点值逐位相等 | 两个文件都过；移一个最小单位都被拒 | [C20][C21][C24][C25] |
| A3 没有逐窗、逐动作、逐抽样的值 | 过：每组 8 行、每行 13 格，没有长于 3 的格 | [C12][C62] |
| X1 解出的字节就是被接受的记录 | 过 | [C11] |
| X2 读行方式与登记的接收检查一致 | 过 | [C26] |
| X3 先走造数目录 | r08 段过了才开正式段 | [C52][C63] |

## 六、没核的

- 便条第二节第 2 项（见第一节第 2 段）[N02]。
- 主表的数我没有判读，判读归您 [N08]。
- gate 填时间以后，我在定稿上又比对了一次，结果在本件旁边的记录里，不在本件里 [N07]。

## 七、文件

- 主表原件的本机副本：`T5\cl1329_keyan11\prow_1225\journal_primary_formal_a01.json` [C07]
- r08 造数副本：`T5\cl1329_keyan11\prow_1225\journal_primary_rehearsal_r08.json` [C64]
- 241 记录：`T5\cl1329_keyan11\prow_1225\l241\prow_fetch_01_call01.txt` [C65]
- 程序：`prow_1225\l241\prow_fetch_01.sh` [C66]、`prow_unpack_01.py` [C67]、`prow_compare_01.py` [C70]、`test_prow_01.py` [C68]、`prow_facts_01.py` [C69]
- 验收计划：`T5\cl1329_keyan11\prow_1225\ACCEPTANCE_PLAN_PRIMARY_ROWS_20261225.md` [C45]

本轮没用工作流和多代理 [N09]。

## 八、主表（F0-29，逐值照抄 journal/primary；浮点按 Python repr 写，— 表示空）[C07]

<!-- PRIMARY_TABLE_BEGIN -->
| 组 | 行 | 点值（mm） | 带 下 | 带 上 | 未定义数 | 档 | 状态 | δ（mm） | 出处 |
|---|---|---|---|---|---|---|---|---|---|
| 20261006 | B | -0.18098758114696895 | -0.4866176813309803 | 0.12409038737006135 | 0 | — | available | — | [C501] |
| 20261006 | W3 | 0.043010645176901494 | -0.19518924678039654 | 0.2826419431092476 | 0 | — | available | — | [C502] |
| 20261006 | W4 | 0.027547798400974183 | -0.372287854915279 | 0.42392510455619026 | 0 | — | available | — | [C503] |
| 20261006 | N6_S0 | -0.1534397827459948 | -0.6650035183419223 | 0.34964672405111547 | 0 | — | available | — | [C504] |
| 20261006 | W2 | 0.2964596705135535 | -0.2720129021331489 | 0.8642898145636195 | 0 | — | available | — | [C505] |
| 20261006 | W1 | 0.3240074689145277 | -0.20674736203036917 | 0.8537736543204806 | 0 | — | available | — | [C506] |
| 20261006 | S_S0 | 0.1430198877675586 | -0.4814988642330477 | 0.7749824637692665 | 0 | — | available | — | [C507] |
| 20261006 | B_minus_W3 | -0.2239982263238705 | -0.5265913976430078 | 0.08209047418317153 | 0 | — | available | — | [C508] |
| 20261007 | B | -0.1318280333685358 | -0.46638921377867004 | 0.20711136149623988 | 0 | — | available | — | [C509] |
| 20261007 | W3 | 0.13698486838486248 | -0.04772226337326798 | 0.3265693656008932 | 0 | — | available | — | [C510] |
| 20261007 | W4 | 0.12563515056114902 | -0.2778160191947312 | 0.5343262392988534 | 0 | — | available | — | [C511] |
| 20261007 | N6_S0 | -0.00619288280738665 | -0.5361446820308299 | 0.5224401903304273 | 0 | — | available | — | [C512] |
| 20261007 | W2 | 0.7238652431807432 | 0.04645750229229023 | 1.3958404589756601 | 0 | — | available | — | [C513] |
| 20261007 | W1 | 0.8495003937418923 | 0.12457212849150727 | 1.5785945390027676 | 0 | — | available | — | [C514] |
| 20261007 | S_S0 | 0.7176723603733568 | -0.08380365537301354 | 1.5284515433646448 | 0 | — | available | — | [C515] |
| 20261007 | B_minus_W3 | -0.2688129017533983 | -0.6465198800457955 | 0.11223366967188485 | 0 | — | available | — | [C516] |
| 20261008 | B | 0.11632405421387179 | -0.22860686544104647 | 0.46426619894616844 | 0 | — | available | — | [C517] |
| 20261008 | W3 | 0.2984283801306761 | 0.002077314685251203 | 0.5944597231441556 | 0 | — | available | — | [C518] |
| 20261008 | W4 | 0.12741784747836446 | -0.19424706994529337 | 0.45614500947852443 | 0 | — | available | — | [C519] |
| 20261008 | N6_S0 | 0.2437419016922363 | -0.2262049614220982 | 0.7130041981546865 | 0 | — | available | — | [C520] |
| 20261008 | W2 | 0.48872256820372545 | -0.1223951451500777 | 1.1006562953387107 | 0 | — | available | — | [C521] |
| 20261008 | W1 | 0.6161404156820899 | 0.03793402926761844 | 1.2051928117951285 | 0 | — | available | — | [C522] |
| 20261008 | S_S0 | 0.7324644698959616 | 0.07147936995671417 | 1.388720461252985 | 0 | — | available | — | [C523] |
| 20261008 | B_minus_W3 | -0.1821043259168043 | -0.42330695744164737 | 0.057226788395888226 | 0 | — | available | — | [C524] |
| joint | B | -0.065497186767211 | -0.29820723045330216 | 0.1680795555305921 | 0 | — | available | 2.4649374477877397 | [C525] |
| joint | W3 | 0.15947463123081337 | -0.009777851166455055 | 0.33195459802932087 | 0 | D | available | 2.4649374477877397 | [C526] |
| joint | W4 | 0.09353359881349585 | -0.1822622411535332 | 0.3642626485257177 | 0 | D | available | 2.4649374477877397 | [C527] |
| joint | N6_S0 | 0.028036412046284813 | -0.3282979065526204 | 0.38939769536725266 | 0 | — | available | 2.4649374477877397 | [C528] |
| joint | W2 | 0.5030158272993407 | 0.09220855474512991 | 0.9089536339921386 | 0 | C | available | 2.4649374477877397 | [C529] |
| joint | W1 | 0.5965494261128367 | 0.16972174350428443 | 1.0250822958573584 | 0 | C | available | 2.4649374477877397 | [C530] |
| joint | S_S0 | 0.5310522393456256 | 0.04860416704651079 | 1.0184106406833084 | 0 | — | available | 2.4649374477877397 | [C531] |
| joint | B_minus_W3 | -0.22497181799802438 | -0.46126044044965336 | 0.014700241472700777 | 0 | — | available | 2.4649374477877397 | [C532] |
<!-- PRIMARY_TABLE_END -->

```claims
C01 | sha | T5\cl_mainline_ndp_t1_reading_20261225\NOTE_TO_COORDINATOR_NDP_T1_PRIMARY_ROWS_20261225.md | d814078aea8461387c36bda76ce5b14f721ec51d390a1b1e6ac80f5733c8a660
C02 | line | T5\cl_mainline_ndp_t1_reading_20261225\NOTE_TO_COORDINATOR_NDP_T1_PRIMARY_ROWS_20261225.md | 5 | contains "写于 2026-12-25 14:10"
C03 | line | T5\cl1329_keyan11\ORDER_OWNER_TONGCHOU_PRIMARY_ROWS_20261225.md | 5 | contains "先做 NDPNet 登记主表各行的只读补导出。校准位移均值和做深第一批我已同意，都不读标签，排期听统筹的。DenseTNT 的数值照旧只交主线总表（二）。"
C04 | line | T5\cl1329_keyan11\ORDER_OWNER_TONGCHOU_PRIMARY_ROWS_20261225.md | 17 | contains "NDPNet 主表补导出排第一，只读，不碰真值和三颗私表。交回经我转主线总表（二）。"
C05 | sha | T5\cl1329_keyan11\ORDER_OWNER_TONGCHOU_PRIMARY_ROWS_20261225.md | 88543cb980c44ea5ce17b225c045a93c075ee63900dce399ef2b8eec4e2670cf
C06 | line | T5\cl_mainline_ndp_t1_reading_20261225\NOTE_TO_COORDINATOR_NDP_T1_PRIMARY_ROWS_20261225.md | 17 | contains "把旁目录 journal/primary 里已接受的主表原样带出"
C07 | sha | T5\cl1329_keyan11\prow_1225\journal_primary_formal_a01.json | 863dcf6c8c686c47a78c6c29a4e3b9e9d376cb095a39f8f2bf665831a2539955
C08 | line | T5\cl1329_keyan11\ndp_t1\r6\l241\stage2_01_call02.txt | 90 | contains "SHA 863dcf6c8c686c47a78c6c29a4e3b9e9d376cb095a39f8f2bf665831a2539955 6492"
C09 | line | T5\cl1329_keyan11\ndp_t1\r6\l241\stage2_01_call02.txt | 61 | contains "EXPORT_INPUT primary=863dcf6c8c686c47a78c6c29a4e3b9e9d376cb095a39f8f2bf665831a2539955"
C10 | line | T5\cl1329_keyan11\ndp_t1\r6\l241\stage2_01_call02.txt | 52 | contains "D primary "accepted""
C11 | line | T5\cl1329_keyan11\prow_1225\prow_unpack_01_run01.txt | 6 | contains "X1 NDPNet-CL1330-T1-a01 PASS 6492 863dcf6c8c686c47a78c6c29a4e3b9e9d376cb095a39f8f2bf665831a2539955"
C12 | line | T5\cl1329_keyan11\prow_1225\prow_facts_01_run01.txt | 1 | contains "FACT rows 32 groups 4"
C13 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\accept30.py | 6 | contains "FIELDS=('B','W3','W4','N6_S0','W2','W1','S_S0','B_minus_W3')"
C14 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\accept30.py | 27 | contains "_,point,ci,bad,state,status=row[7:]"
C15 | line | T5\cl1329_keyan11\prow_1225\prow_facts_01_run01.txt | 2 | contains "FACT undefined_zero 32/32"
C16 | line | T5\cl1329_keyan11\prow_1225\prow_facts_01_run01.txt | 3 | contains "FACT status_available 32/32"
C17 | line | T5\cl1329_keyan11\prow_1225\prow_facts_01_run01.txt | 4 | contains "FACT W3_with_value_seeds 3/3"
C18 | line | T5\cl1329_keyan11\prow_1225\prow_facts_01_run01.txt | 6 | contains "FACT joint_grades W3=D W4=D W2=C W1=C"
C19 | line | T5\cl1329_keyan11\prow_1225\l241\prow_fetch_01_call01.txt | 29 | contains "PRIMARY_GROUPS 20261006 20261007 20261008 joint POINTS 24"
C20 | line | T5\cl1329_keyan11\prow_1225\l241\prow_fetch_01_call01.txt | 31 | contains "VIEWS restricted_summary PASS 24"
C21 | line | T5\cl1329_keyan11\prow_1225\l241\prow_fetch_01_call01.txt | 32 | contains "VIEWS joint PASS 24"
C22 | line | T5\cl1329_keyan11\ndp_t1\r6\export\ndpx3.py | 203 | contains "need(float(x).hex()==float(points[key]).hex(),key)"
C23 | line | T5\cl1329_keyan11\prow_1225\l241\prow_fetch_01_call01.txt | 26 | contains "PROG ndpx3.py 0a90b8439bfdb07ea6f4aeaff4413654319e65f8262d4a8b0a758f5b7960b84f MATCH"
C24 | line | T5\cl1329_keyan11\prow_1225\l241\prow_fetch_01_call01.txt | 33 | contains "MUSTFAIL restricted_summary HOLD 20261006.C_eval EXPECTED"
C25 | line | T5\cl1329_keyan11\prow_1225\l241\prow_fetch_01_call01.txt | 34 | contains "MUSTFAIL joint HOLD 20261006.C_eval EXPECTED"
C26 | line | T5\cl1329_keyan11\prow_1225\prow_unpack_01_run01.txt | 8 | contains "X2 NDPNet-CL1330-T1-a01 PASS"
C27 | line | T5\cl1329_keyan11\prow_1225\prow_unpack_01_run01.txt | 1 | contains "ACCEPT30 dceb60852eff04090313f82cbc21ce4b03e1e8c0246a77d2e8f2f115f630f65d MATCH"
C28 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\accept30.py | 43 | contains "close(values['N6_S0']-values['B'],values['W4'])"
C29 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\accept30.py | 48 | contains "for k,v in values.items():close(math.fsum(points[str(s)][k] for s in members)/len(members),v)"
C30 | line | T5\cl_mainline_ndp_t1_reading_20261225\NOTE_TO_COORDINATOR_NDP_T1_PRIMARY_ROWS_20261225.md | 18 | contains "20261008 那 609 个非有限的 N6_threshold"
C31 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\count2c_01.py | 75 | contains "p = base / s / 'actions.jsonl'"
C32 | line | T5\cl1329_keyan11\ndp_t1\r6\l241\stage2_01_call02.txt | 68 | contains "N6_threshold:string=609"
C33 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\count2c_01.py | 73 | contains "for kind, base in (('final', R / 'restricted'),"
C34 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\win35.py | 9 | contains "N6_threshold   that outer fold's N6 threshold tau;"
C35 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\win35.py | 85 | contains "tau = _num(ch['tau'])"
C36 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\win35.py | 87 | contains "out[int(k)] = (_num(ip[j]), tau, _num(g6[j]), _num(gs[j]))"
C37 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\win35.py | 50 | contains "return 'nan' if math.isnan(x) else ('inf' if x > 0 else '-inf')"
C38 | line | T5\cl_mainline_ndp_t1_reading_20261225\NOTE_TO_COORDINATOR_NDP_T1_PRIMARY_ROWS_20261225.md | 15 | contains "都不读真值，不开三颗私表"
C39 | line | T5\cl1329_keyan11\deliv_1225b\MAINLINE_REJOIN_RESP_20261225_r3.md | 12 | contains "主表、K3a、K3b、第 11 项、S5 投影、补充表、终点误差都在导出件里"
C40 | line | T5\cl1329_keyan11\ndp_t1\r6\export\ndpx4.py | 154 | contains "points, P = X.primary(read_new('journal/primary'), expected_primary, tag)"
C41 | line | T5\cl1329_keyan11\ndp_t1\r6\export\ndpx3.py | 51 | contains "VIEW = 'F0-36-weight6'"
C42 | line | T5\cl1329_keyan11\ndp_t1\r6\export\ndpx4.py | 186 | contains "weight6=w_rs), summary=stats, controls=ctl, projection=X.projection(j),"
C43 | line | T5\cl1329_keyan11\ndp_t1\r6\export\ndpx3.py | 3 | contains "Field list = the sumx2 list (F0-29 identity points"
C44 | line | T5\cl1329_keyan11\prow_1225\prow_facts_01_run01.txt | 7 | contains "MTIME 2026-12-25 15:00:09 ACCEPTANCE_PLAN_PRIMARY_ROWS_20261225.md"
C45 | sha | T5\cl1329_keyan11\prow_1225\ACCEPTANCE_PLAN_PRIMARY_ROWS_20261225.md | f4ed4c761d488c2951e3011f7013ff93c5fde470cab3a7250794b3f643fb9874
C46 | line | T5\cl1329_keyan11\prow_1225\prow_facts_01_run01.txt | 8 | contains "MTIME 2026-12-25 15:00:17 test_prow_01_run01.txt"
C47 | line | T5\cl1329_keyan11\prow_1225\test_prow_01_run01.txt | 10 | contains "TESTS 9/9 PASS"
C48 | line | T5\cl1329_keyan11\prow_1225\prow_facts_01_run01.txt | 9 | contains "MTIME 2026-12-25 15:00:27 l241/prow_fetch_01_call01.txt"
C49 | line | T5\cl1329_keyan11\prow_1225\l241\prow_fetch_01_call01.txt | 40 | contains "[ssh_log] #11687 host=10.4.42.241 rc=0"
C50 | line | T5\cl1329_keyan11\prow_1225\l241\prow_fetch_01_call01.txt | 1 | contains "STEP host newslab-server-241 2026-12-25 15:00:26 +0800"
C51 | line | T5\cl1329_keyan11\prow_1225\l241\prow_fetch_01_call01.txt | 38 | contains "DATE 2026-12-25 15:00:27 +0800"
C52 | line | T5\cl1329_keyan11\prow_1225\l241\prow_fetch_01_call01.txt | 18 | contains "RESULT PASS"
C53 | line | T5\cl1329_keyan11\prow_1225\l241\prow_fetch_01_call01.txt | 36 | contains "RESULT PASS"
C54 | line | T5\cl1329_keyan11\prow_1225\l241\prow_fetch_01.sh | 5 | contains "three per-seed private folders (restricted/<seed>/) is opened, nothing is written on 241."
C55 | line | T5\cl1329_keyan11\prow_1225\l241\prow_fetch_01_call01.txt | 30 | contains "OPENED journal/primary restricted/joint.json restricted/restricted_summary.json"
C56 | line | T5\cl1329_keyan11\prow_1225\l241\prow_fetch_01_call01.txt | 27 | contains "PROG ndpx4.py 9fa2ec64467ad63596ce783cfc0a58ccdd1304f82d037b82eac4c66f8b919ec3 MATCH"
C58 | line | T5\cl1329_keyan11\prow_1225\l241\prow_fetch_01.sh | 21 | contains "nice -n 19 taskset -c 8,11,15,16,17,18,21,22"
C59 | line | T5\cl_mainline_round_20261225_pm\NOTE_TO_KEYAN11_RHO_AND_DEEPEN_BATCH1_20261225.md | 5 | contains "排期归统筹，排在各格正式出数之后"
C60 | line | T5\cl1329_keyan11\prow_1225\prow_compare_01_run01.txt | 1 | contains "cells 288 diffs 0"
C61 | line | T5\cl1329_keyan11\prow_1225\prow_compare_01_run02.txt | 1 | contains "diffs 1 (injected)"
C62 | line | T5\cl1329_keyan11\prow_1225\prow_unpack_01_run01.txt | 7 | contains "A3 NDPNet-CL1330-T1-a01 PASS groups 4 rows 32"
C63 | line | T5\cl1329_keyan11\prow_1225\l241\prow_fetch_01.sh | 91 | contains "STOP rehearsal did not pass; formal root not opened"
C64 | sha | T5\cl1329_keyan11\prow_1225\journal_primary_rehearsal_r08.json | 4c8787f1a6888d3a93767cb1ca31a66d2d248f7f543e97ea33ff80a0140c7162
C65 | sha | T5\cl1329_keyan11\prow_1225\l241\prow_fetch_01_call01.txt | 6587a13f33c0f4f13baec98482da27976183607d5b77454d6f0025b67f6fdbb0
C66 | sha | T5\cl1329_keyan11\prow_1225\l241\prow_fetch_01.sh | 154cd4a33378c56de90e1188e82206a23327d407a4464683ca847b714e3f7ff3
C67 | sha | T5\cl1329_keyan11\prow_1225\prow_unpack_01.py | 704541727f7e106cf56e8c3a5c833eb8f6c2604de0e4234867ccf7089e6b1c54
C68 | sha | T5\cl1329_keyan11\prow_1225\test_prow_01.py | 6de056fd60b43b268417791ab9b3df85dc9b79922cb1963a3558ae34b502f200
C69 | sha | T5\cl1329_keyan11\prow_1225\prow_facts_01.py | 4e9d8a3c82e879923019b5ec582839a0e3d5ccb7d2ed4d70810c48a6a4cce866
C70 | sha | T5\cl1329_keyan11\prow_1225\prow_compare_01.py | d87c736c0e54953ce65978f7026c6941fe2490ab6da17c4a8cde460a226d222d
C71 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\accept30.py | 46 | contains "if available:close(values['B']-values['W3'],values['B_minus_W3'])"
N01 | nocode | 本件的定级、范围与数值去向
N02 | nocode | 第 2 项为何现在拿不到（由已引的代码行和记录推出）
N03 | nocode | 对上一件那一句的更正方式
N04 | nocode | 第 1 项完成、无阻塞
N05 | nocode | 下一步、估计与排期归属
N06 | nocode | 执行方对第 2 项的意见、风险与另一种做法
N07 | nocode | 表的逐格比对在哪一份文件上跑
N08 | nocode | 判读归属
N09 | nocode | 本轮工具使用的说明
C501 | line | T5\cl1329_keyan11\prow_1225\journal_primary_formal_a01.json | 1 | contains "["NDPNet", "3 of three registered seeds pass", "F0-29", "mm", "seed", [20261006], null, "B", -0.18098758114696895, [-0.4866176813309803, 0.12409038737006135], 0, null, "available"]"
C502 | line | T5\cl1329_keyan11\prow_1225\journal_primary_formal_a01.json | 1 | contains "["NDPNet", "3 of three registered seeds pass", "F0-29", "mm", "seed", [20261006], null, "W3", 0.043010645176901494, [-0.19518924678039654, 0.2826419431092476], 0, null, "available"]"
C503 | line | T5\cl1329_keyan11\prow_1225\journal_primary_formal_a01.json | 1 | contains "["NDPNet", "3 of three registered seeds pass", "F0-29", "mm", "seed", [20261006], null, "W4", 0.027547798400974183, [-0.372287854915279, 0.42392510455619026], 0, null, "available"]"
C504 | line | T5\cl1329_keyan11\prow_1225\journal_primary_formal_a01.json | 1 | contains "["NDPNet", "3 of three registered seeds pass", "F0-29", "mm", "seed", [20261006], null, "N6_S0", -0.1534397827459948, [-0.6650035183419223, 0.34964672405111547], 0, null, "available"]"
C505 | line | T5\cl1329_keyan11\prow_1225\journal_primary_formal_a01.json | 1 | contains "["NDPNet", "3 of three registered seeds pass", "F0-29", "mm", "seed", [20261006], null, "W2", 0.2964596705135535, [-0.2720129021331489, 0.8642898145636195], 0, null, "available"]"
C506 | line | T5\cl1329_keyan11\prow_1225\journal_primary_formal_a01.json | 1 | contains "["NDPNet", "3 of three registered seeds pass", "F0-29", "mm", "seed", [20261006], null, "W1", 0.3240074689145277, [-0.20674736203036917, 0.8537736543204806], 0, null, "available"]"
C507 | line | T5\cl1329_keyan11\prow_1225\journal_primary_formal_a01.json | 1 | contains "["NDPNet", "3 of three registered seeds pass", "F0-29", "mm", "seed", [20261006], null, "S_S0", 0.1430198877675586, [-0.4814988642330477, 0.7749824637692665], 0, null, "available"]"
C508 | line | T5\cl1329_keyan11\prow_1225\journal_primary_formal_a01.json | 1 | contains "["NDPNet", "3 of three registered seeds pass", "F0-29", "mm", "seed", [20261006], null, "B_minus_W3", -0.2239982263238705, [-0.5265913976430078, 0.08209047418317153], 0, null, "available"]"
C509 | line | T5\cl1329_keyan11\prow_1225\journal_primary_formal_a01.json | 1 | contains "["NDPNet", "3 of three registered seeds pass", "F0-29", "mm", "seed", [20261007], null, "B", -0.1318280333685358, [-0.46638921377867004, 0.20711136149623988], 0, null, "available"]"
C510 | line | T5\cl1329_keyan11\prow_1225\journal_primary_formal_a01.json | 1 | contains "["NDPNet", "3 of three registered seeds pass", "F0-29", "mm", "seed", [20261007], null, "W3", 0.13698486838486248, [-0.04772226337326798, 0.3265693656008932], 0, null, "available"]"
C511 | line | T5\cl1329_keyan11\prow_1225\journal_primary_formal_a01.json | 1 | contains "["NDPNet", "3 of three registered seeds pass", "F0-29", "mm", "seed", [20261007], null, "W4", 0.12563515056114902, [-0.2778160191947312, 0.5343262392988534], 0, null, "available"]"
C512 | line | T5\cl1329_keyan11\prow_1225\journal_primary_formal_a01.json | 1 | contains "["NDPNet", "3 of three registered seeds pass", "F0-29", "mm", "seed", [20261007], null, "N6_S0", -0.00619288280738665, [-0.5361446820308299, 0.5224401903304273], 0, null, "available"]"
C513 | line | T5\cl1329_keyan11\prow_1225\journal_primary_formal_a01.json | 1 | contains "["NDPNet", "3 of three registered seeds pass", "F0-29", "mm", "seed", [20261007], null, "W2", 0.7238652431807432, [0.04645750229229023, 1.3958404589756601], 0, null, "available"]"
C514 | line | T5\cl1329_keyan11\prow_1225\journal_primary_formal_a01.json | 1 | contains "["NDPNet", "3 of three registered seeds pass", "F0-29", "mm", "seed", [20261007], null, "W1", 0.8495003937418923, [0.12457212849150727, 1.5785945390027676], 0, null, "available"]"
C515 | line | T5\cl1329_keyan11\prow_1225\journal_primary_formal_a01.json | 1 | contains "["NDPNet", "3 of three registered seeds pass", "F0-29", "mm", "seed", [20261007], null, "S_S0", 0.7176723603733568, [-0.08380365537301354, 1.5284515433646448], 0, null, "available"]"
C516 | line | T5\cl1329_keyan11\prow_1225\journal_primary_formal_a01.json | 1 | contains "["NDPNet", "3 of three registered seeds pass", "F0-29", "mm", "seed", [20261007], null, "B_minus_W3", -0.2688129017533983, [-0.6465198800457955, 0.11223366967188485], 0, null, "available"]"
C517 | line | T5\cl1329_keyan11\prow_1225\journal_primary_formal_a01.json | 1 | contains "["NDPNet", "3 of three registered seeds pass", "F0-29", "mm", "seed", [20261008], null, "B", 0.11632405421387179, [-0.22860686544104647, 0.46426619894616844], 0, null, "available"]"
C518 | line | T5\cl1329_keyan11\prow_1225\journal_primary_formal_a01.json | 1 | contains "["NDPNet", "3 of three registered seeds pass", "F0-29", "mm", "seed", [20261008], null, "W3", 0.2984283801306761, [0.002077314685251203, 0.5944597231441556], 0, null, "available"]"
C519 | line | T5\cl1329_keyan11\prow_1225\journal_primary_formal_a01.json | 1 | contains "["NDPNet", "3 of three registered seeds pass", "F0-29", "mm", "seed", [20261008], null, "W4", 0.12741784747836446, [-0.19424706994529337, 0.45614500947852443], 0, null, "available"]"
C520 | line | T5\cl1329_keyan11\prow_1225\journal_primary_formal_a01.json | 1 | contains "["NDPNet", "3 of three registered seeds pass", "F0-29", "mm", "seed", [20261008], null, "N6_S0", 0.2437419016922363, [-0.2262049614220982, 0.7130041981546865], 0, null, "available"]"
C521 | line | T5\cl1329_keyan11\prow_1225\journal_primary_formal_a01.json | 1 | contains "["NDPNet", "3 of three registered seeds pass", "F0-29", "mm", "seed", [20261008], null, "W2", 0.48872256820372545, [-0.1223951451500777, 1.1006562953387107], 0, null, "available"]"
C522 | line | T5\cl1329_keyan11\prow_1225\journal_primary_formal_a01.json | 1 | contains "["NDPNet", "3 of three registered seeds pass", "F0-29", "mm", "seed", [20261008], null, "W1", 0.6161404156820899, [0.03793402926761844, 1.2051928117951285], 0, null, "available"]"
C523 | line | T5\cl1329_keyan11\prow_1225\journal_primary_formal_a01.json | 1 | contains "["NDPNet", "3 of three registered seeds pass", "F0-29", "mm", "seed", [20261008], null, "S_S0", 0.7324644698959616, [0.07147936995671417, 1.388720461252985], 0, null, "available"]"
C524 | line | T5\cl1329_keyan11\prow_1225\journal_primary_formal_a01.json | 1 | contains "["NDPNet", "3 of three registered seeds pass", "F0-29", "mm", "seed", [20261008], null, "B_minus_W3", -0.1821043259168043, [-0.42330695744164737, 0.057226788395888226], 0, null, "available"]"
C525 | line | T5\cl1329_keyan11\prow_1225\journal_primary_formal_a01.json | 1 | contains "["NDPNet", "3 of three registered seeds pass", "F0-29", "mm", "joint", [20261006, 20261007, 20261008], 2.4649374477877397, "B", -0.065497186767211, [-0.29820723045330216, 0.1680795555305921], 0, null, "available"]"
C526 | line | T5\cl1329_keyan11\prow_1225\journal_primary_formal_a01.json | 1 | contains "["NDPNet", "3 of three registered seeds pass", "F0-29", "mm", "joint", [20261006, 20261007, 20261008], 2.4649374477877397, "W3", 0.15947463123081337, [-0.009777851166455055, 0.33195459802932087], 0, "D", "available"]"
C527 | line | T5\cl1329_keyan11\prow_1225\journal_primary_formal_a01.json | 1 | contains "["NDPNet", "3 of three registered seeds pass", "F0-29", "mm", "joint", [20261006, 20261007, 20261008], 2.4649374477877397, "W4", 0.09353359881349585, [-0.1822622411535332, 0.3642626485257177], 0, "D", "available"]"
C528 | line | T5\cl1329_keyan11\prow_1225\journal_primary_formal_a01.json | 1 | contains "["NDPNet", "3 of three registered seeds pass", "F0-29", "mm", "joint", [20261006, 20261007, 20261008], 2.4649374477877397, "N6_S0", 0.028036412046284813, [-0.3282979065526204, 0.38939769536725266], 0, null, "available"]"
C529 | line | T5\cl1329_keyan11\prow_1225\journal_primary_formal_a01.json | 1 | contains "["NDPNet", "3 of three registered seeds pass", "F0-29", "mm", "joint", [20261006, 20261007, 20261008], 2.4649374477877397, "W2", 0.5030158272993407, [0.09220855474512991, 0.9089536339921386], 0, "C", "available"]"
C530 | line | T5\cl1329_keyan11\prow_1225\journal_primary_formal_a01.json | 1 | contains "["NDPNet", "3 of three registered seeds pass", "F0-29", "mm", "joint", [20261006, 20261007, 20261008], 2.4649374477877397, "W1", 0.5965494261128367, [0.16972174350428443, 1.0250822958573584], 0, "C", "available"]"
C531 | line | T5\cl1329_keyan11\prow_1225\journal_primary_formal_a01.json | 1 | contains "["NDPNet", "3 of three registered seeds pass", "F0-29", "mm", "joint", [20261006, 20261007, 20261008], 2.4649374477877397, "S_S0", 0.5310522393456256, [0.04860416704651079, 1.0184106406833084], 0, null, "available"]"
C532 | line | T5\cl1329_keyan11\prow_1225\journal_primary_formal_a01.json | 1 | contains "["NDPNet", "3 of three registered seeds pass", "F0-29", "mm", "joint", [20261006, 20261007, 20261008], 2.4649374477877397, "B_minus_W3", -0.22497181799802438, [-0.46126044044965336, 0.014700241472700777], 0, null, "available"]"
```
