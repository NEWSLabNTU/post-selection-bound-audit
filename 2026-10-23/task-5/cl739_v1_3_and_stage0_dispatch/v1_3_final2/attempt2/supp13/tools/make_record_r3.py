"""CL739 supp 13 builder (a tool, not a check): FREEZE_RECORD_v1_3_r3.md from r2.
r3 = r2[0:2] + A + r2[2:6] + B + r2[6:136] + C + r2[136:]   (pure insertions; r2 text is not edited)
  A: new supersede block, the line-reference table, the header of r2's own block
  B: header + v1_3's supersede block lines 3-11 (its line 12 equals r2 line 7, which follows)
  C: final2 evidence in the "补充 09" section, after the r5 P33 evidence (r2 line 136), read from the raw logs
usage: python -I -B make_record_r3.py DISPATCH_DIR OUT_RECORD OUT_TABLE_TSV   (refuses to overwrite)"""
import hashlib
import os
import re
import sys
import tarfile

sys.stdout.reconfigure(encoding='utf-8')
D, OUT, OUT_TSV = sys.argv[1:4]
A2 = os.path.join(D, 'v1_3_final2', 'attempt2')
HERE = os.path.dirname(os.path.abspath(__file__))
for p in (OUT, OUT_TSV):
    if os.path.exists(p):
        sys.exit('REFUSED: %s exists' % p)
TARS = {'r1': 'V1_3_PACKAGE_CL739_candidate.tar', 'r2': 'V1_3_PACKAGE_CL739_candidate_r2.tar',
        'r3': 'V1_3_PACKAGE_CL739_candidate_r3.tar', 'r4': 'V1_3_PACKAGE_CL739_candidate_r4.tar',
        'r5': 'V1_3_PACKAGE_CL739_candidate_r5.tar', 'final': 'V1_3_PACKAGE_CL739_final.tar'}
F2TAR = os.path.join(A2, 'V1_3_PACKAGE_CL739_final2.tar')
REF = re.compile(r'`((?:[\w./-]+\.py)?):(\d+)`')
MINUS = '−'


def sha(b):
    return hashlib.sha256(b).hexdigest()


def tar_files(path):
    t = tarfile.open(path)
    return {m.name: t.extractfile(m).read() for m in t.getmembers() if m.isfile()}


ver = {v: tar_files(os.path.join(D, p)) for v, p in TARS.items()}
f2 = tar_files(F2TAR)
tar_sha = {v: sha(open(os.path.join(D, p), 'rb').read()) for v, p in TARS.items()}
tar_sha['final2'] = sha(open(F2TAR, 'rb').read())


def lines_of(files, fn):
    return files['cl162/' + fn].decode('utf-8').split('\n')


r2 = open(os.path.join(A2, 'FREEZE_RECORD_v1_3_r2.md'), encoding='utf-8').read().split('\n')
v13 = open(os.path.join(D, 'FREEZE_RECORD_v1_3.md'), encoding='utf-8').read().split('\n')
assert v13[11] == r2[6], 'v1_3 line 12 must equal r2 line 7'

# ---------------------------------------------------------------- C: final2 evidence from the raw logs
logdir = os.path.join(A2, 'fetch_final2')
tests = open(os.path.join(logdir, 'tests_supp11.log'), encoding='utf-8').read()
faults = open(os.path.join(logdir, 'faults.log'), encoding='utf-8').read().split('\n')
p33 = {}
for name in ('r5_hang', 'r5_sigblock'):
    m = re.search(r"CHECK P33\.%s observed=\{'ended_after_s': ([\d.]+), 'sigint_ignored': (True|False), 'rc': (-?\d+), "
                  r"'stage': '(\w+)', 'done': (True|False)\} expected=ends within ([\d.]+) s of section 3 start.* PASS"
                  % name, tests)
    p33[name] = m.groups()
