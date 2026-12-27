"""Version 02 of make_release_final03_01.py (only change: the leftover check looks at the four cells themselves; 01 also
hit the words "〔批〕四格" in the new heading paragraph).
RELEASE_NDP_T1_FINAL03_20261224.md (定稿) from FINAL02 (c4355b22..., gated): each edit must match exactly once; new
file only.  Owner approval and coordinator start conditions of 2026-12-24 16:07 (ORDER_OWNER_T1_FIRST_READ_APPROVAL_
20261224.md) item 5: the 〔批〕 cells (end_ns, clearance, approval, times), the six start items, four disclosures.
end_ns 1798171200000000000 = 2026-12-25 12:00:00 +0800 (date -d gave 1798171200 s, UTC 04:00:00).
usage: make_release_final03_01.py <dir of the prelaunch files>"""
import hashlib, os, sys

D = sys.argv[1]
SRC = os.path.join(D, 'RELEASE_NDP_T1_FINAL02_20261224.md')
DST = os.path.join(D, 'RELEASE_NDP_T1_FINAL03_20261224.md')
src = open(SRC, 'rb').read()
assert hashlib.sha256(src).hexdigest() == 'c4355b2269949f57b00d3219ea28be8cbe330d4e75d0ab6a49d4a1a6037668f2'
t = src.decode('utf-8')
END_NS = 1798171200 * 10 ** 9
OLD6_HEAD = ('科研（11），Claude Code，写于 2026-12-24 14:26，台北时间。照统筹 12-24 验收第 1、2 条 [C84][C85] 和 12-24 安排第 1–3 条 [C109]。'
             '**这是定稿候选，不是放行，也不是首读批准。** 本稿取代定稿候选 01（RELEASE_NDP_T1_FINAL01_20261224.md，见 [C110]）；'
             '定稿候选 01 取代过草稿 01（见 [C86]）。比定稿候选 01 多了三样：〔锁〕三格由脚本从签字记录读出、与实际文件比对后填上；'
             '第五节写进起跑前三件（第 2a、2b、2c 步）的结果；第六、七节写进例外那一句和 MTR 用的核。**空格只剩〔批〕**：负责人的首读批示（clearance）、'
             '最晚起跑时间、起止时间。')
NEW6 = ('科研（11），Claude Code，写于 {{NOW}}，台北时间。照负责人 12-24 首读批示 [C142] 和统筹 12-24 起跑前六件第 5 条 [C143]。'
        '**负责人已批首读：一次，三颗，不重试；含 S5 正控那一句限定例外** [C142][C144]。本稿填齐〔批〕各格；起跑还要过统筹第 6 件：'
        '正式空跑一次，再只读核 MTR 各进程不在这 8 个核上 [C145]。'
        '本稿取代定稿候选 02（RELEASE_NDP_T1_FINAL02_20261224.md，见 [C146]）；定稿候选 02 是照统筹 12-24 验收第 1、2 条 [C84][C85] 和安排第 1–3 条 [C109] 出的，'
        '取代过定稿候选 01（见 [C110]）和草稿 01（见 [C86]）。比定稿候选 02 多了：〔批〕四格（最晚起跑时间、clearance、首读批示、起止时间）；'
        '第五节写进统筹 16:07 起跑前六件的结果；第六节加四条（dev35.tar.sha256 怎么核、S5 构造没做过泄漏复核、K6_pass 这个名字、跨家族复核各条的去向）。')
