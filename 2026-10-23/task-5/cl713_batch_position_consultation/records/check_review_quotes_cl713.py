"""CL713: check PRE_SEND_REVIEW_CL713.md against its sources. Line numbers are read from records/cite_lines_cl713_run1.json
(made by cite_lines_cl713.py), never typed here.
1. For every resolved citation: the phrase is on the cited line of its file; some single line of the review holds both the phrase
   and "<tag>第 N 行" (tag 问询包 for the packet, C067 ... C078 for the sources; no space between tag and 第).
   Citations the line script could not resolve must not be used: their phrase must not occur in the review.
2. Every single line number the review writes ("第 N 行", also lists such as "第 27、28 行") is one of the script-derived lines.
   Ranges written as "第 a–b 行" are listed separately (reading ranges, not citations) and do not fail the check.
3. Packet phrases the review quotes without a line number are in the packet.
4. The verdict line occurs exactly once and is CLEAN or REVISE.
5. Every source tag the review names in its reading-scope table (C067-C078) is a sha claim of the packet.
Derived from cl703_planted_signal_consultation/records_r7/check_review_quotes_r7.py: review, JSON, tags and packet phrases changed;
item 5 added.
usage: python -I -B check_review_quotes_cl713.py <new output file>
"""
import json
import pathlib
import re
import sys

sys.stdout.reconfigure(errors='backslashreplace')
T5 = pathlib.Path(r'D:\Codex\2026-10-23\task-5')
HERE = T5/'cl713_batch_position_consultation'
REVIEW = HERE/'PRE_SEND_REVIEW_CL713.md'
PACKET = HERE/'PACKET_BATCH_POSITION_r1.md'
CITES = json.loads((HERE/'records'/'cite_lines_cl713_run1.json').read_text(encoding='utf-8'))
TAGS = {'cl713_batch_position_consultation/PACKET_BATCH_POSITION_r1.md': '问询包',
        'cl131_post_seed2_tools/REPORT_CL131_B.md': 'C067',
        'cl131_post_seed2_tools/tools/cl131/ledger.py': 'C068',
        'cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md': 'C071',
        'cl286_noise_controls_execution/amendment02/authority/CODE_FREEZE_CL286.md': 'C073',
        'cl286_noise_controls_execution/amendment02_authority/NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md': 'C074',
        'cl413_rulings_1635_freeze_heldout/HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md': 'C075',
        'cl443_wayformer_plan_v0_3/out/WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md': 'C076',
        'cl685_design_r8_handoff/RULINGS_2026-11-28_0852_three_items.md': 'C078'}
PACKET_PHRASES = ['our description', 'scored tables are stored', 'could', 'winner gap']
out = pathlib.Path(sys.argv[1])
if out.exists():
    print('STOP: output exists')
    sys.exit(2)
review = REVIEW.read_text(encoding='utf-8')
rlines = review.splitlines()
packet = PACKET.read_text(encoding='utf-8')
lines, bad = [], []
derived = set()
for cid, c in CITES.items():
    n = c['line']
    if n is None:
        unused = c['phrase'] not in review
        bad += [] if unused else [cid]
        lines.append('%s %s | unresolved (hits %s) | phrase absent from review %s | %s'
                     % (cid, c['file'], c['all_hits'], unused, 'PASS' if unused else 'FAIL'))
        continue
    derived.add(n)
    on_line = c['phrase'] in (T5/c['file']).read_text(encoding='utf-8').splitlines()[n - 1]
    marker = '%s第 %d 行' % (TAGS[c['file']], n)
    together = [i for i, s in enumerate(rlines, 1) if c['phrase'] in s and marker in s]
    ok = on_line and bool(together)
    bad += [] if ok else [cid]
    lines.append('%s %s:%s | phrase on cited line %s | review lines holding phrase and %r: %s | %s'
                 % (cid, c['file'], n, on_line, marker, together, 'PASS' if ok else 'FAIL'))
written, ranges = [], []
for i, s in enumerate(rlines, 1):
    for m in re.finditer(r'第 ([0-9]+)–([0-9]+) 行', s):
        ranges.append((i, m.group(0)))
    for m in re.finditer(r'第 ([0-9][0-9、 ]*) 行', s):
        for num in re.findall(r'[0-9]+', m.group(1)):
            written.append((i, int(num)))
stray = [(i, n) for i, n in written if n not in derived]
bad += [] if not stray else ['stray line numbers']
lines.append('single line numbers written in the review: %d; not script-derived: %s | %s'
             % (len(written), stray, 'PASS' if not stray else 'FAIL'))
lines.append('line ranges written in the review (reading ranges, listed only): %s' % ranges)
for phrase in PACKET_PHRASES:
    ok = phrase in packet and phrase in review
    bad += [] if ok else [phrase]
    lines.append('packet phrase %r | in packet %s | in review %s | %s' % (phrase, phrase in packet, phrase in review, 'PASS' if ok else 'FAIL'))
verdicts = [s.strip() for s in rlines if s.strip().startswith('VERDICT:')]
vok = len(verdicts) == 1 and verdicts[0] in ('VERDICT: CLEAN', 'VERDICT: REVISE')
bad += [] if vok else ['verdict']
lines.append('verdict lines %s | expected exactly one | %s' % (verdicts, 'PASS' if vok else 'FAIL'))
sha_tags = set(re.findall(r'^(C\d+) \| sha \|', packet, re.M))
table_tags = set(re.findall(r'^\| (C\d+) \|', review, re.M))
tok = table_tags == sha_tags
bad += [] if tok else ['reading-scope tags']
lines.append('reading-scope table tags %s | packet sha claims %s | equal %s | %s'
             % (sorted(table_tags), sorted(sha_tags), tok, 'PASS' if tok else 'FAIL'))
lines.append('items checked %d; failing %s' % (len(CITES) + 1 + len(PACKET_PHRASES) + 1 + 1, bad))
print('\n'.join(lines))
out.write_text('\n'.join(lines) + '\n', encoding='utf-8')
