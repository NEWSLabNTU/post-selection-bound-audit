"""Version 02 of make_walk_final03_01.py (only change: the supersedes sentence cites C01 and C162 again, so no claim is left unused).
WALK_NDP_T1_FINAL03_20261224.md (定稿) from FINAL02 (39f3e73a..., gated): each edit must match exactly once; new
file only.  Owner approval and coordinator start conditions of 2026-12-24 16:07 (ORDER_OWNER_T1_FIRST_READ_APPROVAL_
20261224.md) items 1, 2, 4 and 5.  Two claims quote whole output lines; they are read from the output files here.
usage: make_walk_final03_01.py <dir of the prelaunch files>"""
import hashlib, os, sys

D = sys.argv[1]
SRC = os.path.join(D, 'WALK_NDP_T1_FINAL02_20261224.md')
DST = os.path.join(D, 'WALK_NDP_T1_FINAL03_20261224.md')
L241 = os.path.join(D, '..', 'ndp_t1', 'r5', 'l241')
src = open(SRC, 'rb').read()
assert hashlib.sha256(src).hexdigest() == '39f3e73ae497b77d9c9a8cce3fa88b486777a96b818fa2aa7fdb6d016b11c0ad'
t = src.decode('utf-8')


def out_line(name, n, must):
    lines = open(os.path.join(L241, name), encoding='utf-8').read().split('\n')
    s = lines[n - 1].strip()
    assert s.startswith(must) and ' | ' not in s and '"' not in s, (name, n)
    return s


G82 = out_line('run_chk82_01_call01.txt', 16, 'GUARD refused [] outside_opened [')
G82B = out_line('run_chk82b_01_call01.txt', 34, 'GUARD refused [] outside_opened [')

