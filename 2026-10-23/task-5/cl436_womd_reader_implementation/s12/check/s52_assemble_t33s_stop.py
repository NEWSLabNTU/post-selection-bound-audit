"""CL436: assemble the stop report on the dev33 STOP at dev32_done from a body file in s12/src. Every digest, quoted line,
count and time is read here from the files, never typed by hand. Writes only OUT, exclusively.

  python -B s52_assemble_t33s_stop.py BODY OUT [--scan-script N --scan-record N] [--scope-record N --evidence-record N
                                                 --review-record N]
BODY is relative to s12/src. OUT is either records/PREVIEW_<name>.md (preview: markers whose source does not exist yet
become a placeholder) or the report name at the implementation root (final: every marker must be filled).
"""
import argparse
import datetime
import hashlib
import pathlib
import re
import sys

S = pathlib.Path(__file__).resolve().parents[1]
R = S.parent
REC = S / 'records'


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


ap = argparse.ArgumentParser()
ap.add_argument('body')
ap.add_argument('out')
for k in ('scan-script', 'scan-record', 'scope-record', 'evidence-record', 'review-record'):
    ap.add_argument('--' + k)
a = ap.parse_args()
body_p = S / 'src' / a.body
out = (S / a.out) if a.out.startswith('records/') else (R / a.out)
preview = a.out.startswith('records/PREVIEW_')
need(preview or a.out.startswith('STOP_REPORT_CL436_SUPPLEMENT_12_'), 'output name')
need(not out.exists(), 'output exists')

s51p, t14 = REC / 'S51_t33s_stop_facts.txt', text(REC / 'T14_s51_before_run.txt')
need(sha(S / 'check/s51_t33s_stop_facts.py') in t14, 's51 is the pinned script')
o51 = block(s51p)
need(text(s51p).split('\n')[0].split()[-1] == sha(S / 'check/s51_t33s_stop_facts.py'), 's51 record names the pinned digest')
total = one(o51, lambda x: x.startswith('## facts for the stop report'), 'S51 total')
m = re.search(r'compared (\d+), failed (\d+)', total)
need(m and m.group(2) == '0', 'S51 failed 0')
need(sha(S / 'remote/r18_state_at_t33s_stop.sh') in text(REC / 'T13_r18_before_send.txt'), 'r18 pinned')
key = [x for x in o51 if x.startswith((
    'ok   wait loop', '  master33.sh:49 ', '  master33.sh:57 ', '  master33.sh:59 ', '  dev32_done from', '  waited 15 hours',
    '  steps ended rc 0', 'ok   every part 3 output', 'ok   no master33.sh process', 'ok   script digests unchanged',
    '  seed 20261006:', 'ok   t33s/STOP says'))]
need(len(key) == 12, 'key lines %d' % len(key))
by = re.search(r'by (\S+ \S+), ([\d.]+) h after formal_run', one(o51, lambda x: 'would have had to finish' in x, 'by'))
est = re.search(r'seed 20261007 ends about (\S+ \S+); seed 20261008 about (\S+ \S+);',
                one(o51, lambda x: x.startswith('  [estimate'), 'estimate'))
s1 = re.search(r'seed 20261006: (\d+) s = ([\d.]+) h; after arms.run end: (\d+) s = ([\d.]+) h',
               one(o51, lambda x: x.startswith('  seed 20261006:'), 'seed 1'))
s2 = re.search(r'elapsed at the r18 read: (\d+) s', one(o51, lambda x: x.startswith('  m_timed.py elapsed'), 'seed 2'))
a01 = text(REC / 'A01_audit_kept_found.txt').split('\n')[106]
need('15 hours' in a01, 'A01 line 107')
marks = {
    '@@CLOCK@@': datetime.datetime.now().strftime('%Y-%m-%d %H:%M'),
    '@@S51_COUNTS@@': '比了 %s 项，失败 %s 项' % (m.group(1), m.group(2)),
    '@@R18_REC@@': sha(REC / 'SSH_r18_state_at_t33s_stop.txt'),
    '@@R18_SCRIPT@@': sha(S / 'remote/r18_state_at_t33s_stop.sh'),
    '@@S51_SHA@@': sha(S / 'check/s51_t33s_stop_facts.py'), '@@S51_REC@@': sha(s51p),
    '@@KEY_LINES@@': '\n'.join(key),
    '@@BY_LINE@@': '%s 之前做完 formal_run、formal_check、budget、packages_after，即 formal_run 开始后 %s 小时之内' % (
        by.group(1), by.group(2)),
    '@@EST_LINE@@': 'dev32 第 2 颗种子约在 %s 结束，第 3 颗约在 %s 结束；之后还有 joint 与 formal_check、budget、'
                    'packages_after，这里没有它们在正式规模上的用时' % (est.group(1), est.group(2)),
    '@@A01_107@@': a01,
    '@@SEED1_LINE@@': '第 1 颗种子用了 %s 秒（%s 小时），其中 arms.run 结束之后 %s 秒（%s 小时）' % s1.groups(),
    '@@SEED2_LINE@@': '已跑 %s 秒' % s2.group(1),
    '@@S51_ALL@@': '\n'.join(o51),
}


def later(name, fill):
    """Markers whose sources come after the review; in a preview they may be missing."""
    if name is None:
        return None
    return fill(name)


def scan(_):
    o = block(REC / a.scan_record)
    head = [x for x in o if x.startswith(('window (UTC)', 'by record', 'compared ', '## counts'))]
    need(len(head) == 4, 'scan head lines')
    return {'@@SCAN_NAME@@': a.scan_script, '@@SCAN_SHA@@': sha(S / 'check' / a.scan_script),
            '@@SCAN_REC_NAME@@': a.scan_record, '@@SCAN_REC@@': sha(REC / a.scan_record), '@@SCAN_HEAD@@': '\n'.join(head)}


def review(_):
    return {'@@WF_SCOPE@@': one(block(REC / a.scope_record), lambda x: x.startswith('## workflow scope'), 'scope'),
            '@@WF_EVID@@': one(block(REC / a.evidence_record), lambda x: x.startswith('## evidence items'), 'evidence'),
            '@@WF_REC@@': '\n'.join(x for x in block(REC / a.review_record) if x.startswith('A05_review_')),
            '@@WF_REC_SHA@@': sha(REC / a.review_record)}


for extra in (later(a.scan_record, scan), later(a.review_record, review)):
    if extra:
        marks.update(extra)
body = text(body_p)
for k, v in marks.items():
    if k in body:
        need(body.count(k) == 1, 'marker once: ' + k)
        body = body.replace(k, v)
left = sorted(set(re.findall(r'@@[A-Z0-9_]+@@', body)))
if preview:
    for k in left:
        body = body.replace(k, '（%s：审查与扫描之后补上）' % k.strip('@'))
else:
    need(not left, 'markers left: %s' % left)
with open(str(out), 'x', encoding='utf-8', newline='\n') as f:
    f.write(body)
print(out.name, sha(out))
print('body', a.body, sha(body_p))
print('left as placeholders' if preview else 'left', left)
