"""WALK_NDP_T1_FINAL02_20261224.md from FINAL01 (5d7e6219...): each edit must match exactly once; new file only.
usage: make_walk_final02_01.py <dir of the prelaunch files>"""
import hashlib, os, sys

D = sys.argv[1]
SRC = os.path.join(D, 'WALK_NDP_T1_FINAL01_20261224.md')
DST = os.path.join(D, 'WALK_NDP_T1_FINAL02_20261224.md')
src = open(SRC, 'rb').read()
assert hashlib.sha256(src).hexdigest() == '5d7e621925e712416f9a8272fc2a7273cc55c43284631725d59f3794d004dc5d'
t = src.decode('utf-8')
ROW24_OLD = ('| 24 | 三颗 closed 之后：按摘要重读三颗 [C127]，joint [C128]，主表 [C129]，写 joint.json、restricted_summary.json [C130]，'
             '交主表 → accept30 → S 写日志 primary [C131][C132][C133] | 盘上三颗 | 日志 primary | 花费后 | 无新花费；t1_rejoin2 可在新的旁目录补做，'
             '原目录只读，不读真值 [C134][C135] | 演练各次；补做在本机通过 [C136] |')
ROW24_NEW = ('| 24 | 三颗 closed 之后：按摘要重读三颗 [C127]，joint [C128]，主表 [C129]，写 joint.json、restricted_summary.json [C130]；'
             '主表先只交给内存里的汇总件（M 419 行）[C175]；**接着就在 M 里跑 tables29 算补充表（M 423 行），只接六类异常（M 424 行）** [C176][C177] | '
             '盘上三颗 | 内存里的主表和补充表 | tables29 抛出六类以外的异常（例如 need 的 RuntimeError）时 M 退出，**日志里没有 primary**，joint.json 已在；花费后 | '
             '无新花费；t1_rejoin2 可在新的旁目录补做，原目录只读，不读真值 [C134][C135] | 演练各次（成功那一支）；补做在本机通过 [C136]；异常那一支没走过（跨家族复核第 15 条） |')
ROW25_OLD = '| 25 | tables29（第 5 步已载入）→ 补充表 → S 写日志 supplement [C137][C138] | 同上 | 日志 supplement | 补充表的异常接住；花费后 | 补充表 | 演练各次 |'
ROW25_NEW = ('| 25 | M 返回之后，交件函数才把主表交给收件方 → accept30 → S 写日志 primary（same_pass.py 121 行，receive30.py 32、34 行）'
             '[C178][C179][C180][C131][C132][C133]；再交补充表 → S 写日志 supplement [C137][C138] | 同上 | 日志 primary、supplement | 补充表的异常接住；花费后 | '
             '补充表 | 演练各次。定稿候选 01 把 primary 写在第 24 行、tables29 之前，先后写反了 |\n'
             '| 25b | once 的 with 块退出时，fde33 读回各颗 FDE 记录，合并后写 FDE 的 joint（fde33.py 355 行）[C181]；通过的颗取自各颗 FDE 记录自己（fde33.py 225 行）[C182]；'
             '缺一颗记录时总状态改成 failed，但已算出的两颗合并值不清（fde33.py 248 行）[C183] | 各颗 FDE 记录 | FDE 合并文件 | 不抛；花费后 | '
             '只丢 FDE 合并；判读时通过的颗以主 joint 的 passing 为准，FDE 合并的状态不是 complete 就不读它的合并值 | r08 三颗齐全那一支；缺一颗那一支没走过（跨家族复核第 05 条） |')
