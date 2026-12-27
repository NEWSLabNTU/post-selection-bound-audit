"""EVIDENCE_NDP_T1_FINAL02_20261224.md from FINAL01 (fa976e1f...): each edit must match exactly once; new file only.
usage: make_evidence_final02_01.py <dir of the prelaunch files>"""
import hashlib, os, sys

D = sys.argv[1]
SRC = os.path.join(D, 'EVIDENCE_NDP_T1_FINAL01_20261224.md')
DST = os.path.join(D, 'EVIDENCE_NDP_T1_FINAL02_20261224.md')
src = open(SRC, 'rb').read()
assert hashlib.sha256(src).hexdigest() == 'fa976e1f8c9ac97987576e6c1a472cf187f5a3f9de06c180c1e8cefb93d8f036'
t = src.decode('utf-8')
O = 'C:/x'  # unused
EDITS = [
    ('# NDPNet T1 首读证据清单（定稿候选 01）', '# NDPNet T1 首读证据清单（定稿候选 02）'),
    ('科研（11），Claude Code，写于 2026-12-24 13:33，台北时间。照统筹 12-24 验收第 2 条 [C01]。**这是定稿候选，不是放行。** 与走查表定稿候选 01、放行件定稿候选 01 配套。',
     '科研（11），Claude Code，写于 {{NOW}}，台北时间。照统筹 12-24 安排第 2、3 条 [C101]。**这是定稿候选，不是放行。** 与走查表定稿候选 02、放行件定稿候选 02 配套。'),
    ('**本稿取代草稿 03（EVIDENCE_NDP_T1_DRAFT03_20261224.md，见 [C02]），并经它取代草稿 02、01。** 三稿是逐层改行的；本稿并成一张完整的表，编号沿用（1–33），行号按 kit05 和 p01 包重核；新加 34–36 号：S5 投影回执、第 10a 步检查记录、r10 的数值清单实测。',
     '**本稿取代定稿候选 01（EVIDENCE_NDP_T1_FINAL01_20261224.md，见 [C102]）**；定稿候选 01 取代过草稿 03（见 [C02]）、02、01。本稿改一行、加三行，其余各行照定稿候选 01，编号和所引行号不变：19 号改正，定稿候选 01 写成“拿不到”是错的，跨家族复核第 06 条也指出了；新加 37–39 号：补充一第三节的逐窗的量、第 2b 步的定位记录、第 2c 步的计数。'),
    ('| 19 | 逐窗 N6 门控分数与阈值 | 无 | 只在内存，只写出是否出手 [C56] | 进程活着时 | — | **拿不到**；现有要求只要标志 |',
     '| 19 | 逐窗 N6 门控的投影与阈值（主先验视图 F0-29） | 每行 F0-29 里的 N6_projection（过门槛之前的带符号内积；出手看它的绝对值是否超过阈值）和 N6_threshold [C103][C104] | win35 在 scoring 返回后写进行里 [C105]，随 actions.jsonl 写盘 | 写盘后一直在 | 收货时看 result.json 的 win_log，每颗须是 written 3247 [C108] | **本次运行会留下**；出错时这一颗四栏全空，原因进 win_log [C106]。r08 三颗的正式件和先封件都是 3,247 行有值、2,611 行为空 [C107]。出手标志那一行代码见 [C56] |'),
    ('| 36 | 统筹 12-24 批复第 2 条：正式 --dry 须算出同一个数值清单摘要 [C97] | r10 空跑记录 #11447 | kit05 原样的 R --dry [C98] | 同上 | 统筹；正式空跑时再算一次 | **已在首读前留下**：写死的 8 个核、32 GiB，算出 aad37f41…，相同 [C99][C100] |',
     '| 36 | 统筹 12-24 批复第 2 条：正式 --dry 须算出同一个数值清单摘要 [C97] | r10 空跑记录 #11447 | kit05 原样的 R --dry [C98] | 同上 | 统筹；正式空跑时再算一次 | **已在首读前留下**：写死的 8 个核、32 GiB，算出 aad37f41…，相同 [C99][C100] |\n'
     '| 37 | 补充一第三节：N6 的带符号投影连同该折门槛，N6、S 所选拟合的残差 [C109]；负责人答“要” [C110] | 每行 F0-29 的 N6_projection、N6_threshold、N6_fit_mm、S_fit_mm [C111] | win35，同 19 号 [C105] | 写盘后一直在 | 收货时看 win_log | **本次运行会留下**；第 2c 步在 r08 受限件里数过：三颗的正式件和先封件，四栏各 3,247 行有值、2,611 行为空，与有无替换菜单一一对应，不合的 0 行 [C107][C112]；win_log 三颗都是 written 3247 [C108] |\n'
     '| 38 | 统筹 12-24 安排第 2b 条 [C113] | 调用记录 #11461 与检查程序 chk10b_01.py [C114] | kit05 原样的 FormalTruth.plan，真实的定位文件、名册、缓存 | ssh 包装器日志和本机调用记录一直在 | 统筹 | **已在首读前留下**：通过 [C115]；5,858 窗，顺序摘要、折号摘要与配置相同 [C116][C117]；包外只开了这三份 [C118]；场景根下 0 次 [C119] |\n'
     '| 39 | 统筹 12-24 安排第 2c 条 [C120] | 调用记录 #11462 与计数程序 count2c_01.py [C121] | 同 37 号 | 同上 | 统筹 | **已在首读前留下**：程序自检通过 [C122]；个数见 37 号 |'),
    ('**读完就拿不到的：** 2 号的外层错误类型；19、21 号（现有要求不用）；20 号的逐窗 FDE（设计如此）。',
     '**读完就拿不到的：** 2 号的外层错误类型；21 号（现有要求不用）；20 号的逐窗 FDE（设计如此）；19、37 号在某颗 win35 出错时，那一颗的四栏读后补不回来（跨家族复核第 06 条）。'),
]
for old, new in EDITS:
    n = t.count(old)
    assert n == 1, (n, old[:60])
    t = t.replace(old, new)
