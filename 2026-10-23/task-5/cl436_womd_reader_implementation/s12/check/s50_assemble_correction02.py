"""CL436: assemble correction 02 from src/CORRECTION_02_BODY.md. Every digest, every quoted line, every count and every
run-state line is read here from the files, never typed by hand. Writes the correction exclusively; writes nothing else.
Derived from s43 (same approach); the poll lines are taken after removing carriage returns.
"""
import ast
import collections
import datetime
import hashlib
import pathlib
import re
import sys

S = pathlib.Path(__file__).resolve().parents[1]
R = S.parent
T5 = R.parent
OUT = R / 'CORRECTION_02_CL436_STOP_REPORT_CL559_S41.md'
SR = R / 'STOP_REPORT_CL436_SUPPLEMENT_12_CL559_S41.md'


def need(cond, what):
    if not cond:
        print('STOP:', what)
        sys.exit(1)


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def text(p):
    return p.read_text(encoding='utf-8').replace('\r', '')


def output_block(p):
    t = text(p)
    a, b = t.index('===== output\n') + len('===== output\n'), t.index('\n===== end')
    return t[a:b].split('\n')


def one(lines, prefix):
    got = [x for x in lines if x.startswith(prefix)]
    need(len(got) == 1, 'one line starting %r' % prefix)
    return got[0]


need(sha(SR) == '8d7753c40d97ea36123a44bcb1d350d0b3e62a6c0649b3f852510eb6cb01545b', 'stop report digest')
sr = text(SR).split('\n')
quotes = {}
for k, key in ((8, '不受影响的结论'), (75, '审查方记录里标“推断”的'), (68, 'C 的导入核对'), (70, '演练 A'),
               (71, 'D（第 4 点）'), (72, '第 2 节要的推理')):
    need(key in sr[k - 1], 'stop report line %d' % k)
    quotes['@@SR_L%d@@' % k] = sr[k - 1]
cl553 = text(T5 / 'cl553_full_read_notes_part2/NOTES_FULL_READ_CL436_PART2.md').split('\n')
need(cl553[30].startswith('### B3 '), 'CL553 line 31')
rec = S / 'records'
o44, o45, o47, o48 = (output_block(rec / n) for n in ('S44_workflow_scope.txt', 'S45_review_evidence.txt',
                                                      'S47_review_rederive.txt', 'S48_review_fix_drafts.txt'))
o46 = output_block(rec / 'S46_review_record.txt')
sev, ver = collections.Counter(), collections.Counter()
for x in o46:
    m = re.match(r'^A04_review_\w+\.txt [0-9a-f]{64} \d+ (\{.*?\}) (\{.*?\})$', x)
    if m:
        sev.update(ast.literal_eval(m.group(1)))
        ver.update(ast.literal_eval(m.group(2)))
need(sum(sev.values()) > 0, 'S46 counts')
nn = sum(sev.values()) - sev['note']
counts = ('审查者报 %d 条发现，其中提示 %d 条；非提示的 %d 条（%s），核验者确认 %d、部分成立 %d、驳倒 %d。' % (
    sum(sev.values()), sev['note'], nn, '、'.join('%s %d' % (k, v) for k, v in sorted(sev.items()) if k != 'note'),
    ver['confirmed'], ver['partly'], ver['refuted']))
need(ver['confirmed'] + ver['partly'] + ver['refuted'] == nn, 'every non-note finding has a verdict')
drafts = ['src/SECTION_12_ITEMS_A_TO_F_r6.md', 'src/SECTION_RELEASE_GAPS_r7.md', 'src/SECTION_PROCESS_ORDER_r4.md',
          'src/CL436_REVIEW_FIX_r1.md', 'records/D20_items_r5_to_r6.diff', 'records/D21_gaps_r6_to_r7.diff',
          'records/D22_proc_r3_to_r4.diff', 'records/A04_review_c_imports.txt', 'records/A04_review_c_env_release_s1.txt',
          'records/A04_review_rehearsal_a.txt', 'records/A04_review_tests_d.txt', 'records/A04_review_consistency.txt']
poll = sorted(rec.glob('POLL_*.txt'))[-1]
pl = text(poll).split('\n')
state = [x for x in pl if re.match(r'^\d{4}-\d\d-\d\dT', x)][:1]
seen = set()
for x in pl:
    if (re.match(r'^(absent|present) ', x) or '"name": "arms.run"' in x or '"name": "projection_sign.run"' in x) \
            and x not in seen:
        seen.add(x)
        state.append(x)
state += [x[:140] for x in pl if 'tests_s11/m_timed.py' in x][:1]
need(len(state) >= 8, 'poll lines')
o49 = output_block(rec / 'S49_scan_correction02.txt')
head49 = [x for x in o49 if x.startswith(('window (UTC)', 'by record', 'compared ', '## counts'))]
need(len(head49) == 4, 'S49 head lines')
fixed = re.match(r'compared (\d+) \| different (\d+)', one(o49, 'compared '))
marks = dict(quotes, **{
    '@@CLOCK@@': datetime.datetime.now().strftime('%Y-%m-%d %H:%M'), '@@SR_SHA@@': sha(SR), '@@CL553_B3@@': cl553[30],
    '@@S44_TAIL@@': one(o44, '## workflow scope'), '@@S45_TOTAL@@': one(o45, '## evidence items by class'),
    '@@REVIEW_COUNTS@@': counts,
    '@@S47_SHA@@': sha(S / 'check/s47_review_rederive.py'), '@@S47_REC@@': sha(rec / 'S47_review_rederive.txt'),
    '@@S47_TOTAL@@': one(o47, '## review re-derivation'),
    '@@S48_SHA@@': sha(S / 'check/s48_review_fix_drafts.py'), '@@S48_REC@@': sha(rec / 'S48_review_fix_drafts.txt'),
    '@@S48_TOTAL@@': one(o48, '## review-fix drafts'),
    '@@DRAFTS@@': '\n'.join('| `%s` | `%s` |' % (d, sha(S / d)) for d in drafts),
    '@@POLL_NAME@@': poll.name, '@@POLL_SHA@@': sha(poll), '@@POLL@@': '\n'.join(state),
    '@@S49_SHA@@': sha(S / 'check/s49_scan_commands.py'), '@@S49_REC@@': sha(rec / 'S49_scan_correction02.txt'),
    '@@S49_HEAD@@': '\n'.join(head49), '@@S49_FIXED@@': '%s 个，不同 %s 个' % (fixed.group(1), fixed.group(2)),
})
body = text(S / 'src/CORRECTION_02_BODY.md')
for k, v in marks.items():
    need(body.count(k) == 1, 'marker ' + k)
    body = body.replace(k, v)
need('@@' not in body, 'left marker')
need(not OUT.exists(), 'correction exists')
with open(str(OUT), 'x', encoding='utf-8', newline='\n') as f:
    f.write(body)
print(OUT.name, sha(OUT))
print('body', sha(S / 'src/CORRECTION_02_BODY.md'))