EDITS = [
    ('# NDPNet T1 首读走查表（定稿候选 01）', '# NDPNet T1 首读走查表（定稿候选 02）'),
    ('科研（11），Claude Code，写于 2026-12-24 13:33，台北时间。照统筹 12-24 验收第 2 条 [C01]。',
     '科研（11），Claude Code，写于 {{NOW}}，台北时间。照统筹 12-24 验收第 2 条 [C01] 和 12-24 安排第 2、3 条 [C162]。'),
    ('**本稿取代草稿 03（WALK_NDP_T1_DRAFT03_20261224.md，见 [C02]），并经它取代草稿 02、01。** 三稿是逐层改行的；本稿并成一张完整的表，行号一律按 kit05 现行的文件重核。新并进两处：r10 在写死的 8 个核上的空跑实测 [C03]；第 10a 步在真实无标签输入上的检查 [C04]。',
     '**本稿取代定稿候选 01（WALK_NDP_T1_FINAL01_20261224.md，见 [C163]）**；定稿候选 01 取代过草稿 03（见 [C02]）、02、01，并进了 r10 的空跑 [C03] 和第 10a 步的检查 [C04]。'
     '本稿改四处，其余照定稿候选 01：第 10a 行并进第 2b 步（真实定位文件上走全）；第 24、25 行的先后照代码改正（跨家族复核第 15 条）；加 14b、22b、25b 三行（复核第 02、05 条）；'
     '第二节加三种状态（复核第 02、03 条）。'),
    ('| 演练（自造真值）；r08 三颗都写了 reserve、accepted、closed [C74] |',
     '| 演练（自造真值）；r08 三颗都写了 reserve、accepted、closed [C74] |\n'
     '| 14b | S 301 行：reserve 记录写下之后，写 admin/log.jsonl 一行并 fsync，不接异常 [C170][C171] | — | 日志一行 | 写盘或 fsync 出错；**花费之后、建来源之前** | '
     '该颗算用过而没读到真值 | 出错那一支没走过（跨家族复核第 02 条）；同一块盘刚写成 reserve 记录；2b 时 /home 可用 580,486,108 KiB [C172] |'),
    ('**12-24 在 241 上走过**：kit05 原样的 plan 在真实名册和缓存上跑完 5,858 窗，12 个必须不通过的改动都停在预定那一行 [C04][C80]。**只剩 t1_site.py 165、181–185 行没走过** [C01]。'
     '说细一点：检查里定位文件换成了由名册造的替身 [C81]，所以 159 行没有打开真文件，162–164 行解析的是替身的字节；这几行的“真文件”那一半也没走过。定位文件只 stat 过一次 [C82]。',
     '**12-24 在 241 上走全了**。第 10a 步检查：kit05 原样的 plan 在真实名册和缓存上跑完 5,858 窗，12 个必须不通过的改动都停在预定那一行 [C04][C80]；那次定位文件换成了由名册造的替身 [C81]，'
     '159 行没打开真文件，162–164 行解析的是替身，定位文件只 stat 过一次 [C82]，所以当时只剩 165、181–185 行没走过。'
     '**第 2b 步补上了**：kit05 原样的 plan 打开真实的定位文件、名册、缓存，5,858 窗 [C165]，顺序摘要、折号摘要与配置相同 [C166][C167]，'
     '包外只开这三份、场景根下 0 次 [C164]，两个必须不通过的改动停在 192、193 行 [C168][C189]；定位文件前后 stat 相同 [C169]。'),
    ('| 22 | accept：S 写 accepted-<颗>；退出 reserve 时要求 accepted 已在，再写 closed-<颗> [C124][C125][C126] | seed.json 摘要 | 两条记录 | 花费后 | 整个首读 | 演练各次 |',
     '| 22 | accept：S 写 accepted-<颗>；退出 reserve 时要求 accepted 已在，再写 closed-<颗> [C124][C125][C126] | seed.json 摘要 | 两条记录 | 花费后 | 整个首读 | 演练各次 |\n'
     '| 22b | S 319 行：accepted 记录写下之后，写日志一行，不接异常 [C173] | — | — | 出错；花费后 | 有 accepted 无 closed，Runtime 没收下该颗回执；'
     '日志若一直写不进，R 433 行也过不去，result.json 写不出 [C174] | 出错那一支没走过（跨家族复核第 02 条） |'),
    (ROW24_OLD, ROW24_NEW),
    (ROW25_OLD, ROW25_NEW),
    ('第一颗已用。修正案要求第一次查之前先写访问记录 [C149]，也要求先做完能做的无标签检查 [C150]：第 10a 步除 165、181–185 行外已在 241 上走过（见第一节） |',
     '第一颗已用。修正案要求第一次查之前先写访问记录 [C149]，也要求先做完能做的无标签检查 [C150]：第 10a 步已在 241 上用真实定位文件走全（见第一节） |\n'
     '| reserve 记录写下、写日志一行出错（第 14b 步） | begin、reserve-<颗> | 该颗 | 没读到真值；还能不能另读，由负责人定 |\n'
     '| reserve 记录和 .done 都建了，最后一次目录 fsync 出错（S 89–90 行）[C184] | 记录和 .done 都在；result.json 的 journal 没有这一条，spent 却有（S 92、96 行）[C185][C186] | '
     '该颗，以盘上 .done 为准 | 没读到真值；同上。两处不一致时按盘上 .done 认，不按 journal 那一栏 |\n'
     '| reserve 记录写了，.done 没建成 | 只有记录文件 | 不算用过（committed 只看 .done）[C186] | 没读到真值；同上 |'),
    ('- 第 10a 步检查（12-24 11:48，在 r10 的根里）：通过；护栏拒绝 0 次，根和解释器之外只打开了名册和缓存 [C80][C160]。',
     '- 第 10a 步检查（12-24 11:48，在 r10 的根里）：通过；护栏拒绝 0 次，根和解释器之外只打开了名册和缓存 [C80][C160]。\n'
     '- 第 2b 步（12-24 14:12，在 r10 的根里）：通过；护栏拒绝的只有三个探针，根和解释器之外只打开了定位文件、名册、缓存 [C164][C187]。\n'
     '- 第 2c 步（12-24 14:13，只读 r08 受限件，只数个数）：通过；个数见证据清单定稿候选 02 第 37 号 [C188]。'),
    ('1. 放行件的〔锁〕、〔批〕各格。', '1. 放行件的〔批〕各格；〔锁〕三格已由脚本填进放行件定稿候选 02。'),
    ('4. 第 10a 步：只剩 165、181–185 行（另见那一行的细说）；有 DenseTNT 的旁证。',
     '4. 第 10a 步：已在真实定位文件上走全（第 2b 步）；花费之后第一次打开的场景文件在第 16 步。'),
    ('6. K3a、K3b 跨颗转移的程序：照统筹第 4 条，等 T1 跑起来再写，不挡首读 [C161]。',
     '6. K3a、K3b 跨颗转移的程序：照统筹第 4 条，等 T1 跑起来再写，不挡首读 [C161]。\n'
     '7. 跨家族复核找出的花费之后才会出错的步骤：逐条判断见给统筹的报告；我都不改正式程序，等统筹定。'),
]
for old, new in EDITS:
    n = t.count(old)
    assert n == 1, (n, old[:70])
    t = t.replace(old, new)