SIX = (
    '10. dev35.tar.sha256（统筹第 3 条，主线总表 2a 问的一句）[C161]：读它的是 main.py 33 行，把每一行读成“文件名到摘要”的表 [C162]'
    '（我在 p01 包和 kit05 的 .py 里搜过，别处没有读它的）；36 行对 34 行点名的各件逐个比摘要 [C163]；首行整包 dev35.tar 那一行也在表里，'
    '但没有哪一行去查它，所以只按逐文件摘要核。NDPNet 那份里 cl298_core.py 一行的摘要与包里的文件相同（a197e7db…）[C164][C165]；'
    '这一核在 version() 里每次都走，r10 空跑也过了 [C89]。\n'
    '11. S5 的构造没做过泄漏复核：DenseTNT 那次复核“未发现泄漏阻断”的结论管不到 S5 自己的构造程序；解读正控时要写明 [C166]。\n'
    '12. main.py 373 行的阶段名叫 K6_pass [C167]；原端对这一项只核对象身份和阶段名（t1_site.py 288 行）[C176]，不看正控的结果；'
    '对外不能据这个名字写成“已过门” [C168]。\n'
    '13. 跨家族复核 16 条的去向（主线总表分的类）：读数口径上要写的，第 01、04、11、09 条 [C169]；只在发生时才写的运行事故，第 02、03、16 条 [C170]；'
    '收货时核的，第 06、07、13、14 条 [C171]；第 10、12 条不成立，第 15 条已改，第 08 条只影响补充列 [C174]。第 01 条读后报实际跳过的窗数，'
    'NDPNet 预计跳过 0 窗 [C172]。FDE 读后规则加了分支：缺记录的那一颗在主 joint 里本来没过门槛时，FDE 合并值先不读，报主线总表判 [C173]。')
FIVE9 = (
    '9. 起跑前六件（统筹 16:07）[C151]：\n'
    '   - 第 1 件：正式空跑在 t1_run.py 352 行就返回，走不到 M bind [C152]；包外两步都通过：82 行的条件在 5,858 窗上逐窗核过，'
    '三个必须不通过的改动都被拒 [C153][C154]；真的 M bind 用正式配置走完正式分支，用时 271.3 秒 [C155][C156]。\n'
    '   - 第 2 件：走查表定稿第 61 行、第 25b 行已照改 [C157][C173][C159]。\n'
    '   - 第 3 件：答话见第六节第 10 条。\n'
    '   - 第 4 件：资格回执已核，窗数 5,858（241 记录 #11465）[C158]，写进走查表定稿第 17 行和第四节第 8 条 [C159]。\n'
    '   - 第 5 件：本稿和走查表、证据清单的定稿 [C159][C160]。\n'
    '   - 第 6 件：起跑前的两段脚本做，结果写进起跑报告。')
EDITS = [
    ('# NDPNet T1 首读放行件（定稿候选 02）', '# NDPNet T1 首读放行件（定稿）'),
    ('签发之前都能改正 [N01]。\nAction: none', '起跑之前都能改正 [N01]。\nAction: truth-read'),
    (OLD6_HEAD, NEW6),
    ('12-24 11:48 第 10a 步检查结束时这个目录仍不存在 [C87]。',
     '12-24 11:48 第 10a 步、16:18 第 2e 步检查结束时，这个目录都不存在 [C87][C147]。'),
    ('| 最晚起跑时间（会话 end_ns） | 〔批〕 | t1_run.py 176 行 [C33] | — |',
     '| 最晚起跑时间（会话 end_ns） | %d，即 2026-12-25 12:00:00 台北时间（04:00:00 UTC）的纳秒数；过了这个时刻，原端在会话检查就停，不起跑 '
     '| t1_run.py 176 行 [C33] | 负责人首读批示 [C148] |' % END_NS),
    ('| clearance | 负责人首读批示的摘要；DenseTNT T1 填的是负责人的裁定 [C42] | 〔批〕 |',
     '| clearance | `440c056d9ba155eab8ed8e4a4e55ec84c9fd8b535593561846a7b37df51bb915`：负责人首读批示原文记录 CLEARANCE_OWNER_NDP_T1_FIRST_READ_20261224.md [C149]，'
     '三行与收到的原文逐字相同 [C142][C144][C148]；DenseTNT T1 填的是负责人的裁定 [C42] | 〔批〕已填 |'),
    ('| release_sha256 | 本放行件定稿后的摘要，写进会话；原端核这一份 [C44] | 定稿时算 |',
     '| release_sha256 | 本放行件（定稿，过闸填好时间之后）的摘要，写进会话；原端核 launch/RELEASE.md 是不是这一份 [C44] | 起跑脚本带上 |'),
    ('S5 收货已经统筹验收 [C84]。', 'S5 收货已经统筹验收 [C84]。统筹 16:07 第 6 条要求正式空跑之后再只读核一次 [C145]。'),
    ('3. 首读仍要负责人批（第七节）[C71]。由外层启动方起，只起一次，不重试 [C49]。',
     '3. 负责人已批首读（第七节）[C142]；须在 2026-12-25 12:00（台北时间）前起跑，过时未起跑重新请批 [C148]。由外层启动方 t1_outer.py 起 [C175]，只起一次，不重试 [C49]。'
     '原来的条件“首读仍要负责人批”见 [C71]。'),
    ('详见走查表定稿候选 02 第 16、19 行。', '详见走查表定稿第 16、19 行。'),
    ('（走查表定稿候选 02 第 14b、22b、24、25b 行和第二节），逐条判断在给统筹的报告里；正式程序一字未改。',
     '（走查表定稿第 14b、22b、24、25b 行和第二节）；统筹 15:20 定了不改正式程序，照披露和读后规则办 [C150]；正式程序一字未改。'),
    ('与有无替换菜单一一对应，不合 0 行 [C125]。', '与有无替换菜单一一对应，不合 0 行 [C125]。\n' + FIVE9),
    ('统筹来请 [C139][C140][C141]。', '统筹来请 [C139][C140][C141]。批示第二行就是这一句 [C144]。\n' + SIX),
    ('- 首读批示：〔批〕（须含例外那一句，见第六节第 9 条）',
     '- 首读批示：负责人 2026-12-24 批，本会话 16:07:08 收到；原文三行见 CLEARANCE_OWNER_NDP_T1_FIRST_READ_20261224.md [C149]；'
     '第一行“批准 NDPNet WOMD T1 首读，一次，三颗，不重试。”[C142]；第二行就是例外那一句 [C144]。'),
    ('- 起止时间：〔批〕', '- 起止时间：自发出时起生效；须在 2026-12-25 12:00（台北时间）前起跑；过时未起跑，重新请批 [C148]。'),
]
for old, new in EDITS:
    n = t.count(old)
    assert n == 1, (n, old[:70])
    t = t.replace(old, new)
