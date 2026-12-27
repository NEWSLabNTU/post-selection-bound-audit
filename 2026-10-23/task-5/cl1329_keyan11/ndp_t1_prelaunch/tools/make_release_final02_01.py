"""RELEASE_NDP_T1_FINAL02_20261224.md from FINAL01 (9740b590...): each edit must match exactly once; new file only.
usage: make_release_final02_01.py <dir of the prelaunch files>"""
import hashlib, os, sys

D = sys.argv[1]
SRC = os.path.join(D, 'RELEASE_NDP_T1_FINAL01_20261224.md')
DST = os.path.join(D, 'RELEASE_NDP_T1_FINAL02_20261224.md')
src = open(SRC, 'rb').read()
assert hashlib.sha256(src).hexdigest() == '9740b590b08882e5aa02f41c59fc60420fbcd405a08ff8dbb5a8f125d54657df'
t = src.decode('utf-8')
EDITS = [
    ('# NDPNet T1 首读放行件（定稿候选 01）', '# NDPNet T1 首读放行件（定稿候选 02）'),
    ('科研（11），Claude Code，写于 2026-12-24 13:34，台北时间。照统筹 12-24 验收第 1、2 条 [C84][C85]。**这是定稿候选，不是放行，也不是首读批准。** '
     '本稿取代草稿 01（RELEASE_NDP_T1_DRAFT01_20261224.md，见 [C86]）。比草稿 01 多了三样：〔S5〕三格已填；第三节核清单的摘要由 r10 实测；第五节写进第 10a 步的检查结果。'
     '空格只剩两类：〔锁〕科学锁；〔批〕负责人的批示和起止时间。哪个字段归哪一类是我按代码里的用途分的，统筹可以改。',
     '科研（11），Claude Code，写于 {{NOW}}，台北时间。照统筹 12-24 验收第 1、2 条 [C84][C85] 和 12-24 安排第 1–3 条 [C109]。**这是定稿候选，不是放行，也不是首读批准。** '
     '本稿取代定稿候选 01（RELEASE_NDP_T1_FINAL01_20261224.md，见 [C110]）；定稿候选 01 取代过草稿 01（见 [C86]）。比定稿候选 01 多了三样：〔锁〕三格由脚本从签字记录读出、'
     '与实际文件比对后填上；第五节写进起跑前三件（第 2a、2b、2c 步）的结果；第六、七节写进例外那一句和 MTR 用的核。**空格只剩〔批〕**：负责人的首读批示（clearance）、'
     '最晚起跑时间、起止时间。'),
    ('| source | T1 所用来源的记录摘要；DenseTNT T1 填的是它的启用记录 [C42] | 〔锁〕 |',
     '| source | `4fc43facd86ccaf254f996ba5ca559e2b838c9a11869507079736939150c954c`：来源启用记录 SOURCE_NDP_T1_20261224.md [C111][C112]；DenseTNT T1 这一格填的也是它的启用记录 [C42] | 〔锁〕已填 |'),
    ('| fixed_decision_sha256 | 固定决定的记录摘要 [C43] | 〔锁〕 |',
     '| fixed_decision_sha256 | `5c130ccefe86a9d27f23c82d064d4850509aad7b59de1a89b4ea0c07e845b393`：固定决定记录 FIXED_DECISION_NDP_T1_20261224.md [C113][C114]；代码要这一格 [C43] | 〔锁〕已填 |'),
    ('| inventory_review_sha256 | 数值清单复核的摘要，复核须钉住下一行 [C37] | 〔锁〕 |',
     '| inventory_review_sha256 | `9212ea3e8c0f77c2c6cc3ca848681dc06d7cbe4f40fe7abface1bbaaf9cde860`：数值清单复核 INVENTORY_REVIEW_NDP_T1_20261224.md [C115][C116]；它钉的是 aad37f41…，等于下一行 [C117][C37] | 〔锁〕已填 |'),
    ('**正控这一格为什么填投影回执。**',
     '**〔锁〕三格怎么填的。** 照统筹安排第 1 条 [C109]：脚本 fill_locks_01.py 从签字记录的声明块读出三个摘要，不手抄；三个都等于 cl_mainline_ndp_lock_20261224 下那三份文件的实际摘要；'
     '说明里写的三个摘要也相同；数值清单复核钉的是 aad37f41…，等于 r10 空跑算出的那个；结果 PASS [C118][C119]。签字记录、说明本身的摘要也核过 [C120][C121]。\n\n'
     '**正控这一格为什么填投影回执。**'),
    ('S5 收货已经统筹验收 [C84]。',
     'S5 收货已经统筹验收 [C84]。241 上 MTR WOMD 首读可能同时跑，用 9、10、12、13、14、19、20、23 号核，与这 8 个核没有交集，统筹写明不用避让 [C122]。'),
    ('6. 第 10a 步（正式真值来源的计划）：12-24 在 241 上用 kit05 原样的代码、真实名册和缓存走过，12 个必须不通过的改动都停在预定那一行 [C103]；**只剩 t1_site.py 165、181–185 行没走过** [C104]。'
     '那次定位文件换成了替身，159 行没打开真文件，162–164 行解析的是替身 [C105]。这几行与 DenseTNT 首读的对应行逐字相同，定位文件、名册、缓存的摘要也相同，DenseTNT 在 241 上用同一个解释器走过（旁证，详见走查表定稿候选第 10a 行）。',
     '6. 第 10a 步（正式真值来源的计划）：**已在 241 上走全**。11:48 用 kit05 原样的代码、真实名册和缓存走过，12 个必须不通过的改动都停在预定那一行 [C103]；那次定位文件换成了替身 [C105]，'
     '所以当时只剩 t1_site.py 165、181–185 行没走过 [C104]。14:12 第 2b 步补上：kit05 原样的 plan 打开真实的定位文件、名册、缓存，5,858 窗，顺序和折号摘要与配置相同，'
     '包外只开这三份，场景根下 0 次，两个必须不通过的改动停在预定那一行 [C123][C124]。详见走查表定稿候选 02 第 10a 行。'),
    ('7. 花费之后、NDPNet 没走过的两步：逐窗读场景、全步数 8 线程的策略训练。都只有 DenseTNT 的旁证（同一份代码、同一解释器、同一批场景）；详见走查表定稿候选第 16、19 行。',
     '7. 花费之后、NDPNet 没走过的两步：逐窗读场景、全步数 8 线程的策略训练。都只有 DenseTNT 的旁证（同一份代码、同一解释器、同一批场景）；详见走查表定稿候选 02 第 16、19 行。'
     '跨家族复核另找出几处花费之后才会出错的分支（走查表定稿候选 02 第 14b、22b、24、25b 行和第二节），逐条判断在给统筹的报告里；正式程序一字未改。\n'
     '8. 起跑前三件（统筹安排第 2 条）都做了、都相符：2a 摘要比对，不同的列在第六节第 8 条；2b 见上面第 6 条；2c 在 r08 受限件里数四栏逐窗的量，三颗的正式件和先封件都是各 3,247 行有值、'
     '2,611 行为空，与有无替换菜单一一对应，不合 0 行 [C125]。'),
    ('7. 正控一格填的是 S5 投影回执的摘要，不是验收件的摘要；理由见第四节。',
     '7. 正控一格填的是 S5 投影回执的摘要，不是验收件的摘要；理由见第四节。\n'
     '8. 与 DenseTNT 受托验收点名的 8 个文件比对摘要（第 2a 步）[C126]。NDPNet 读本包就是 S5 的代码（同一份清单 4ec1182a… [C07]），其中有同名文件的 4 个，3 个与 DenseTNT 不同：\n'
     '   - cl298_core.py：两边不同 [C127]。只差两处：拟合内存上限的默认值，NDPNet 12、DenseTNT 32；读不到常驻内存时，DenseTNT 停，NDPNet 跳过这一次检查 [C128][C129][C130]。'
     '正式运行里这个默认值由 t1_run 改成会话里的 32 GiB [C131]，所以真正不同的只有读不到常驻内存那一支。\n'
     '   - reader_r2.py：NDPNet 与 DenseTNT T1 那份相同，与 DenseTNT K6 a03 那份不同 [C132]；差的是 T1 才有的连续存储快路 [C133]；受托验收写明复核过两版的差异 [C134]。\n'
     '   - fixed19.py：NDPNet 的那份只有 11 行（两个核对函数），与 DenseTNT K6 那份的前 11 行相同；验收点名的 67–90 行在 NDPNet 里没有 [C135]。\n'
     '   - cl245_core.py 三份相同 [C136]；main_candidate_CL1318、capture19、refit19、targets19 在 NDPNet 里没有同名文件 [C137]。\n'
     '   - 附：DenseTNT T1 代码与 NDPNet 包同一相对路径的文件 52 个，48 个相同，4 个不同：cl298_core.py、r9_input.py、train_refs.json、dev35.tar.sha256 [C138]。\n'
     '9. 首读批示里要有例外那一句：S5 正控照登记口径没有通过，负责人已同意这一次首读的限定例外，说明写明例外要写进首读批示，统筹来请 [C139][C140][C141]。'),
    ('- 首读批示：〔批〕', '- 首读批示：〔批〕（须含例外那一句，见第六节第 9 条）'),
]
for old, new in EDITS:
    n = t.count(old)
    assert n == 1, (n, old[:70])
    t = t.replace(old, new)