EDITS = [
    ('# NDPNet T1 首读走查表（定稿候选 02）', '# NDPNet T1 首读走查表（定稿）'),
    ('首读批准之前都能改正 [N01]。', '起跑之前都能改正 [N01]。'),
    ('科研（11），Claude Code，写于 2026-12-24 14:24，台北时间。照统筹 12-24 验收第 2 条 [C01] 和 12-24 安排第 2、3 条 [C162]。'
     '**这是定稿候选，不是放行，也不是首读批准。** 没有读真数据；',
     '科研（11），Claude Code，写于 {{NOW}}，台北时间。照统筹 12-24 起跑前六件的第 2、4、5 条 [C190][C191][C192]。'
     '**这是定稿。** 负责人已批首读：一次，三颗，不重试 [C193]。起跑还要过第 6 件：正式空跑一次，再只读核 MTR 各进程不在这 8 个核上 [C194]。没有读真数据；'),
    ('**本稿取代定稿候选 01（WALK_NDP_T1_FINAL01_20261224.md，见 [C163]）**；定稿候选 01 取代过草稿 03（见 [C02]）、02、01，'
     '并进了 r10 的空跑 [C03] 和第 10a 步的检查 [C04]。本稿改四处，其余照定稿候选 01：第 10a 行并进第 2b 步（真实定位文件上走全）；'
     '第 24、25 行的先后照代码改正（跨家族复核第 15 条）；加 14b、22b、25b 三行（复核第 02、05 条）；第二节加三种状态（复核第 02、03 条）。',
     '**本稿取代定稿候选 02（WALK_NDP_T1_FINAL02_20261224.md，见 [C195]）**；定稿候选 02 是照统筹验收第 2 条 [C01] 和安排第 2、3 条 [C162] 出的，取代过定稿候选 01（见 [C163]）、草稿 03（见 [C02]）、02、01，'
     '并进了 r10 的空跑 [C03] 和第 10a 步的检查 [C04]。本稿改五处，其余照定稿候选 02：第 11 行写明 M bind 的正式分支已在包外走过（统筹第 1 条）；'
     '第 17 行加跨家族复核第 01 条的答案（统筹第 4 条）；第 19 行加 G_rank 一步的内存上界；第 25b 行加 FDE 读后规则的分支，第二节最后一种状态改写法（统筹第 2 条）；'
     '第三、四节照上更新。'),
    ('| ordered、dbs | 不符；花费前 | 这一号 | r03、r04、r07、r08 在 241 真实输入上；S5 用同一函数 |',
     '| ordered、dbs | 不符；花费前 | 这一号 | 演练 r03、r04、r07、r08 在 241 真实输入上走的是演练那一支：82 行跳过，109 行就返回，'
     '后面的正式分支都没走 [C196][C198][C197]；正式空跑在 R 352 行就返回，也走不到 M bind [C199]。**统筹第 1 条补上了**：第 2d 步在 5,858 窗上逐窗核 82 行的条件，'
     '三个必须不通过的改动都被拒 [C200][C201]；第 2e 步用正式配置调真的 M bind 一次，走完正式分支（三份账本、S0/F0 扫描、次序、检查点），'
     '返回 5,858 窗、3,299,254 个动作，用时 271.3 秒 [C202][C203][C204] |'),
    ('| 任何异常、内存超限；花费后 | 整个首读 | 演练自造真值；r08 峰值 16,974,884,864 字节，在 22,372,084 KiB 之下 [C103] |',
     '| 任何异常、内存超限；花费后 | 整个首读 | 演练自造真值；r08 峰值 16,974,884,864 字节，在 22,372,084 KiB 之下 [C103]。'
     '跨家族复核第 01 条（未来帧无效的窗被跳过）：资格回执已核，文件在，窗数 5,858（241 记录 #11465）[C191]；NDPNet 预计跳过 0 窗 [C209]；'
     '读后报实际跳过的窗数 [C214] |'),
    ('S5 跑过全步数但是 1 个线程 [C114]。旁证：DenseTNT T1 用同一份策略代码（policies.py、core.py 摘要相同）和代码默认的 8 线程跑完 [C115][C116][C117][C118] |',
     'S5 跑过全步数但是 1 个线程 [C114]。旁证：DenseTNT T1 用同一份策略代码（policies.py、core.py 摘要相同）和代码默认的 8 线程跑完 [C115][C116][C117][C118]。'
     'G_rank 一步的内存上界（统筹 15:20 第 3 条）：每步至多 539,712 行 [C211]；这么多行的一步在 r10 根里实测不抬高峰值 [C223]，上界取表建好后的峰值减底，'
     '2,552,816 KiB [C220]；加 r08 整链峰值 16,577,036 KiB [C103]，不超过 19,129,852 KiB（18.24 GiB），是 32 GiB 的 57%；推算见报告 [C221] |'),
    ('FDE 合并的状态不是 complete 就不读它的合并值 | r08 三颗齐全那一支',
     'FDE 合并的状态不是 complete 就不读它的合并值；**分支：缺记录的那一颗在主 joint 里本来没过门槛时，FDE 合并值也先不读，报主线总表判** [C205][C206] | r08 三颗齐全那一支'),
    ('| reserve 记录写了，.done 没建成 | 只有记录文件 | 不算用过（committed 只看 .done）[C186] | 没读到真值；同上 |',
     '| reserve 记录写了，.done 没建成 | 只有记录文件 | 程序不算（committed 只看 .done）[C186] | 没读到真值；算不算占用由负责人定 [C207] |'),
    ('- 第 2c 步（12-24 14:13，只读 r08 受限件，只数个数）：通过；个数见证据清单定稿候选 02 第 37 号 [C188]。',
     '- 第 2c 步（12-24 14:13，只读 r08 受限件，只数个数）：通过；个数见证据清单定稿候选 02 第 37 号 [C188]。\n'
     '- G_rank 一步的内存上界（12-24 15:23，在 r10 的根里，241 记录 #11464）：见第 19 行 [C211][C221]。\n'
     '- 第 2d 步（12-24 16:12，在 r10 的根里，241 记录 #11466）：通过；82 行的条件逐窗核过 5,858 窗，三个必须不通过的改动都被拒 [C200][C201]；'
     '护栏拒绝 0 次，根和解释器之外只打开名册、缓存、特征三份 [C210]。\n'
     '- 第 2e 步（12-24 16:13–16:18，在 r10 的根里，241 记录 #11467）：通过；真的 M bind 用正式配置走完正式分支 [C202][C204]；'
     '护栏拒绝 0 次，根和解释器之外只打开三份账本、它们的清单、落地记录和三份无标签输入 [C212]。'),
    ('1. 放行件的〔批〕各格；〔锁〕三格已由脚本填进放行件定稿候选 02。',
     '1. 放行件的〔批〕各格：已填进放行件定稿（最晚起跑时间、clearance、首读批示、起止时间）。'),
    ('3. 第 10 步用正式值过 adapter：在 begin 之后、第一颗 reserve 之前；失败用掉这一号，不用颗。同一个 evidence_link 在第 6 步由正式空跑核过。',
     '3. 第 10 步用正式值过 adapter：在 begin 之后、第一颗 reserve 之前；失败用掉这一号，不用颗。同一个 evidence_link 在第 6 步由正式空跑核过。'
     '第 11 步 M bind 的正式分支已由第 2d、2e 步在包外走过（见第三节）。'),
    ('7. 跨家族复核找出的花费之后才会出错的步骤：逐条判断见给统筹的报告；我都不改正式程序，等统筹定。',
     '7. 跨家族复核找出的花费之后才会出错的步骤：统筹 15:20 定了，第 02、05 条不改正式程序，照披露和读后规则办 [C213]。'
     '主线总表分了三类：读数口径上要写的，第 01、04、11、09 条 [C214]；只在发生时才写的运行事故，第 02、03、16 条 [C215]；收货时核的，第 06、07、13、14 条 [C216]。\n'
     '8. 跨家族复核第 01 条：资格回执已核，文件在，窗数 5,858（241 记录 #11465）[C191]；NDPNet 预计跳过 0 窗 [C209]；读后报实际跳过的窗数。\n'
     '9. 主线总表看过 2a 的不同，不挡起跑 [C217]。dev35.tar.sha256 由 M 33 行读进一张“文件名到摘要”的表，36 行逐个核 34 行点名的各件 [C218][C219]；'
     '首行整包那一行在表里，但没有哪一行去查它（统筹第 3 条，答话写进给统筹的报告）。'),
]
for old, new in EDITS:
    n = t.count(old)
    assert n == 1, (n, old[:70])
    t = t.replace(old, new)
