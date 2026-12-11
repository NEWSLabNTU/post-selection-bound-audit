"""CL436: assemble the stop report on the dev33 STOP at dev32_done from s12/src/STOP_BODY_12_T33S_r2.md. Derived from s52.
Changed: also fills the S57 re-derivation, the review records and the scan notes; every marker it defines must occur in the
body exactly once and no marker may be left (s52 skipped a defined marker the body lacked, which the review found);
final output only. Every digest, quoted line, count and time is read here from the files, never typed by hand. Writes only
the report, exclusively.

  python -B s58_assemble_t33s_stop_r2.py SCAN_SCRIPT SCAN_RECORD SCAN_NOTES
SCAN_NOTES is a file in s12/src holding the text of the scan section's notes.
"""
import datetime
import hashlib
import pathlib
import re
import sys

S = pathlib.Path(__file__).resolve().parents[1]
R = S.parent
REC = S / 'records'
BODY = S / 'src/STOP_BODY_12_T33S_r2.md'
OUT = R / 'STOP_REPORT_CL436_SUPPLEMENT_12_T33S_WAIT.md'


def need(cond, what):
    if not cond:
        print('STOP:', what)
        sys.exit(1)


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def text(p):
    return p.read_text(encoding='utf-8').replace('\r', '')


def block(p):
    t = text(p)
    a, b = t.index('===== output\n') + len('===== output\n'), t.index('\n===== end')
    return t[a:b].split('\n')


def one(lines, pred, what):
    got = [x for x in lines if pred(x)]
    need(len(got) == 1, 'one line: ' + what)
    return got[0]


def pinned(script, pin, record):
    d = sha(S / 'check' / script)
    need(d in text(REC / pin), '%s pinned in %s' % (script, pin))
    need(text(REC / record).split('\n')[0].split()[-1] == d, '%s record names the pinned digest' % record)
    return d


need(len(sys.argv) == 4, 'usage')
scan_script, scan_record, notes = sys.argv[1:4]
need(not OUT.exists(), 'output exists')
o51, o57 = block(REC / 'S51_t33s_stop_facts.txt'), block(REC / 'S57_review_rederive.txt')
d51 = pinned('s51_t33s_stop_facts.py', 'T14_s51_before_run.txt', 'S51_t33s_stop_facts.txt')
d57 = pinned('s57_review_rederive.py', 'T16_s57_before_run.txt', 'S57_review_rederive.txt')
d56 = pinned(scan_script, 'T17_s56_before_run.txt', scan_record)
need(sha(S / 'remote/r18_state_at_t33s_stop.sh') in text(REC / 'T13_r18_before_send.txt'), 'r18 pinned')
t51 = re.search(r'compared (\d+), failed (\d+)', one(o51, lambda x: x.startswith('## facts for the stop report'), 'S51 total'))
need(t51.group(2) == '0', 'S51 failed 0')
t57line = one(o57, lambda x: x.startswith('## review re-derivation'), 'S57 total')
t57 = re.search(r'compared (\d+), failed (\d+)', t57line)
fails = [x for x in o57 if x.startswith('FAIL ')]
need(len(fails) == int(t57.group(2)) == 1, 'S57 has exactly the one failed item')
key = [x for x in o51 if x.startswith((
    'ok   wait loop', '  master33.sh:49 ', '  master33.sh:57 ', '  master33.sh:59 ', '  dev32_done from', '  waited 15 hours',
    '  steps ended rc 0', 'ok   every part 3 output', 'ok   no master33.sh process', 'ok   script digests unchanged',
    '  seed 20261006:', 'ok   t33s/STOP says'))]
need(len(key) == 12, 'key lines')
by = re.search(r'by (\S+ \S+), ([\d.]+) h after formal_run', one(o51, lambda x: 'would have had to finish' in x, 'by'))
s1 = re.search(r'seed 20261006: (\d+) s = ([\d.]+) h; after arms.run end: (\d+) s = ([\d.]+) h',
               one(o51, lambda x: x.startswith('  seed 20261006:'), 'seed 1'))
s2 = re.search(r'elapsed at the r18 read: (\d+) s', one(o51, lambda x: x.startswith('  m_timed.py elapsed'), 'seed 2'))
e2 = re.search(r'ends about (\S+ \S+) \(whole-seed basis.*?or about (\S+ \S+) \(after-arms basis',
               one(o57, lambda x: x.startswith('  [estimate] seed 20261007'), 'estimate 2'))
e3 = re.search(r'ends about (\S+ \S+) or (\S+ \S+) \(one more', one(o57, lambda x: x.startswith('  [estimate] seed 20261008'), 'est 3'))
words = [x for x in o57 if x.startswith('  word ')]
need(len(words) == 6, 'six word lines')
k = [i for i, x in enumerate(o57) if "Grep pattern='waited 15" in x]
need(len(k) == 1, 'the s12 search in S57 J')
j12 = [o57[k[0]].strip()]
for x in o57[k[0] + 1:]:
    if not re.match(r'^ {6}\s*\d+ ', x):
        break
    j12.append(x.rstrip())
