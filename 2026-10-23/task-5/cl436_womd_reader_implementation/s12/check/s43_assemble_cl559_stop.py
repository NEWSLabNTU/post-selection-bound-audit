"""CL436: assemble the S41 stop report from src/STOP_BODY_12_S41.md. Every digest, every quoted output line and every
run-state line is read here from the files, never typed by hand. Writes the report exclusively; writes nothing else.
"""
import datetime
import hashlib
import pathlib
import re
import sys

S = pathlib.Path(__file__).resolve().parents[1]
R = S.parent
OUT = R / 'STOP_REPORT_CL436_SUPPLEMENT_12_CL559_S41.md'


def need(cond, what):
    if not cond:
        print('STOP:', what)
        sys.exit(1)


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def text(p):
    return p.read_text(encoding='utf-8').replace('\r\n', '\n')


def output_block(p):
    t = text(p)
    a, b = t.index('===== output\n') + len('===== output\n'), t.index('\n===== end')
    return t[a:b]


rec41 = S / 'records/S41_cl559_points.txt'
diag = S / 'records/ERR_S41_joint_imports_diagnostic.txt'
rec42 = S / 'records/S42_scan_cl559_stop.txt'
polls = sorted((S / 'records').glob('POLL_*.txt'))
poll = polls[-1]
o41 = output_block(rec41).split('\n')
fail = [x for x in o41 if x.startswith('FAIL ') or x.startswith('## CL559 points')]
need(len(fail) == 2, 'S41 fail and total lines')
o42 = output_block(rec42).split('\n')
head42 = [x for x in o42 if x.startswith(('window (UTC)', 'by record', 'compared ', '## counts'))]
need(len(head42) == 4, 'S42 head lines')
fixed = re.match(r'compared (\d+) \| different (\d+)', [x for x in head42 if x.startswith('compared ')][0])
pl = text(poll).split('\n')
state = [pl[2]] + [x for x in pl if re.match(r'^(absent|present) ', x)]
state += [x for x in pl if '"name": "arms.run"' in x]
state += [x[:140] for x in pl if 'tests_s11/m_timed.py' in x]
need(len(state) >= 8, 'poll lines')
drafts = ['CL559_ADD_r1.md', 'SECTION_12_ITEMS_A_TO_F_r4.md', 'SECTION_RELEASE_GAPS_r6.md', 'SECTION_PROCESS_ORDER_r3.md']
marks = {
    '@@CLOCK@@': datetime.datetime.now().strftime('%Y-%m-%d %H:%M'),
    '@@S41_REC@@': sha(rec41), '@@S41_FAIL@@': '\n'.join(fail),
    '@@D41_SHA@@': sha(S / 'check/d41_joint_import_lines.py'), '@@DIAG_REC@@': sha(diag),
    '@@DIAG@@': output_block(diag),
    '@@DRAFTS@@': '\n'.join('| `%s` | `%s` |' % (d, sha(S / 'src' / d)) for d in drafts),
    '@@POLL_NAME@@': poll.name, '@@POLL_SHA@@': sha(poll), '@@POLL@@': '\n'.join(state),
    '@@S42_SHA@@': sha(S / 'check/s42_scan_commands.py'), '@@S42_REC@@': sha(rec42), '@@S42_HEAD@@': '\n'.join(head42),
    '@@S42_FIXED@@': '%s 个，不同 %s 个' % (fixed.group(1), fixed.group(2)),
}
body = text(S / 'src/STOP_BODY_12_S41.md')
for k, v in marks.items():
    need(body.count(k) == 1, 'marker ' + k)
    body = body.replace(k, v)
need('@@' not in body, 'left marker')
need(not OUT.exists(), 'report exists')
with open(str(OUT), 'x', encoding='utf-8', newline='\n') as f:
    f.write(body)
print(OUT.name, sha(OUT))
print('body', sha(S / 'src/STOP_BODY_12_S41.md'))
