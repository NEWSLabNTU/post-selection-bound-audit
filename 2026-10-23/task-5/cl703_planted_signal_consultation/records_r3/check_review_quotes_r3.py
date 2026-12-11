"""CL703 r3: check PRE_SEND_REVIEW_CL703_r3.md against its sources. Line numbers are read from records_r3/cite_lines_r3_run1.json
(made by cite_lines_r3.py), never typed here.
1. For every citation: the phrase is on the cited line of its file; some single line of the review holds both the phrase and
   "<tag>第 N 行" (tag 问询包 for packet r3, "C61 " ... "C65 " in the r3 numbering).
2. Every single line number the review writes ("第 N 行", also lists such as "第 2、3 行") is one of the script-derived lines.
   Ranges written as "第 a–b 行" are listed separately (they describe reading ranges, not citations) and do not fail the check.
3. Packet phrases the review quotes without a line number are in the packet.
4. The verdict line occurs exactly once and is CLEAN or REVISE.
Derived from records/check_review_quotes_cl703.py (bf942a3a): review, JSON, tags and packet phrases changed; range listing added.
usage: python -I -B check_review_quotes_r3.py <new output file>
"""
import json
import pathlib
import re
import sys

sys.stdout.reconfigure(errors='backslashreplace')
T5 = pathlib.Path(r'D:\Codex\2026-10-23\task-5')
HERE = T5/'cl703_planted_signal_consultation'
REVIEW = HERE/'PRE_SEND_REVIEW_CL703_r3.md'
CITES = json.loads((HERE/'records_r3'/'cite_lines_r3_run1.json').read_text(encoding='utf-8'))
TAGS = {'cl703_planted_signal_consultation/PACKET_PLANTED_SIGNAL_r3.md': '问询包',
        'cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md': 'C61 ',
        'cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md': 'C62 ',
        'cl162_policy_pipeline_code/REPORT_CL162.md': 'C64 ',
        'cl231_policy_stage_real_run/REPORT_CL231.md': 'C65 '}
PACKET_PHRASES = ['nominal, not confidence intervals', 'or something else', 'from which size on it is recovered',
                  'synthetic-input table', 'real feature table', '3 of 12', '0 of 4']
out = pathlib.Path(sys.argv[1])
if out.exists():
    print('STOP: output exists')
    sys.exit(2)
review = REVIEW.read_text(encoding='utf-8')
rlines = review.splitlines()
packet = (HERE/'PACKET_PLANTED_SIGNAL_r3.md').read_text(encoding='utf-8')
lines, bad = [], []
derived = set()
for cid, c in CITES.items():
    n = c['line']
    derived.add(n)
    on_line = n is not None and c['phrase'] in (T5/c['file']).read_text(encoding='utf-8').splitlines()[n - 1]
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
lines.append('items checked %d; failing %s' % (len(CITES) + 1 + len(PACKET_PHRASES) + 1, bad))
print('\n'.join(lines))
out.write_text('\n'.join(lines) + '\n', encoding='utf-8')
