"""Supplement 02, decision 2: the one-line note for REPORT_CL308_WAVE2.md.  Digests and line numbers are read here.

Fixed before the run; any difference -> exit 1, nothing written:
  1. supplement 02 is the file whose digest was given with it (passed as the argument);
  2. exactly one line of the plan cites receipts.py with an abbreviated digest;
  3. dev27 and dev28 each list womdr/receipts.py once, at the same line, with the same digest;
  4. that digest starts with the abbreviation in the plan;
  5. the present receipts.py has the abbreviated digest the supplement names, and differs from the dev28 one;
  6. the plan's file time is earlier than that of the present receipts.py.
"""
import datetime
import hashlib
import pathlib
import re
import sys

W = pathlib.Path(__file__).resolve().parent.parent
T5 = W.parent.parent
SUP = T5 / 'cl493_cl308_supp01_gate' / 'PROMPT_CL308_W2_SUPPLEMENT_02.md'
PLAN = W.parent / 'wave2_plan' / 'WAVE2_RUN_PLAN.md'
C436 = T5 / 'cl436_womd_reader_implementation'
NOW_FILE = C436 / 'code' / 'womdr' / 'receipts.py'


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def lines(p):
    return p.read_text(encoding='utf-8').splitlines()


def listed(tag):
    out = []
    for i, x in enumerate(lines(C436 / 'exec' / 'stage' / (tag + '.tar.sha256')), 1):
        m = re.fullmatch(r'([0-9a-f]{64}) [ *]womdr/receipts\.py', x)
        if m:
            out.append((i, m.group(1)))
    return out


sup = SUP.read_text(encoding='utf-8')
cited = []
for i, x in enumerate(lines(PLAN), 1):
    m = re.search(r'receipts\.py`?，SHA `([0-9a-f]{8})…`', x)
    if m:
        cited.append((i, m.group(1)))
d27, d28 = listed('dev27'), listed('dev28')
present = sha(NOW_FILE)
named = re.search(r'现为 `([0-9a-f]{8})…`', sup)
one = len(cited) == len(d28) == 1
checks = [('1 supplement 02 digest', sha(SUP) == sys.argv[1]),
          ('2 one citing line in the plan', len(cited) == 1),
          ('3 dev27 and dev28 list the same line and digest', len(d28) == 1 and d27 == d28),
          ('4 the abbreviation is that digest', one and d28[0][1].startswith(cited[0][1])),
          ('5 present file is the one the supplement names',
           bool(named) and present.startswith(named.group(1)) and one and present != d28[0][1]),
          ('6 plan file time earlier than present receipts.py', PLAN.stat().st_mtime < NOW_FILE.stat().st_mtime)]
for name, ok in checks:
    print('PASS' if ok else 'DIFFERENT', name)
if not all(ok for _, ok in checks):
    print('STOP: nothing written')
    sys.exit(1)


def when(p):
    return datetime.datetime.fromtimestamp(p.stat().st_mtime).strftime('%Y-%m-%d %H:%M:%S')


note = ('计划 `wave2_plan/WAVE2_RUN_PLAN.md` 第 %d 行的 `%s…` 是 CL436 dev27/dev28 的 `womdr/receipts.py`（`%s`，'
        '`exec/stage/dev28.tar.sha256` 第 %d 行）；该文件后来被 CL436 补充 06 修改，现为 `%s`。该行写时为真、现已过时，'
        '不是错摘要；不出勘误、不改计划（补充 02 决定 2）。'
        % (cited[0][0], cited[0][1], d28[0][1], d28[0][0], present))
body = '''# 供 REPORT_CL308_WAVE2.md 原样收入的一行说明

写于 %s（+08:00，脚本读时钟）。依据补充 02（`%s`）决定 2。

%s

核对范围：6 项，全部相同，原始输出在 `PLAN_LINE7_NOTE_CHECK_OUTPUT.txt`。“写时为真”是审查方的查明；本机另核了文件时间（计划 %s，现行 receipts.py %s）。没有解包 dev27/dev28 的 tar 核成员内容，只读了两份摘要清单。
''' % (datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S'), sha(SUP), note, when(PLAN), when(NOW_FILE))
with open(W / 'records' / 'REPORT_NOTE_PLAN_LINE7.md', 'xb') as f:
    f.write(body.encode('utf-8'))
print('written', sha(W / 'records' / 'REPORT_NOTE_PLAN_LINE7.md'))