limit = p33['r5_hang'][5]
assert p33['r5_sigblock'][5] == limit
F2DIR, OLDDIR = '/home/thsxw/cl131/planted_signal_cl739/s12_final2b/code', '/home/thsxw/cl131/planted_signal_cl739/code_final'
writer, publish = {}, {}
for i, ln in enumerate(faults):
    m = re.match(r'^(\S+) (error|stall) elapsed (\S+) expected bounded (True|False) rc (-?\d+)$', ln)
    if m:
        writer[(m.group(1), m.group(2))] = (m.group(3), m.group(5))
    m = re.match(r'^(\S+) (DONE\.json|MANIFEST\.json) visible (True|False) expected (True|False)$', ln)
    if m:
        end = None
        for ln2 in faults[i + 1:]:
            if re.match(r'^(\S+) (DONE\.json|MANIFEST\.json) visible ', ln2) or ln2.startswith('ok'):
                break
            e = re.search(r' END \S+ try01 rc=(-?\d+) (\w+)$', ln2)
            if e:
                end = e.groups()
        publish[(m.group(1), m.group(2))] = (m.group(3), end)
ran = re.search(r'^Ran (\d+) tests in [\d.]+s\n\n(OK)$', '\n'.join(faults), re.M).groups()
assert writer[(OLDDIR, 'error')][0] == 'None' and writer[(OLDDIR, 'stall')][0] == 'None'
assert publish[(OLDDIR, 'DONE.json')][0] == 'True' and publish[(OLDDIR, 'MANIFEST.json')][0] == 'True'
assert publish[(F2DIR, 'DONE.json')][0] == 'False' and publish[(F2DIR, 'MANIFEST.json')][0] == 'False'
h, s = p33['r5_hang'], p33['r5_sigblock']
rc = lambda x: x.replace('-', MINUS)
C = [
    '   - final2 的证据（补充 12 第二次构建，241，取回 `v1_3_final2/attempt2/fetch_final2/`；下面的数由 '
    '`supp13/tools/make_record_r3.py` 从其中的 `tests_supp11.log` 与 `faults.log` 读出）：',
    '     - P33：`hang` 在 `section 3 start` 后 %s s 结束，`sigblock` 在 %s s 结束（界限 %s s），rc %s / %s，阶段 %s / %s，'
    '`DONE.json` 都在（%s / %s）。' % (h[0], s[0], limit, rc(h[2]), rc(s[2]), h[3], s[3], h[4], s[4]),
    '     - 看门狗写记录报错与写记录阻塞两种注入（都在屏蔽信号的忙循环下）：final2（`s12_final2b/code`）分别在 %s s、%s s 结束，'
    'rc %s / %s；最终包（`code_final`）两种都没有在 %s s 内结束（日志记 elapsed None，rc %s / %s），必须失败照旧失败。'
    % (writer[(F2DIR, 'error')][0], writer[(F2DIR, 'stall')][0], rc(writer[(F2DIR, 'error')][1]),
       rc(writer[(F2DIR, 'stall')][1]), limit, rc(writer[(OLDDIR, 'error')][1]), rc(writer[(OLDDIR, 'stall')][1])),
    '     - 两份文件发布中断（写出第一个字节后 SIGKILL）：final2 在 `DONE.json` 处中断时目标文件不可见（visible %s），'
    '驱动判 %s（rc %s）；在 `MANIFEST.json` 处中断时目标文件不可见（visible %s），驱动判 %s（rc %s）。'
    '最终包两处中断后目标文件都可见（visible %s / %s）。故障套件 %s 项，结果 %s。'
    % (publish[(F2DIR, 'DONE.json')][0], publish[(F2DIR, 'DONE.json')][1][1], rc(publish[(F2DIR, 'DONE.json')][1][0]),
       publish[(F2DIR, 'MANIFEST.json')][0], publish[(F2DIR, 'MANIFEST.json')][1][1],
       rc(publish[(F2DIR, 'MANIFEST.json')][1][0]),
       publish[(OLDDIR, 'DONE.json')][0], publish[(OLDDIR, 'MANIFEST.json')][0], ran[0], ran[1]),
]

# ---------------------------------------------------------------- table
spec = []
for ln in open(os.path.join(HERE, 'lineref_spec.tsv'), encoding='utf-8'):
    if ln.startswith('#') or not ln.strip():
        continue
    r2line, col, fn, v, anchor, succ, note = ln.rstrip('\n').split('\t')
    spec.append((int(r2line), int(col), fn, v, anchor, succ, note))
refs = [(i + 1, m.start(), m.group(0), int(m.group(2))) for i, x in enumerate(r2) for m in REF.finditer(x)]
assert len(refs) == len(spec) == 90, (len(refs), len(spec))

