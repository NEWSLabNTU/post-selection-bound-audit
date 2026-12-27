"""EVIDENCE_NDP_T1_FINAL03_20261224.md (定稿) from FINAL02 (5291beab..., gated): each edit must match exactly once;
new file only.  Owner approval and coordinator start conditions of 2026-12-24 16:07 (ORDER_OWNER_T1_FIRST_READ_
APPROVAL_20261224.md) item 5; rows 40-45 for items 1, 4, 6, the owner's approval and the 15:20 G_rank item.
usage: make_evidence_final03_01.py <dir of the prelaunch files>"""
import hashlib, os, sys

D = sys.argv[1]
SRC = os.path.join(D, 'EVIDENCE_NDP_T1_FINAL02_20261224.md')
DST = os.path.join(D, 'EVIDENCE_NDP_T1_FINAL03_20261224.md')
src = open(SRC, 'rb').read()
assert hashlib.sha256(src).hexdigest() == '5291beab82e2e4ae12981b17c49ca63911fdb940d52e30dac53d0467cdaef299'
t = src.decode('utf-8')
ROWS = (
    '| 40 | 统筹 12-24 16:07 第 1 条：M 82 行的上下文覆盖，正式空跑走不到就在包外逐窗核 [C127] | 调用记录 #11466 与检查程序 chk82_01.py [C128] | '
    '包外程序，照 M 56–82 行的次序，用 M 自己的函数 [C129] | ssh 包装器日志和本机调用记录一直在 | 统筹 | **已在首读前留下**：通过 [C130]；5,858 窗都过，'
    '三个必须不通过的改动都被拒 [C131] |\n'
    '| 41 | 同上，我加的一项：M bind 在 82 行之外只在正式起跑才走的分支，从产量核对起 [C132] | 调用记录 #11467 与检查程序 chk82b_01.py [C133] | '
    '真的 M bind，正式配置 | 同上 | 统筹 | **已在首读前留下**：通过 [C134]；5,858 窗、3,299,254 个动作，用时 271.3 秒 [C135][C136] |\n'
    '| 42 | 统筹 12-24 15:20 第 3 条：G_rank 一步的内存上界 [C137] | 调用记录 #11464、检查程序 chk13_01.py 与报告 [C138][C139] | 包外程序 | 同上 | 统筹 | '
    '**已在首读前留下**：每步至多 539,712 行 [C140]；推的峰值 18.24 GiB，是 32 GiB 的 57% [C139] |\n'
    '| 43 | 跨家族复核第 01 条；统筹 16:07 第 4 条 [C141] | 资格回执的只读核对，241 记录 #11465 | MTR WOMD 会话做的只读核对，不是本会话跑的 | 241 上的调用记录 | '
    '统筹已核 | **已在首读前留下**（统筹转来的结果）：文件在，窗数 5,858 [C141]；读后另报实际跳过的窗数，从 12 号的普查数出 [C142] |\n'
    '| 44 | 负责人首读批示，含例外那一句 [C143] | 批示原文记录 CLEARANCE_OWNER_NDP_T1_FIRST_READ_20261224.md；会话的 clearance 一格填它的摘要 | '
    '本会话照收到的原文写 | 一直在 | 原端核格式；主线总表 | **已在首读前留下**：摘要 440c056d… [C144] |\n'
    '| 45 | 统筹 16:07 第 6 条：正式空跑一次，数值清单摘要须是 aad37f41…，其余各项与放行件相同；再只读核 MTR 各进程不在这 8 个核上 [C145] | '
    '正式空跑那一行；MTR 各进程允许用的核 | 起跑前的两段脚本，写在正式根的 launch/ 下和本机调用记录里 | 一直在 | 统筹 | **起跑前会留下** |')
EDITS = [
    ('# NDPNet T1 首读证据清单（定稿候选 02）', '# NDPNet T1 首读证据清单（定稿）'),
    ('首读批准之前都能改正 [N01]。', '起跑之前都能改正 [N01]。'),
    ('科研（11），Claude Code，写于 2026-12-24 14:22，台北时间。照统筹 12-24 安排第 2、3 条 [C101]。**这是定稿候选，不是放行。** '
     '与走查表定稿候选 02、放行件定稿候选 02 配套。',
     '科研（11），Claude Code，写于 {{NOW}}，台北时间。照统筹 12-24 起跑前六件第 5 条 [C125]。**这是定稿。** 负责人已批首读 [C126]。'
     '与走查表定稿、放行件定稿（都是 FINAL03）配套。'),
    ('**本稿取代定稿候选 01（EVIDENCE_NDP_T1_FINAL01_20261224.md，见 [C102]）**；定稿候选 01 是照统筹 12-24 验收第 2 条出的 [C01]，'
     '它取代过草稿 03（见 [C02]）、02、01。本稿改一行、加三行，其余各行照定稿候选 01，编号和所引行号不变：19 号改正，定稿候选 01 写成“拿不到”是错的，'
     '跨家族复核第 06 条也指出了；新加 37–39 号：补充一第三节的逐窗的量、第 2b 步的定位记录、第 2c 步的计数。',
     '**本稿取代定稿候选 02（EVIDENCE_NDP_T1_FINAL02_20261224.md，见 [C123]）**；定稿候选 02 是照统筹 12-24 安排第 2、3 条出的 [C101]，'
     '取代过定稿候选 01（见 [C102]）；定稿候选 01 是照统筹 12-24 验收第 2 条出的 [C01]，它取代过草稿 03（见 [C02]）、02、01。'
     '本稿只加 40–45 号（统筹 16:07 起跑前六件、15:20 第 3 条），其余各行照定稿候选 02，编号和所引行号不变；'
     '定稿候选 02 改过 19 号（候选 01 写成“拿不到”是错的，跨家族复核第 06 条也指出了），加过 37–39 号。'),
    ('| **已在首读前留下**：程序自检通过 [C122]；个数见 37 号 |',
     '| **已在首读前留下**：程序自检通过 [C122]；个数见 37 号 |\n' + ROWS),
    ('**仍开着的：** 23 号的计算程序（统筹第 4 条，不挡首读）。',
     '**仍开着的：** 23 号的计算程序（统筹第 4 条，不挡首读）；45 号由起跑前的两段脚本留下。'),
]
for old, new in EDITS:
    n = t.count(old)
    assert n == 1, (n, old[:70])
    t = t.replace(old, new)
