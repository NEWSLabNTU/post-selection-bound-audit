# -*- coding: utf-8 -*-
"""Coverage check for the ledger back-fill: every owner-ruling file and the latest revision of every
delivery / review / instruction document from CL1301 to 2026-12-19 must be cited by at least one entry,
or be listed in EXCLUDE.txt with a reason."""
import os, re, glob, sys
T5 = os.path.expanduser('~/mnt/task-5'); HERE = os.path.dirname(os.path.abspath(__file__))
cited = set()
for f in sorted(glob.glob(os.path.join(HERE, 'ENTRIES_*.txt'))):
    for ln in open(f, encoding='utf-8'):
        if ln.startswith('#S '):
            cited |= {s.strip() for s in ln[3:].split(';') if s.strip()}
excl = {}
ep = os.path.join(HERE, 'EXCLUDE.txt')
if os.path.exists(ep):
    for ln in open(ep, encoding='utf-8'):
        if ln.strip() and not ln.startswith('#'):
            a, _, b = ln.partition('|'); excl[a.strip()] = b.strip()
def g(pat):
    return [os.path.relpath(x, T5).replace(os.sep, '/') for x in glob.glob(os.path.join(T5, pat))]
owner = []
for pat in ['cl13[0-2][0-9]_keyan10*/OWNER*.txt', 'cl1329_keyan11/OWNER*.txt', 'cl1329_keyan11/*/OWNER*.txt',
            'cl1329_keyan10/a0*/OWNER*.txt', 'cl_mainline_*/OWNER*.txt']:
    owner += g(pat)
docs = []
for pat in ['cl13[0-2][0-9]_keyan10*/SUMMARY_*.md', 'cl13[0-2][0-9]_keyan10*/DELIVERY_*.md', 'cl1329_keyan10/HP07_*.md',
            'cl1329_keyan10/REPLY_*.md', 'cl1329_keyan11/REPORT_*.md', 'cl1329_keyan11/REPLY_*.md', 'cl1329_keyan11/TAKEOVER_*.md',
            'cl1329_keyan11/RELAY_*.md', 'cl1329_keyan11/TO_KEYAN10_*.md', 'cl1329_keyan11/status/STATUS_*.md',
            'cl_mainline_*/REVIEW_*.md', 'cl_mainline_*/NEXT_*.md', 'cl_mainline_*/SUPP*.md', 'cl_mainline_*/FOLLOWUP*.md',
            'cl_mainline_*/ANSWER_*.md', 'cl_mainline_*/consult/ANSWER_*.md', 'cl_mainline_*/consult/full/ANSWER_*.md',
            'cl_mainline_*/WAYFORMER_*.md', 'cl_mainline_board_*/MAINLINE_BOARD*.md', 'cl_handoff_keyan11/*.md']:
    docs += g(pat)
latest = {}
for d in docs:
    if 'claude_takeover' in d: continue
    m = re.match(r'(.*?)(?:_r(\d+)|_(\d))?\.md$', d)
    stem, r = m.group(1), int(m.group(2) or m.group(3) or 1)
    if stem not in latest or r > latest[stem][0]: latest[stem] = (r, d)
must = sorted(set(owner) | {v[1] for v in latest.values()})
miss = [m for m in must if m not in cited and m not in excl]
print('must-cover', len(must), 'cited', sum(m in cited for m in must), 'excluded', sum(m in excl for m in must), 'MISSING', len(miss))
for m in miss: print('MISSING', m)