B = ['- 下面是 v1_3 版（`FREEZE_RECORD_v1_3.md` 8a1c184d…）的取代说明原文：'] + v13[2:11]


def esc(x):
    return x.replace('|', '\\|')


def code(x):
    return '``%s``' % x if '`' in x else '`%s`' % x


rows, tsv = [], ['r3_line\tref\tversion\tfile\tfile_sha256\tversion_line\tfinal2_line\tfinal2_text\tnote']


def build_table(offset_a):
    out = []
    tsv[1:] = []
    for (ln, col, txt, n), (sl, sc, fn, v, anchor, succ, note) in zip(refs, spec):
        assert (ln, col) == (sl, sc), (ln, col, sl, sc)
        src = lines_of(ver[v], fn)
        vline = src[n - 1].strip()
        assert anchor in src[n - 1], ('anchor not on version line', ln, col, fn, v, n, anchor)
        fin = lines_of(f2, fn)
        same_v = [k for k, x in enumerate(src) if x.strip() == vline]
        same_f = [k for k, x in enumerate(fin) if x.strip() == vline]
        r3_line = ln + offset_a + (len(B) if ln >= 7 else 0) + (len(C) if ln > 136 else 0)
        fsha = sha(ver[v]['cl162/' + fn])
        if same_f:
            assert len(same_f) == len(same_v), ('occurrence counts differ', ln, col, len(same_v), len(same_f))
            k = same_f[same_v.index(n - 1)] + 1
            assert succ == '-', ('successor given but statement still present', ln, col)
            f2cell, f2text = str(k), code(esc(fin[k - 1].strip()))
            tsv.append('\t'.join([str(r3_line), txt, v, fn, fsha, vline, str(k), fin[k - 1].strip(), '-']))
        else:
            assert succ != '-', ('statement gone and no successor anchor', ln, col)
            hits = [k + 1 for k, x in enumerate(fin) if succ in x]
            assert len(hits) == 1, ('successor not unique', ln, col, hits)
            k = hits[0]
            f2cell = 'final2 中已无此语句'
            f2text = '对应语句在第 %d 行：%s；%s' % (k, code(esc(fin[k - 1].strip())), note)
            tsv.append('\t'.join([str(r3_line), txt, v, fn, fsha, vline, 'gone; successor %d' % k, fin[k - 1].strip(), note]))
        out.append('| %d | %s | %s | %s %s | %s | %s | %s |' % (r3_line, txt, v, fn, fsha[:8], code(esc(vline)), f2cell, f2text))
    return out


def fsha8(files, fn):
    return sha(files['cl162/' + fn])[:8]


rp_f2 = lines_of(f2, 'run_planted.py')
s07 = [k + 1 for k, x in enumerate(rp_f2) if x.startswith('S07_TIMEOUT_S = 3600')]
assert len(s07) == 1
nlines_final = len(ver['final']['cl162/run_planted.py'].decode('utf-8').splitlines())
nlines_f2 = len(f2['cl162/run_planted.py'].decode('utf-8').splitlines())
a07 = sha(f2['inputs/addendum07_bound.md'])
used = sorted(set(s[2] for s in spec))
ssh_out = open(os.path.join(D, '..', 'cl131_post_seed2_tools', 'phase_b', 'ssh_log', '3294_10.4.42.241', 'stdout.txt'),
               encoding='utf-8').read()