a01 = text(REC / 'A01_audit_kept_found.txt').split('\n')[106]
need('15 hours' in a01, 'A01 line 107')
b18 = block(REC / 'B18_preview_t33s_stop.txt')
need(('PREVIEW_STOP_T33S_r1.md ' + sha(REC / 'PREVIEW_STOP_T33S_r1.md')) in b18[0], 'B18 names the preview digest')
need(('body STOP_BODY_12_T33S.md ' + sha(S / 'src/STOP_BODY_12_T33S.md')) in b18[1], 'B18 names the first body digest')
need(text(REC / 'B18_preview_t33s_stop.txt').split('\n')[0].split()[-1] == sha(S / 'check/s52_assemble_t33s_stop.py'), 'B18 s52')
o49 = block(REC / scan_record)
head = [x for x in o49 if x.startswith(('window (UTC)', 'by record', 'compared ', '## counts'))]
need(len(head) == 4, 'scan head lines')
marks = {
    '@@CLOCK@@': datetime.datetime.now().strftime('%Y-%m-%d %H:%M'),
    '@@S51_COUNTS@@': '比了 %s 项，失败 %s 项' % t51.groups(),
    '@@S57_COUNTS@@': '比了 %s 项，失败 %s 项' % t57.groups(),
    '@@R18_REC@@': sha(REC / 'SSH_r18_state_at_t33s_stop.txt'), '@@R18_SCRIPT@@': sha(S / 'remote/r18_state_at_t33s_stop.sh'),
    '@@S51_SHA@@': d51, '@@S51_REC@@': sha(REC / 'S51_t33s_stop_facts.txt'),
    '@@KEY_LINES@@': '\n'.join(key),
    '@@BY_LINE@@': '%s 之前做完 formal_run、formal_check、budget、packages_after，即 formal_run 开始后 %s 小时之内' % by.groups(),
    '@@S57_WORDS@@': '\n'.join(words), '@@S57_FAIL@@': '“%s”' % fails[0].strip(),
    '@@EST2_LINE@@': '按 arms.run 之后的用时算，dev32 第 2 颗种子约在 %s 结束，第 3 颗约在 %s；按整颗种子算，约在 %s 与 %s。' % (
        e2.group(2), e3.group(2), e2.group(1), e3.group(1)),
    '@@A01_107@@': a01, '@@S57_J12@@': '\n'.join(j12),
    '@@SEED1_LINE@@': '第 1 颗种子用了 %s 秒（%s 小时），其中 arms.run 结束之后 %s 秒（%s 小时）' % s1.groups(),
    '@@SEED2_LINE@@': '已跑 %s 秒' % s2.group(1),
    '@@BODY1_SHA@@': sha(S / 'src/STOP_BODY_12_T33S.md'), '@@S52_SHA@@': sha(S / 'check/s52_assemble_t33s_stop.py'),
    '@@PREVIEW_SHA@@': sha(REC / 'PREVIEW_STOP_T33S_r1.md'), '@@B18_REC@@': sha(REC / 'B18_preview_t33s_stop.txt'),
    '@@WF_SCOPE@@': one(block(REC / 'S53_workflow_scope.txt'), lambda x: x.startswith('## workflow scope'), 'scope'),
    '@@WF_EVID@@': one(block(REC / 'S54_review_evidence.txt'), lambda x: x.startswith('## evidence items'), 'evidence'),
    '@@WF_REC@@': '\n'.join(x for x in block(REC / 'S55_review_record.txt') if x.startswith('A05_review_')),
    '@@WF_REC_SHA@@': sha(REC / 'S55_review_record.txt'),
    '@@S57_SHA@@': d57, '@@S57_REC@@': sha(REC / 'S57_review_rederive.txt'), '@@S57_TOTAL@@': t57line,
    '@@SCAN_NAME@@': scan_script, '@@SCAN_SHA@@': d56, '@@SCAN_REC_NAME@@': scan_record, '@@SCAN_REC@@': sha(REC / scan_record),
    '@@SCAN_HEAD@@': '\n'.join(head), '@@SCAN_NOTES@@': text(S / 'src' / notes).strip(),
    '@@S51_ALL@@': '\n'.join(o51), '@@S57_ALL@@': '\n'.join(o57),
}
need(marks['@@WF_REC@@'].count('\n') == 2, 'three review records')
body = text(BODY)
for k2, v in marks.items():
    need(body.count(k2) == 1, 'marker once in the body: ' + k2)
    body = body.replace(k2, v)
need(not re.findall(r'@@[A-Z0-9_]+@@', body), 'markers left: %s' % re.findall(r'@@[A-Z0-9_]+@@', body))
with open(str(OUT), 'x', encoding='utf-8', newline='\n') as f:
    f.write(body)
print(OUT.name, sha(OUT))
print('body', BODY.name, sha(BODY))
print('scan notes', notes, sha(S / 'src' / notes))