MP = r'T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main'
K = r'T5\cl1329_keyan11\ndp_t1\r5\kit05\t1'
B = r'T5\cl1329_keyan11\ndp_t1\r5\l241\run_chk10b_01_call01.txt'
CL = '\n'.join([
    r'C162 | line | T5\cl1329_keyan11\ORDER_TONGCHOU_LOCKS_PRESTART_20261224.md | 13 | contains "三件有一件不符就停下报我。都过了，出放行件定稿候选，只留〔批〕的空格"',
    r'C163 | sha | T5\cl1329_keyan11\ndp_t1_prelaunch\WALK_NDP_T1_FINAL01_20261224.md | 5d7e621925e712416f9a8272fc2a7273cc55c43284631725d59f3794d004dc5d',
    B.join(['C164 | line | ', ' | 35 | contains "CHK10B_RESULT PASS probes True base True mustfail 2 of 2 guard_outside True locator_opens 3"']),
    B.join(['C165 | line | ', ' | 17 | contains "BASE plan passed rows 5858"']),
    B.join(['C166 | line | ', ' | 18 | contains "BASE order_digest_computed 8904d9e76b64dd2b2ff4670f7d1e4179c42ef1b40dd2efecb3276e5805e6374f equals_cfg True"']),
    B.join(['C167 | line | ', ' | 19 | contains "BASE fold_digest_computed 877b21fb7f5ebde8618e232bfbafcbabe9c832fac7c59075fea307a67ad1a6d4 equals_cfg True"']),
    B.join(['C168 | line | ', ' | 28 | contains "MUSTFAIL order_digest_one_char REFUSED RuntimeError line 192"']),
    B.join(['C169 | line | ', ' | 8 | contains "LOCATOR_STAT_AFTER size=4888633 mtime=2026-12-06 00:06:05.408293361 +0800"']),
    K + r'\t1_site.py | 301 | contains "self.log(' + "'reserve'" + ', seed=seed)"',
    K + r'\t1_run.py | 215 | contains "os.fsync(self.f.fileno())"',
    B.join(['C172 | line | ', ' | 2 | contains "DF_HOME_AVAIL_KIB 580486108"']),
    K + r'\t1_site.py | 319 | contains "self.log(' + "'accepted'" + ', seed=s)"',
    K + r'\t1_run.py | 433 | contains "log(' + "'result'" + ", status=result['status'])" + '"',
    MP + r'\main.py | 419 | contains "need(receive(pin,paper) is True"',
    MP + r'\main.py | 423 | contains "receive.side21=tables29.t1(products,j,1e-9)"',
    MP + r'\main.py | 424 | contains "except (ValueError, KeyError, TypeError, IndexError, AttributeError, ArithmeticError) as error:"',
    MP + r'\same_pass.py | 121 | contains "need(recipient(cfg[' + "'model'" + '],sink.table.passing,sink.rows) is True)"',
    MP + r'\receive30.py | 32 | contains "need(primary(' + "'T1'" + ', pin, model, passing, rows) is True)"',
    MP + r'\receive30.py | 34 | contains "return finish(model, passing, rows)"',
    K + r'\fde33.py | 355 | contains "write_new(self.folder() / ' + "'joint.json'" + ', encode(together(docs, self.ref)))"',
    K + r'\fde33.py | 225 | contains "passers = [s for s in SEEDS if docs.get(s) and docs[s].get(' + "'gate'" + ') == ' + "'passed'" + ']"',
    K + r'\fde33.py | 248 | contains "category=' + "'seed_record_absent'" + ', seeds=absent))"',
    K + r'\t1_site.py | 89 | contains "os.mkdir(name + ' + "'.done'" + ', 0o700, dir_fd=self.fd)"',
    K + r'\t1_site.py | 92 | contains "self.stages.append(name)"',
    K + r'\t1_site.py | 96 | contains "return os.path.isdir(os.path.join(self.path, name + ' + "'.done'" + '))"',
    B.join(['C187 | line | ', ' | 30 | contains "GUARD refused_total 3 refused_are_the_three_probes True"']),
    r'C188 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_count2c_01_call01.txt | 8 | contains "COUNT final 20261006 rows=5858 empty_menu=2611 N6_projection:value=3247"',
    B.join(['C189 | line | ', ' | 29 | contains "MUSTFAIL fold_digest_one_char REFUSED RuntimeError line 193"']),
])
# number the unnumbered code-line claims in order
ids = iter(['C170', 'C171', 'C173', 'C174', 'C175', 'C176', 'C177', 'C178', 'C179', 'C180', 'C181', 'C182', 'C183',
            'C184', 'C185', 'C186'])
out = []
for l in CL.split('\n'):
    if l.startswith('T5\\'):
        p, rest = l.split(' | ', 1)
        l = next(ids) + ' | line | ' + p + ' | ' + rest
    out.append(l)
assert next(ids, None) is None
anchor = 'N01 | nocode | 分级说明，不断言代码\n```'
assert t.count(anchor) == 1
t = t.replace(anchor, '\n'.join(out) + '\n' + anchor)
with open(DST, 'xb') as f:
    f.write(t.encode('utf-8'))
print('written', DST, len(t.encode('utf-8')))
