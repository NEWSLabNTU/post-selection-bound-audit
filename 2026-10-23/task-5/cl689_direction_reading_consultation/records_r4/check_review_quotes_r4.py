"""CL689 r4: check PRE_SEND_REVIEW_CL689_r4.md against its sources. Line numbers are read from records_r4/cite_lines_r4_run1.json
(made by cite_lines_r4.py), never typed here. For every citation: the phrase is on the cited line, the phrase is in the review, and
the review mentions "第 N 行" for that line. Packet phrases quoted by the review are in the packet. The verdict line occurs once.
usage: python -I -B check_review_quotes_r4.py <new output file>
"""
import json
import pathlib
import sys

sys.stdout.reconfigure(errors='backslashreplace')
T5 = pathlib.Path(r'D:\Codex\2026-10-23\task-5')
HERE = T5/'cl689_direction_reading_consultation'
REVIEW = HERE/'PRE_SEND_REVIEW_CL689_r4.md'
CITES = json.loads((HERE/'records_r4'/'cite_lines_r4_run1.json').read_text(encoding='utf-8'))
PACKET_PHRASES = ['one reading section with two parts', 'the registered plan states that condition itself, [C35]',
                  'q runs from 2.534 to 8.397', 'First round (development set).', 'Second round (held-out set).']
out = pathlib.Path(sys.argv[1])
if out.exists():
    print('STOP: output exists')
    sys.exit(2)
review = REVIEW.read_text(encoding='utf-8')
packet = (HERE/'PACKET_DIRECTION_READING_r4.md').read_text(encoding='utf-8')
lines, bad = [], []
for cid, c in CITES.items():
    assert len(c['lines']) == 1, cid
    n = c['lines'][0]
    on_line = c['phrase'] in (T5/c['file']).read_text(encoding='utf-8').splitlines()[n - 1]
    in_review = c['phrase'] in review
    mentions = ('第 %d 行' % n) in review
    ok = on_line and in_review and mentions
    bad += [] if ok else [cid]
    lines.append('%s %s:%d | phrase on line %s | phrase in review %s | review mentions 第 %d 行 %s | expected True True True | %s'
                 % (cid, c['file'], n, on_line, in_review, n, mentions, 'PASS' if ok else 'FAIL'))
for phrase in PACKET_PHRASES:
    ok = phrase in packet and phrase in review
    bad += [] if ok else [phrase]
    lines.append('packet phrase %r | in packet %s | in review %s | %s' % (phrase, phrase in packet, phrase in review, 'PASS' if ok else 'FAIL'))
verdicts = [s.strip() for s in review.splitlines() if s.strip().startswith('VERDICT:')]
vok = len(verdicts) == 1 and verdicts[0] in ('VERDICT: CLEAN', 'VERDICT: REVISE')
bad += [] if vok else ['verdict']
lines.append('verdict lines %s | expected exactly one | %s' % (verdicts, 'PASS' if vok else 'FAIL'))
lines.append('items checked %d; failing %s' % (len(CITES) + len(PACKET_PHRASES) + 1, bad))
print('\n'.join(lines))
out.write_text('\n'.join(lines) + '\n', encoding='utf-8')