ORD = r'T5\cl1329_keyan11\ORDER_OWNER_T1_FIRST_READ_APPROVAL_20261224.md'
REP = r'T5\cl_mainline_ndp_prestart_20261224\REPLY_TO_COORDINATOR_NDP_PRESTART_20261224.md'
MP = r'T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main'
K = r'T5\cl1329_keyan11\ndp_t1\r5\kit05\t1'
O = r'T5\cl1329_keyan11\ndp_t1\r5\l241'
CL = [
    'C190 | line | ' + ORD + ' | 13 | contains "照主线总表答复改两处写法"',
    'C191 | line | ' + ORD + ' | 15 | contains "资格回执已核：文件在，窗数 5858（241 记录 #11465）。写进走查表第 01 条。"',
    'C192 | line | ' + ORD + ' | 16 | contains "出走查表、证据清单、放行件定稿，填〔批〕各格，过闸。"',
    'C193 | line | ' + ORD + ' | 3 | contains "批准 NDPNet WOMD T1 首读，一次，三颗，不重试。"',
    'C194 | line | ' + ORD + ' | 17 | contains "再只读核 MTR 各进程不在这 8 个核上。都过才起，只起一次。"',
    r'C195 | sha | T5\cl1329_keyan11\ndp_t1_prelaunch\WALK_NDP_T1_FINAL02_20261224.md | 39f3e73ae497b77d9c9a8cce3fa88b486777a96b818fa2aa7fdb6d016b11c0ad',
    'C196 | line | ' + MP + r'\main.py | 80 | contains "if not rehearsal:"',
    'C197 | line | ' + MP + r'\main.py | 109 | contains "return ordered,fixture"',
    'C198 | line | ' + MP + r'\main.py | 82 | contains "context coverage"',
    'C199 | line | ' + K + r'\t1_run.py | 352 | contains "if dry:"',
    'C200 | line | ' + O + r'\run_chk82_01_call01.txt | 12 | contains "BASE windows 5858 history_ok 5858 context_ok 5858 with_menu 3247 failures 0"',
    'C201 | line | ' + O + r'\run_chk82_01_call01.txt | 17 | contains "CHK82_RESULT PASS base True mustfail 3 of 3"',
    'C202 | line | ' + O + r'\run_chk82b_01_call01.txt | 29 | contains "BIND returned windows 5858 actions 3299254 seeds [20261006, 20261007, 20261008]"',
    'C203 | line | ' + O + r'\run_chk82b_01_call01.txt | 33 | contains "SECONDS 271.3 PEAK_KIB 2468368"',
    'C204 | line | ' + O + r'\run_chk82b_01_call01.txt | 35 | contains "CHK82B_RESULT PASS"',
    'C205 | line | ' + ORD + ' | 13 | contains "缺记录的那一颗本来没过门槛时，先不读，报主线总表判"',
    'C206 | line | ' + REP + ' | 37 | contains "这种情况请不要直接丢：先不读，报我判"',
    'C207 | line | ' + ORD + ' | 13 | contains "走查表第 61 行改成“没读到真值；算不算占用由负责人定”"',
    'C209 | line | ' + REP + ' | 48 | contains "回执在、窗数是 5,858，NDPNet 这边预计跳过 0 窗"',
    'C210 | line | ' + O + r'\run_chk82_01_call01.txt | 16 | contains "' + G82 + '"',
    'C211 | line | ' + O + r'\run_chk13_01_call01.txt | 11 | contains "A_BOUND rows_max 539712 = 65536 + 64*31* 239"',
    'C212 | line | ' + O + r'\run_chk82b_01_call01.txt | 34 | contains "' + G82B + '"',
    r'C213 | line | T5\cl1329_keyan11\ORDER_TONGCHOU_ACCEPT_E49F_GRANK_20261224.md | 4 | contains "第 02、05 条不改正式程序，照你写的披露和读后规则办。"',
    'C214 | line | ' + REP + ' | 43 | contains "第 01 条，未来帧无效的窗被跳过，读后报实际跳过的窗数；第 04、11 条"',
    'C215 | line | ' + REP + ' | 44 | contains "只在发生时才写的运行事故**：第 02、03、16 条"',
    'C216 | line | ' + REP + ' | 45 | contains "证据可信度，收货时核**：第 06、07、13、14 条"',
    'C217 | line | ' + REP + ' | 21 | contains "要知道的两点，都不挡起跑"',
    'C218 | line | ' + MP + r'\main.py | 33 | contains "members={line[66:]:line[:64]"',
    'C219 | line | ' + MP + r'\main.py | 36 | contains "need(l.digest(p)==members[k]"',
    'C220 | line | ' + O + r'\run_chk13_01_call01.txt | 13 | contains "B_BASE table_rows 2996460 VmRSS_kib 1983520 VmHWM_kib 4536336"',
    r'C221 | sha | T5\cl1329_keyan11\REPORT_GRANK_BOUND_20261224.md | 0484b56d4a6ec527e1e58842fa50be033c93a69d98fafed6b4095054079d79f3',
    'C223 | line | ' + O + r'\run_chk13_01_call01.txt | 16 | contains "B_STEP rows 539712 loss_finite True seconds 0.25 HWM_before 4536336 HWM_after 4536336 HWM_rise_kib 0"',
]
anchor = 'N01 | nocode | 分级说明，不断言代码\n```'
assert t.count(anchor) == 1
t = t.replace(anchor, '\n'.join(CL) + '\n' + anchor)
with open(DST, 'xb') as f:
    f.write(t.encode('utf-8'))
print('written', DST, len(t.encode('utf-8')))