L = r'T5\cl_mainline_ndp_lock_20261224'
S = r'T5\cl_mainline_signatures_20261224'
K = r'T5\cl1329_keyan11\ndp_t1\r5\kit05\t1'
LK = r'T5\cl1329_keyan11\ndp_t1_prelaunch\locks'
NDPC = r'T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\cl298_core.py'
DENC = r'T5\cl1329_keyan11\dense_t1_sum\join_supp\code241\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\cl298_core.py'
NDPR = r'T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\candidate\reader_r2.py'
CL = [
    r'C109 | line | T5\cl1329_keyan11\ORDER_TONGCHOU_LOCKS_PRESTART_20261224.md | 7 | contains "三个摘要用脚本从签字记录"',
    r'C110 | sha | T5\cl1329_keyan11\ndp_t1_prelaunch\RELEASE_NDP_T1_FINAL01_20261224.md | 9740b590b08882e5aa02f41c59fc60420fbcd405a08ff8dbb5a8f125d54657df',
    'C111 | sha | ' + L + r'\SOURCE_NDP_T1_20261224.md | 4fc43facd86ccaf254f996ba5ca559e2b838c9a11869507079736939150c954c',
    'C112 | line | ' + LK + r'\LOCKS_01.txt | 21 | contains "CELL source 4fc43facd86ccaf254f996ba5ca559e2b838c9a11869507079736939150c954c"',
    'C113 | sha | ' + L + r'\FIXED_DECISION_NDP_T1_20261224.md | 5c130ccefe86a9d27f23c82d064d4850509aad7b59de1a89b4ea0c07e845b393',
    'C114 | line | ' + LK + r'\LOCKS_01.txt | 22 | contains "CELL fixed_decision_sha256 5c130ccefe86a9d27f23c82d064d4850509aad7b59de1a89b4ea0c07e845b393"',
    'C115 | sha | ' + L + r'\INVENTORY_REVIEW_NDP_T1_20261224.md | 9212ea3e8c0f77c2c6cc3ca848681dc06d7cbe4f40fe7abface1bbaaf9cde860',
    'C116 | line | ' + LK + r'\LOCKS_01.txt | 23 | contains "CELL inventory_review_sha256 9212ea3e8c0f77c2c6cc3ca848681dc06d7cbe4f40fe7abface1bbaaf9cde860"',
    'C117 | line | ' + LK + r'\LOCKS_01.txt | 18 | contains "inventory review pins the r10 dry digest \| observed aad37f41e1d141f8017f0a7a96cea5fcfbfc17d3026cd053ba05ab384fa3f880"',
    'C118 | line | ' + LK + r'\LOCKS_01.txt | 20 | contains "RESULT PASS"',
    'C119 | sha | ' + LK + r'\fill_locks_01.py | FILL_SHA',
    'C120 | line | ' + LK + r'\LOCKS_01.txt | 2 | contains "sha256 538f6ef60fd8dabf084c0d9297e042c804b04de715dd01427f5322a4ed4e7d5f"',
    'C121 | line | ' + LK + r'\LOCKS_01.txt | 1 | contains "note digest \| observed 39ed4367e60888d03531fbe7d28f8e21d7a9bc8bf4876d8364119ec3f3799e90"',
    r'C122 | line | T5\cl1329_keyan11\ORDER_TONGCHOU_LOCKS_PRESTART_20261224.md | 15 | contains "用 9、10、12、13、14、19、20、23 号核，不用避让。"',
    r'C123 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_chk10b_01_call01.txt | 35 | contains "CHK10B_RESULT PASS probes True base True mustfail 2 of 2 guard_outside True locator_opens 3"',
    r'C124 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_chk10b_01_call01.txt | 27 | contains "BASE opens_under_truth_root 0"',
    r'C125 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_count2c_01_call01.txt | 13 | contains "COUNT early_seal 20261008 rows=5858 empty_menu=2611 N6_projection:value=3247"',
    'C126 | line | ' + LK + r'\COMPARE_NAMED_01.txt | 2 | contains "named in prompt (8): reader_r2, main_candidate_CL1318, capture19, cl245_core, cl298_core, refit19, targets19, fixed19"',
    'C127 | line | ' + LK + r'\COMPARE_NAMED_01.txt | 18 | contains "ROW cl298_core.py \| 86a21dc86c56 \| 86a21dc86c56 \| a197e7db61ed \| DIFFERENT \| DIFFERENT"',
    'C128 | line | ' + NDPC + r' | 36 | contains "RSS_LIMIT_GB = 12.0"',
    'C129 | line | ' + DENC + r' | 36 | contains "RSS_LIMIT_GB = 32.0  # CL1324 E9 a02 only"',
    'C130 | line | ' + NDPC + r' | 64 | contains "if g is not None and g > RSS_LIMIT_GB:"',
    'C131 | line | ' + K + r'\t1_run.py | 283 | contains "kernel.RSS_LIMIT_GB = s[' + "'worker_bytes'" + '] / 2 ** 30"',
    'C132 | line | ' + LK + r'\COMPARE_NAMED_01.txt | 14 | contains "ROW reader_r2.py \| 54ec7b5fbdca \| 520f92d4f31b \| 520f92d4f31b \| DIFFERENT \| EQUAL"',
    'C133 | line | ' + NDPR + r' | 133 | contains "# T1 only. A dtype conversion with copy=True can preserve Fortran order."',
    r'C134 | line | T5\cl1330_keyan10\t1\DELEGATED_T1_K6_ACCEPTANCE.json | 1 | contains "fixed19:67–90 和两版本差异"',
    'C135 | line | ' + LK + r'\COMPARE_NAMED_01.txt | 21 | contains "ROW fixed19.py \| b177bca95ed7 \| - \| d0cf2aff6e82 \| DIFFERENT \| no T1 file"',
    'C136 | line | ' + LK + r'\COMPARE_NAMED_01.txt | 17 | contains "ROW cl245_core.py \| d41f915f55ff \| d41f915f55ff \| d41f915f55ff \| EQUAL \| EQUAL"',
    'C137 | line | ' + LK + r'\COMPARE_NAMED_01.txt | 16 | contains "ROW capture19.py \| fa7260915feb \| - \| - \| no NDPNet file \| no NDPNet file"',
    'C138 | line | ' + LK + r'\COMPARE_SHARED_01.txt | 2 | contains "SHARED paths 52 \| equal 48 \| different 4"',
    'C139 | line | ' + S + r'\NOTE_TO_COORDINATOR_LOCKS_SIGNED_20261224.md | 19 | contains "照登记口径正控没有通过。负责人已同意给这一次首读限定例外"',
    'C140 | line | ' + S + r'\NOTE_TO_COORDINATOR_LOCKS_SIGNED_20261224.md | 20 | contains "例外要写进首读批示。"',
    r'C141 | line | T5\cl1329_keyan11\ORDER_TONGCHOU_LOCKS_PRESTART_20261224.md | 14 | contains "首读没有批。批示里要有例外那一句，我来请。"',
]
fill = hashlib.sha256(open(os.path.join(D, 'locks', 'fill_locks_01.py'), 'rb').read()).hexdigest()
CL = [c.replace('FILL_SHA', fill) for c in CL]
anchor = 'N01 | nocode | 分级说明，不断言代码\n```'
assert t.count(anchor) == 1
t = t.replace(anchor, '\n'.join(CL) + '\n' + anchor)
with open(DST, 'xb') as f:
    f.write(t.encode('utf-8'))
print('written', DST, len(t.encode('utf-8')), 'fill_locks_01.py', fill)
