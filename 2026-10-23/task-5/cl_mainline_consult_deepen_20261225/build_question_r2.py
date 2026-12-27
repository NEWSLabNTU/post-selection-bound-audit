"""Assemble QUESTION.md = Part A + Part B (sources in full, line-numbered). No analysis.
usage: build_question_r2.py <T5 root> <out name>
r2 (2026-12-25): the address rule is the one of the pre-send scan (an address inside a folder name such as
'10200_<address>' is now replaced); accounts are replaced as well; key-like text and scenario ids stop the build."""
import hashlib, re, sys
from pathlib import Path
t5 = Path(sys.argv[1]); here = t5 / 'cl_mainline_consult_deepen_20261225'; out = here / sys.argv[2]
SRC = [
 ('B1', 'cl_mainline_logic_20261222/RESEARCH_LOGIC_ONEPAGE_20261222.md'),
 ('B2', 'cl_mainline_board_dense_20261222/MAINLINE_BOARD_DENSE_20261222.md'),
 ('B3', 'cl_mainline_five_models_20261222/MAINLINE_BOARD_FIVE_20261222.md'),
 ('B4', 'cl_mainline_dense_s6_20261223/BOARD_DENSE_S6_INTERNAL_20261223.md'),
 ('B5', 'cl486_projection_sign_v0_4/ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md'),
 ('B6', 'cl993_ndpnet_densetnt_seed08_ledger_criticalpath/contract_r3_frozen/WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md'),
 ('B7', 'cl_mainline_n6_method_check_20261223/CHECK_N6_FRAGILITY_F0_20261223.md'),
 ('B8', 'cl_mainline_consult_deepen_20261225/LEDGER_SNAPSHOT_20261225.txt'),
 ('B9', 'cl_mainline_mechanism_20261223/OWNER_PROF_MEETING_20261223.txt'),
 ('B10', 'cl_mainline_owner_20261224/OWNER_REPLY_WORDING_H11_20261224.txt'),
 ('B11', 'cl1329_keyan11/dense_bands/MAINLINE_BANDS_WOMD_AB_WF_20261223.md'),
]
IP = r'(?<![\d.])(?:\d{1,3}\.){3}\d{1,3}(?![\d.]*\d)'
PATH = r'(?<![\w.\]])/(?:home|mnt|data\d*|ssd\d*|raid\d*|root|srv|media|nas)/[^\s`"\'|)\]，。；、）]*'
ACCT = r'thsxw|12254|yatming|C:\\Users[^\s`"\'|)\]，。；、）]*|[\w.+-]+@[\w-]+(?:\.[\w-]+)*\.[A-Za-z]{2,}(?![\w])'
SCRUB = [(re.compile(IP), '[server address]'), (re.compile(PATH), '[server path]'), (re.compile(ACCT, re.I), '[account]')]
BAD = re.compile(r'(?<![A-Za-z])sk-[A-Za-z0-9_-]{16,}|gh[pousr]_\w{20,}|hf_\w{20,}|AKIA\w{12,}|AIza\w{20,}|OPENAI_API_KEY|Bearer |password\s*[:=]|BEGIN [A-Z ]*PRIVATE KEY|(?:scenario_id|window_id|scene_id|\bwid)\s*[=:]\s*\S*\d', re.I)
log = []
a = (here / 'PART_A_BRIEF_20261225.md').read_bytes()
log.append('PART_A sha256 ' + hashlib.sha256(a).hexdigest())
pa_lines = a.decode('utf-8').split('\n')
bad_a = [i + 1 for i, ln in enumerate(pa_lines) if BAD.search(ln) or any(r.search(ln) for r, _ in SCRUB)]
log.append('PART_A lines hit by a scrub or stop rule: %s' % bad_a)
parts = [a.decode('utf-8').rstrip('\n'), '', '# Part B. Source documents in full', '',
         'Each line is prefixed by its original line number. Server addresses, server paths and account names were replaced by [server address], [server path] and [account]; nothing else was changed.', '']
body_all = []; stop = bool(bad_a)
for tag, rel in SRC:
    raw = (t5 / rel).read_bytes(); txt = raw.decode('utf-8')
    lines = txt.split('\n')
    if lines and lines[-1] == '': lines = lines[:-1]
    hits = []
    new = []
    for ln in lines:
        ln = ln.rstrip('\r')
        for rx, rep in SCRUB:
            ln = rx.sub(lambda m, rep=rep: (hits.append(rep + ' <- ' + m.group()[:60]), rep)[1], ln)
        new.append(ln)
    bad = [i + 1 for i, ln in enumerate(new) if BAD.search(ln)]
    stop = stop or bool(bad)
    log.append('%s %s sha256 %s lines %d bytes %d scrubbed %d bad_lines %s' % (tag, rel, hashlib.sha256(raw).hexdigest(), len(lines), len(raw), len(hits), bad))
    for h in sorted(set(hits)): log.append('   scrub: %s (x%d)' % (h, hits.count(h)))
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
if stop:
    log.append('STOP: a key-like string, a scenario id, or a scrub hit inside Part A; nothing written')
else:
    q = ('\n'.join(parts) + '\n').encode('utf-8')
    with open(out, 'wb') as f: f.write(q)
    log.append('%s sha256 %s bytes %d' % (out.name, hashlib.sha256(q).hexdigest(), len(q)))
(here / ('BUILD_LOG_' + out.stem + '.txt')).write_text('\n'.join(log) + '\n', encoding='utf-8')
print('\n'.join(log))