assert '| 〔批〕 |' not in t and '〔批〕 |\n' not in t and '首读批示：〔批〕' not in t and '起止时间：〔批〕' not in t and t.count('〔批〕已填') == 1
ORD = r'T5\cl1329_keyan11\ORDER_OWNER_T1_FIRST_READ_APPROVAL_20261224.md'
REP = r'T5\cl_mainline_ndp_prestart_20261224\REPLY_TO_COORDINATOR_NDP_PRESTART_20261224.md'
MP = r'T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main'
DEV = r'T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate'
K = r'T5\cl1329_keyan11\ndp_t1\r5\kit05\t1'
O = r'T5\cl1329_keyan11\ndp_t1\r5\l241'
P = r'T5\cl1329_keyan11\ndp_t1_prelaunch'
CL = [
    'C142 | line | ' + ORD + ' | 3 | contains "批准 NDPNet WOMD T1 首读，一次，三颗，不重试。"',
    'C143 | line | ' + ORD + ' | 16 | contains "出走查表、证据清单、放行件定稿，填〔批〕各格，过闸。"',
    'C144 | line | ' + ORD + ' | 4 | contains "批准 NDPNet WOMD 这一次首读的限定例外：S5 正控照登记口径未通过，按主线总表的判读与建议，一次读取并披露全部局限；原指标、阈值和一次性范围不变。"',
    'C145 | line | ' + ORD + ' | 17 | contains "正式空跑一次：摘要须是 aad37f41…，其余各项与放行件相同；再只读核 MTR 各进程不在这 8 个核上。都过才起，只起一次。"',
    'C146 | sha | ' + P + r'\RELEASE_NDP_T1_FINAL02_20261224.md | c4355b2269949f57b00d3219ea28be8cbe330d4e75d0ab6a49d4a1a6037668f2',
    'C147 | line | ' + O + r'\run_chk82b_01_call01.txt | 36 | contains "AFTER real_root=ABSENT restricted=ABSENT"',
    'C148 | line | ' + ORD + ' | 5 | contains "本批示自发出时起生效，须在 2026-12-25 12:00（台北时间）前起跑；过时未起跑，重新请批。"',
    r'C149 | sha | T5\cl1329_keyan11\CLEARANCE_OWNER_NDP_T1_FIRST_READ_20261224.md | 440c056d9ba155eab8ed8e4a4e55ec84c9fd8b535593561846a7b37df51bb915',
    r'C150 | line | T5\cl1329_keyan11\ORDER_TONGCHOU_ACCEPT_E49F_GRANK_20261224.md | 4 | contains "第 02、05 条不改正式程序，照你写的披露和读后规则办。"',
    'C151 | line | ' + ORD + ' | 11 | contains "起跑前做完，都不碰标签："',
    'C152 | line | ' + K + r'\t1_run.py | 352 | contains "if dry:"',
    'C153 | line | ' + O + r'\run_chk82_01_call01.txt | 12 | contains "BASE windows 5858 history_ok 5858 context_ok 5858 with_menu 3247 failures 0"',
    'C154 | line | ' + O + r'\run_chk82_01_call01.txt | 17 | contains "CHK82_RESULT PASS base True mustfail 3 of 3"',
    'C155 | line | ' + O + r'\run_chk82b_01_call01.txt | 35 | contains "CHK82B_RESULT PASS"',
    'C156 | line | ' + O + r'\run_chk82b_01_call01.txt | 33 | contains "SECONDS 271.3 PEAK_KIB 2468368"',
    'C157 | line | ' + ORD + ' | 13 | contains "走查表第 61 行改成“没读到真值；算不算占用由负责人定”"',
    'C158 | line | ' + ORD + ' | 15 | contains "资格回执已核：文件在，窗数 5858（241 记录 #11465）。"',
    'C159 | sha | ' + P + r'\WALK_NDP_T1_FINAL03_20261224.md | 155bc797088d0283d014b1cc55493e8660e2ac01e9ef9065b6d0d90af6a610f9',
    'C160 | sha | ' + P + r'\EVIDENCE_NDP_T1_FINAL03_20261224.md | 952364883a93bc1f81c382131a735aa9e17b893541cce2b13676c93231623c7b',
    'C161 | line | ' + ORD + ' | 14 | contains "回主线总表一句：dev35.tar.sha256 程序是不是只按逐文件摘要核。"',
    'C162 | line | ' + MP + r'\main.py | 33 | contains "members={line[66:]:line[:64]"',
    'C163 | line | ' + MP + r'\main.py | 36 | contains "need(l.digest(p)==members[k]"',
    'C164 | line | ' + DEV + r'\dev35.tar.sha256 | 30 | contains "a197e7db61ed39fbb4892c5fd5087c33bb7f90d49deda76b003ea8ae34772fc6  cl298/cl298_core.py"',
    'C165 | sha | ' + DEV + r'\dev35\cl298\cl298_core.py | a197e7db61ed39fbb4892c5fd5087c33bb7f90d49deda76b003ea8ae34772fc6',
    'C166 | line | ' + REP + ' | 23 | contains "所以那次“未发现泄漏阻断”的结论"',
    'C167 | line | ' + MP + r'\main.py | 373 | contains "K6_pass"',
    'C168 | line | ' + REP + ' | 26 | contains "对外不能据这个名字写成“已过门”"',
    'C169 | line | ' + REP + ' | 43 | contains "第 01 条，未来帧无效的窗被跳过，读后报实际跳过的窗数；第 04、11 条"',
    'C170 | line | ' + REP + ' | 44 | contains "只在发生时才写的运行事故**：第 02、03、16 条"',
    'C171 | line | ' + REP + ' | 45 | contains "证据可信度，收货时核**：第 06、07、13、14 条"',
    'C172 | line | ' + REP + ' | 48 | contains "回执在、窗数是 5,858，NDPNet 这边预计跳过 0 窗"',
    'C173 | line | ' + ORD + ' | 13 | contains "缺记录的那一颗本来没过门槛时，先不读，报主线总表判"',
    'C174 | line | ' + REP + ' | 46 | contains "第 10、12 条不成立，第 15 条已改，第 08 条只影响补充列"',
    'C175 | exec | ' + K + r'\t1_outer.py | 6606e5bc1412be38597699aca1f451be346485fd6963727d6aadafe546572602',
    'C176 | line | ' + K + r"\t1_site.py | 288 | contains " + '"' + "stage in ('K6_pass', 'fixed_output_and_CL1278')" + '"',
]
anchor = 'N01 | nocode | 分级说明，不断言代码\n'
assert t.count(anchor) == 1
t = t.replace(anchor, '\n'.join(CL) + '\n' + anchor)
with open(DST, 'xb') as f:
    f.write(t.encode('utf-8'))
print('written', DST, len(t.encode('utf-8')))
