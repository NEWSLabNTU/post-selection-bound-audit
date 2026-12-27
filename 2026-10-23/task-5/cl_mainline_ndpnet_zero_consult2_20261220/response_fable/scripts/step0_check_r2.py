"""Step 0 for dispatch 3897a7cb (second-round consult): digests of the dispatch and of C01-C05, the CLAIMS receipt of the
dispatch (only its recorded-digest line and its last line are printed), and the byte form of the four packet parts.
Read-only; prints observed and expected. The four parts' contents are not printed."""
import hashlib, os, re, sys

sys.stdout.reconfigure(encoding='utf-8', errors='backslashreplace')
T5 = r'D:\Codex\2026-10-23\task-5'
D2 = os.path.join(T5, 'cl_mainline_ndpnet_zero_consult2_20261220')
NAME = 'DISPATCH_API_R2_NDPNET_ZERO_CRITERION_20261220'
DISPATCH_SHA = '3897a7cb181f627d278727992758606b8193132874830e3f46127fd8d5f59227'  # given by the owner in chat
bad = n = 0


def show(name, obs, exp):
    global bad, n
    n += 1
    bad += obs != exp
    print('%-22s expected %r | observed %r | %s' % (name, exp, obs, 'MATCH' if obs == exp else 'MISMATCH'))


raw = open(os.path.join(D2, NAME + '.md'), 'rb').read()
show('dispatch', hashlib.sha256(raw).hexdigest(), DISPATCH_SHA)
claims = re.findall(r'^(C\d\d) \| sha \| T5\\(\S+) \| ([0-9a-f]{64})\s*$', raw.decode('utf-8'), re.M)
show('sha claims found', [c[0] for c in claims], ['C01', 'C02', 'C03', 'C04', 'C05'])
parts = {}
for cid, rel, exp in claims:
    b = open(os.path.join(T5, rel), 'rb').read()
    show('%s %s' % (cid, os.path.basename(rel)), hashlib.sha256(b).hexdigest(), exp)
    if cid != 'C05':
        parts[cid] = b
lines = open(os.path.join(D2, 'CLAIMS_%s.txt' % NAME), encoding='utf-8-sig').read().splitlines()
rec = [l for l in lines if l.startswith('draft sha256')]
show('receipt digest', re.findall(r'[0-9a-f]{64}', ' '.join(rec)), [DISPATCH_SHA])
show('receipt last line', [l for l in lines if l.strip()][-1], 'RESULT: PASS')
print('compared %d items, mismatches %d' % (n, bad))
print('--- byte form of the parts (facts, no expected value) ---')
for cid, b in parts.items():
    t = b.decode('utf-8')
    print('%s bytes %d | BOM %s | CR count %d | trailing newlines %d | key-like strings %d | attachment marker lines inside %d' % (
        cid, len(b), b.startswith(b'\xef\xbb\xbf'), b.count(b'\r'), len(t) - len(t.rstrip('\n')),
        len(re.findall(r'sk-[A-Za-z0-9_\-]{16,}', t)), len(re.findall(r'^===== 附件', t, re.M))))
sys.exit(1 if bad else 0)