ORD = r'T5\cl1329_keyan11\ORDER_OWNER_T1_FIRST_READ_APPROVAL_20261224.md'
REP = r'T5\cl_mainline_ndp_prestart_20261224\REPLY_TO_COORDINATOR_NDP_PRESTART_20261224.md'
MP = r'T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main'
O = r'T5\cl1329_keyan11\ndp_t1\r5\l241'
CL = [
    r'C123 | sha | T5\cl1329_keyan11\ndp_t1_prelaunch\EVIDENCE_NDP_T1_FINAL02_20261224.md | 5291beab82e2e4ae12981b17c49ca63911fdb940d52e30dac53d0467cdaef299',
    'C125 | line | ' + ORD + ' | 16 | contains "出走查表、证据清单、放行件定稿，填〔批〕各格，过闸。"',
    'C126 | line | ' + ORD + ' | 3 | contains "批准 NDPNet WOMD T1 首读，一次，三颗，不重试。"',
    'C127 | line | ' + ORD + ' | 12 | contains "确认正式空跑会不会走到它；走不到，就用包外小程序在真实无标签输入上对 5,858 窗逐窗核同一个条件"',
    'C128 | sha | ' + O + r'\chk82_01.py | 2699a2c9950ddc4014e99225a18bfc5add83f636350f0fb0684ad4a1b925222e',
    'C129 | line | ' + MP + r'\main.py | 82 | contains "context coverage"',
    'C130 | line | ' + O + r'\run_chk82_01_call01.txt | 17 | contains "CHK82_RESULT PASS base True mustfail 3 of 3"',
    'C131 | line | ' + O + r'\run_chk82_01_call01.txt | 12 | contains "BASE windows 5858 history_ok 5858 context_ok 5858 with_menu 3247 failures 0"',
    'C132 | line | ' + MP + r'\main.py | 104 | contains "production counts"',
    'C133 | sha | ' + O + r'\chk82b_01.py | dafc22b81a1e1c1effadd0ff956982efcdaae81345821cd126c817d78f900fbd',
    'C134 | line | ' + O + r'\run_chk82b_01_call01.txt | 35 | contains "CHK82B_RESULT PASS"',
    'C135 | line | ' + O + r'\run_chk82b_01_call01.txt | 29 | contains "BIND returned windows 5858 actions 3299254 seeds [20261006, 20261007, 20261008]"',
    'C136 | line | ' + O + r'\run_chk82b_01_call01.txt | 33 | contains "SECONDS 271.3 PEAK_KIB 2468368"',
    r'C137 | line | T5\cl1329_keyan11\ORDER_TONGCHOU_ACCEPT_E49F_GRANK_20261224.md | 6 | contains "第 13 条现在算，不碰标签。"',
    'C138 | sha | ' + O + r'\chk13_01.py | 44f580436a312b7fcc52f1fc973c5bb616562fdede16c6e6be09a22e93cf80cb',
    r'C139 | sha | T5\cl1329_keyan11\REPORT_GRANK_BOUND_20261224.md | 0484b56d4a6ec527e1e58842fa50be033c93a69d98fafed6b4095054079d79f3',
    'C140 | line | ' + O + r'\run_chk13_01_call01.txt | 11 | contains "A_BOUND rows_max 539712 = 65536 + 64*31* 239"',
    'C141 | line | ' + ORD + ' | 15 | contains "资格回执已核：文件在，窗数 5858（241 记录 #11465）。"',
    'C142 | line | ' + REP + ' | 43 | contains "第 01 条，未来帧无效的窗被跳过，读后报实际跳过的窗数"',
    'C143 | line | ' + ORD + ' | 4 | contains "批准 NDPNet WOMD 这一次首读的限定例外：S5 正控照登记口径未通过"',
    r'C144 | sha | T5\cl1329_keyan11\CLEARANCE_OWNER_NDP_T1_FIRST_READ_20261224.md | 440c056d9ba155eab8ed8e4a4e55ec84c9fd8b535593561846a7b37df51bb915',
    'C145 | line | ' + ORD + ' | 17 | contains "正式空跑一次：摘要须是 aad37f41…，其余各项与放行件相同；再只读核 MTR 各进程不在这 8 个核上。"',
]
anchor = 'N01 | nocode | 分级说明，不断言代码\n```'
assert t.count(anchor) == 1
t = t.replace(anchor, '\n'.join(CL) + '\n' + anchor)
with open(DST, 'xb') as f:
    f.write(t.encode('utf-8'))
print('written', DST, len(t.encode('utf-8')))