CL = r'''C101 | line | T5\cl1329_keyan11\ORDER_TONGCHOU_LOCKS_PRESTART_20261224.md | 13 | contains "三件有一件不符就停下报我。都过了，出放行件定稿候选，只留〔批〕的空格"
C102 | sha | T5\cl1329_keyan11\ndp_t1_prelaunch\EVIDENCE_NDP_T1_FINAL01_20261224.md | fa976e1f8c9ac97987576e6c1a472cf187f5a3f9de06c180c1e8cefb93d8f036
C103 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\win35.py | 6 | contains "N6_projection  the signed inner product <rhat, v_k> of N6's chosen fit in the window's outer fold, taken before the"
C104 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\win35.py | 9 | contains "N6_threshold   that outer fold's N6 threshold tau;"
C105 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\win35.py | 122 | contains "row[VIEW].update(zip(FIELDS, x if x is not None else (None,) * len(FIELDS)))"
C106 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\win35.py | 29 | contains "On any exception or mismatch all four fields are None for every row of that seed"
C107 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_count2c_01_call01.txt | 8 | contains "COUNT final 20261006 rows=5858 empty_menu=2611 N6_projection:value=3247 N6_projection:none=2611"
C108 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_count2c_01_call01.txt | 15 | contains "WIN_LOG 20261006 F0-29 written 3247"
C109 | line | T5\cl1338_ndp_t1_prep\SUPP01_NDP_T1_RUNTIME_20261223.md | 36 | contains "N6 的带符号投影，取过门槛之前的值，连同该折的门槛。"
C110 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\win35.py | 3 | contains "agreed by the owner at 20:50"
C111 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\win35.py | 41 | contains "FIELDS = ('N6_projection', 'N6_threshold', 'N6_fit_mm', 'S_fit_mm')"
C112 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_count2c_01_call01.txt | 13 | contains "COUNT early_seal 20261008 rows=5858 empty_menu=2611 N6_projection:value=3247"
C113 | line | T5\cl1329_keyan11\ORDER_TONGCHOU_LOCKS_PRESTART_20261224.md | 11 | contains "5,858 窗走完，顺序和折号摘要与配置相同；包外打开的文件只有这三份"
C114 | sha | T5\cl1329_keyan11\ndp_t1\r5\l241\chk10b_01.py | bec6e49b31a6085487d262f140b585f8ce7b1ba012a7263161d3d89e2ea43274
C115 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_chk10b_01_call01.txt | 35 | contains "CHK10B_RESULT PASS probes True base True mustfail 2 of 2 guard_outside True locator_opens 3"
C116 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_chk10b_01_call01.txt | 18 | contains "equals_cfg True"
C117 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_chk10b_01_call01.txt | 19 | contains "equals_cfg True"
C118 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_chk10b_01_call01.txt | 26 | contains "BASE outside_set_equals_locator_roster_cache True"
C119 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_chk10b_01_call01.txt | 27 | contains "BASE opens_under_truth_root 0"
C120 | line | T5\cl1329_keyan11\ORDER_TONGCHOU_LOCKS_PRESTART_20261224.md | 12 | contains "从 r08 受限件里数每颗四栏逐窗量的非空行数和空行数，只报个数。"
C121 | sha | T5\cl1329_keyan11\ndp_t1\r5\l241\count2c_01.py | 51d35400b6c67017b6abc09b271e3751a1c3f689a50a3b9ad9a5cc02eadc3606
C122 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_count2c_01_call01.txt | 7 | contains "SELFTEST PASS"
'''
anchor = 'N01 | nocode | 分级说明，不断言代码\n```'
assert t.count(anchor) == 1
t = t.replace(anchor, CL + anchor)
with open(DST, 'xb') as f:
    f.write(t.encode('utf-8'))
print('written', DST, len(t.encode('utf-8')))
