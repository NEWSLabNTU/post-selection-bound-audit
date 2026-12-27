"""Assemble QUESTION.md = Part A + Part B (sources in full, line-numbered). No analysis. usage: build_question.py <T5 root> <out name>"""
import hashlib, io, re, sys
from pathlib import Path
t5 = Path(sys.argv[1]); here = t5 / 'cl_mainline_consult_three_models_20261223'; out = here / sys.argv[2]
SRC = [
 ('B1', 'cl_mainline_logic_20261222/RESEARCH_LOGIC_ONEPAGE_20261222.md'),
 ('B2', 'cl_mainline_board_dense_20261222/MAINLINE_BOARD_DENSE_20261222.md'),
 ('B3', 'cl_mainline_five_models_20261222/MAINLINE_BOARD_FIVE_20261222.md'),
 ('B4', 'cl_mainline_dense_s6_20261223/BOARD_DENSE_S6_INTERNAL_20261223.md'),
 ('B5', 'cl486_projection_sign_v0_4/ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md'),
 ('B6', 'cl993_ndpnet_densetnt_seed08_ledger_criticalpath/contract_r3_frozen/WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md'),
 ('B7', 'cl_mainline_n6_method_check_20261223/CHECK_N6_FRAGILITY_F0_20261223.md'),
 ('B8', 'cl_mainline_consult_three_models_20261223/LEDGER_SNAPSHOT_H4_H10_20261223.txt'),
]
SCRUB = re.compile(r'(?<![\w.])(?:/home/|/mnt/|/data\d*/|/ssd\d*/|/raid\d*/)[^\s`"\'|)\]，。；、）]*|\b\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}\b|\b[\w.+-]+@[\w-]+(?:\.[\w-]+)*\.[A-Za-z]{2,}\b|\bthsxw\b')
BAD = re.compile(r'sk-[A-Za-z0-9_-]{16,}|OPENAI_API_KEY\s*=|password\s*[:=]|BEGIN [A-Z ]*PRIVATE KEY', re.I)
log = []
a = (here / 'PART_A_BRIEF_20261223.md').read_bytes()
log.append('PART_A sha256 ' + hashlib.sha256(a).hexdigest())
parts = [a.decode('utf-8').rstrip('\n'), '', '# Part B. Source documents in full', '',
         'Each line is prefixed by its original line number. Server paths were replaced by [server path]; nothing else was changed.', '']
body_all = []
for tag, rel in SRC:
    raw = (t5 / rel).read_bytes(); txt = raw.decode('utf-8')
    lines = txt.split('\n')
    if lines and lines[-1] == '': lines = lines[:-1]
    hits = []
    def sub(m):
        hits.append(m.group()[:80]); return '[server path]'
    new = [SCRUB.sub(sub, ln.rstrip('\r')) for ln in lines]
    bad = [i + 1 for i, ln in enumerate(new) if BAD.search(ln)]
    log.append('%s %s sha256 %s lines %d bytes %d scrubbed %d bad_lines %s' % (tag, rel, hashlib.sha256(raw).hexdigest(), len(lines), len(raw), len(hits), bad))
    for h in hits: log.append('   scrub: ' + h)
    parts += ['## %s: T5/%s' % (tag, rel), 'sha256 of the original file: %s; %d lines.' % (hashlib.sha256(raw).hexdigest(), len(lines)), '', '~~~~text']
    parts += ['%04d| %s' % (i + 1, ln) for i, ln in enumerate(new)]
    parts += ['~~~~', '']
    body_all.append('\n'.join(new))
src_text = '\n'.join(body_all).replace('\u2212', '-').replace(',', '')
pa = a.decode('utf-8').replace('\u2212', '-')
nums = sorted(set(re.findall(r'(?<![\w.])-?\d*\.\d+%?', pa.replace(',', ''))))
miss = [x for x in nums if x.lstrip('-') not in src_text]
log.append('PART_A decimals %d; not found in Part B sources: %s' % (len(nums), miss))
ints = sorted(set(re.findall(r'(?<![\w.])\d{1,3},\d{3}(?!\d)', a.decode('utf-8'))))
log.append('PART_A grouped integers %s; not found: %s' % (ints, [x for x in ints if x.replace(',', '') not in src_text]))
q = ('\n'.join(parts) + '\n').encode('utf-8')
with open(out, 'wb') as f: f.write(q)  # the first build (scrub rule hit two metric names) was never sent and is overwritten
log.append('%s sha256 %s bytes %d' % (out.name, hashlib.sha256(q).hexdigest(), len(q)))
(here / ('BUILD_LOG_' + out.stem + '.txt')).write_text('\n'.join(log) + '\n', encoding='utf-8')
print('\n'.join(log))
