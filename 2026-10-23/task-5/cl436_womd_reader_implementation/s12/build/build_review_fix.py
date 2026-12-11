"""CL436: items A-F r6, gap table file revision r7, process order r4, from r5 / r6 / r3 and the exact old->new blocks in
src/CL436_REVIEW_FIX_r1.md (fixes from the read-only review wf_961812c4-951; facts re-derived by S47).
Every input is checked against its digest; every old text must occur exactly once at the moment it is replaced; all
outputs must be absent before anything is written; outputs are created exclusively. Nothing is run.
"""
import difflib
import hashlib
import pathlib
import re
import sys

S = pathlib.Path(__file__).resolve().parents[1]
SRC = S / 'src'
SPEC = S.parents[1] / 'cl430_womd_reader_spec/out/SPEC_WOMD_READER_v0_3.md'


def need(cond, what):
    if not cond:
        print('STOP:', what)
        sys.exit(1)


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


T = {
    'ITEMS': (SRC / 'SECTION_12_ITEMS_A_TO_F_r5.md', '0824a02ec7bd9d54a3e2878e043b6361e24193af3fa3f85b309894b06424f328',
              SRC / 'SECTION_12_ITEMS_A_TO_F_r6.md', S / 'records/D20_items_r5_to_r6.diff'),
    'GAPS': (SRC / 'SECTION_RELEASE_GAPS_r6.md', 'edc6cf928e0b7ef01de11c0d21895a2bd318ec21192f17845a1ae0e2aa7e1c3d',
             SRC / 'SECTION_RELEASE_GAPS_r7.md', S / 'records/D21_gaps_r6_to_r7.diff'),
    'PROC': (SRC / 'SECTION_PROCESS_ORDER_r3.md', 'b28ac4efa80497c20622cd6be1800d4eb84149cce97cca5ebb42a03a6bf0c26c',
             SRC / 'SECTION_PROCESS_ORDER_r4.md', S / 'records/D22_proc_r3_to_r4.diff'),
}
for k, (src, want, out, dif) in T.items():
    need(sha(src) == want, 'digest ' + src.name)
    need(not out.exists() and not dif.exists(), 'output exists for ' + k)
BLK = SRC / 'CL436_REVIEW_FIX_r1.md'
print('blocks', BLK.name, sha(BLK))
spec7 = SPEC.read_text(encoding='utf-8').replace('\r\n', '\n').split('\n')[6]
m = re.findall(r'A:553–574 governs the real entry, including its unsuccessful paths\.', spec7)
need(len(m) == 1, 'spec line 7 sentence')

blocks, cur, mode = [], None, None
for line in BLK.read_text(encoding='utf-8').replace('\r\n', '\n').split('\n'):
    h = re.match(r'^@@(ITEMS|GAPS|PROC) (\S+) ?(.*)$', line)
    if h and mode is None:
        cur = {'target': h.group(1), 'id': h.group(2), 'old': [], 'new': []}
        continue
    if line == '<<<OLD' and cur is not None and mode is None:
        mode = 'old'
    elif line == '===NEW' and mode == 'old':
        mode = 'new'
    elif line == '>>>END' and mode == 'new':
        blocks.append(cur)
        cur, mode = None, None
    elif mode in ('old', 'new'):
        cur[mode].append(line)
    else:
        need(line == '', 'unexpected line outside a block: %r' % line[:60])
need(mode is None, 'unterminated block')
ids = [b['id'] for b in blocks]
need(len(ids) == len(set(ids)), 'duplicate block ids')

text = {k: v[0].read_text(encoding='utf-8') for k, v in T.items()}
for b in blocks:
    old, new = '\n'.join(b['old']), '\n'.join(b['new']).replace('@@SPEC7@@', m[0])
    need(old and '@@' not in new, 'block %s empty or unreplaced marker' % b['id'])
    c = text[b['target']].count(old)
    need(c == 1, 'block %s: old text found %d times' % (b['id'], c))
    text[b['target']] = text[b['target']].replace(old, new)
for k, (src, want, out, dif) in T.items():
    with open(str(out), 'x', encoding='utf-8', newline='\n') as f:
        f.write(text[k])
    d = ''.join(difflib.unified_diff(src.read_text(encoding='utf-8').splitlines(True), text[k].splitlines(True),
                                     src.name, out.name, n=0))
    with open(str(dif), 'x', encoding='utf-8', newline='\n') as f:
        f.write(d)
    print('%s: %d blocks | %s %s | %s %s' % (k, sum(b['target'] == k for b in blocks), out.name, sha(out), dif.name, sha(dif)))