assert 's07_watchdog_processes 0' in ssh_out and '2026-11-30T02:51:06+08:00' in ssh_out
r2sha = sha(open(os.path.join(A2, 'FREEZE_RECORD_v1_3_r2.md'), 'rb').read())
A_head = [
    '- **本记录（`FREEZE_RECORD_v1_3_r3.md`，未签）取代 r2**（`FREEZE_RECORD_v1_3_r2.md` %s…），依据补充 13（37172d01…）'
    '与其裁定（`RULING_SUPP13_STOP_LINEREFS.md` 28f4148a…）。r3 只改记录文字，代码与包同 r2。' % r2sha[:8],
    '  - **最终部署包第二版**：`V1_3_PACKAGE_CL739_final2.tar`，SHA-256 %s，%d 个文件。代码树 `v1_3_final2/code/`，'
    '逐文件摘要见 `V1_3_FINAL2_FILE_SHA.txt`。' % (tar_sha['final2'], len(f2)),
    '  - **与最终包（%s…）的差异只有两个文件**：`cl162/s07_watchdog.py`（%s → %s，超时处置）与 `cl162/run_planted.py`'
    '（%s → %s，两份 05 文件的发布方式）。其余 47 个文件逐字节相同，含 07 冻结候选副本。差异见 `records/final2_vs_final.diff`。'
    % (tar_sha['final'][:8], fsha8(ver['final'], 's07_watchdog.py'), fsha8(f2, 's07_watchdog.py'),
       fsha8(ver['final'], 'run_planted.py'), fsha8(f2, 'run_planted.py')),
    '  - **当前事实**：包内 07 副本 `inputs/addendum07_bound.md` 就是 07 冻结候选。真实运行时，解锁里的 `addendum07_sha256` '
    '必须等于它的摘要 %s。' % a07,
    '  - 下面各版原文里“仍是测试值”“冻结时把该文件换成冻结版 07”一类句子不改，由本条取代。',
    '  - 若 07 在签字前再改，只换包内这一份副本，并重跑相关检查（P31 与恒等组读数比较）。',
    '  - **代码行引用**：下面各版原文一字未改。其中“文件名加冒号加行号”与“冒号加行号”形式的引用共 %d 处，各按所在一节写明的版本读'
    '（版本对照句按句中点名的版本）；它们在 final2 里对应的行见紧接的对照表。v1_3 段里“下文 run_planted.py:NN 形式的行号仍然成立”'
    '只对最终包成立；final2 的 `run_planted.py` 有 %d 行，比最终包多 %d 行，那句由本条与对照表取代。'
    % (len(spec), nlines_f2, nlines_f2 - nlines_final),
    '  - **时限常量**：final2 里 `S07_TIMEOUT_S = 3600` 在 `run_planted.py` 第 %d 行。下文 v1_3 段与“补充 09”第 6 条勘误里说的'
    '“第 48 行”指最终包。' % s07[0],
    '  - **241 上的确认**：final2 照真实链的启动方式跑过，测试、故障注入与恒等组的结果见 `DELIVERY_SUPP12_CL739.md`，'
    '数见下文“补充 09”一节新增的 final2 证据。补充 13 的只读核对（SSH #3294，2026-11-30T02:51:06+08:00）：本账号下命令行含 '
    '`s07_watchdog` 的进程为 0。',
    '  - **状态**：定稿，待签。负责人签字与外部时间戳推送之前不是冻结版。',
    '',
    '**代码行引用对照表**（`supp13/tools/make_record_r3.py` 生成，`supp13/tools/check_lineref_table.py` 核对）。“行”是本记录（r3）'
    '的行号；“所指版本”按引用所在一节写明的版本。各版字节取自本机的包：%s；final2 取自 `V1_3_PACKAGE_CL739_final2.tar`（%s…），'
    '其中被引用文件的摘要：%s。'
    % ('、'.join('%s `%s`（%s…）' % (v, TARS[v], tar_sha[v][:8]) for v in ('r1', 'r2', 'r3', 'r4', 'r5')),
       tar_sha['final2'][:8], '、'.join('`%s` %s' % (fn, fsha8(f2, fn)) for fn in used)),
    '',
    '| 行 | 引用 | 所指版本 | 文件与摘要 | 该版该行 | final2 行 | final2 该行 |',
    '|---|---|---|---|---|---|---|',
]
A_tail = ['', '- 下面是 r2 的取代说明原文：']
offset_a = len(A_head) + 90 + len(A_tail)
table = build_table(offset_a)
A = A_head + table + A_tail
assert len(A) == offset_a
r3 = r2[0:2] + A + r2[2:6] + B + r2[6:136] + C + r2[136:]
open(OUT, 'w', encoding='utf-8', newline='\n').write('\n'.join(r3))
open(OUT_TSV, 'w', encoding='utf-8', newline='\n').write('\n'.join(tsv) + '\n')
print('A=%d B=%d C=%d lines; r3 lines %d; table rows %d; gone rows %d'
      % (len(A), len(B), len(C), len(r3), len(table), sum('已无此语句' in t for t in table)))
print('r3 sha256', sha(open(OUT, 'rb').read()))
print('table tsv sha256', sha(open(OUT_TSV, 'rb').read()))
