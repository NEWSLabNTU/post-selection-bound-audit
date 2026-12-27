"""Release lock cells for NDPNet T1 (coordinator arrangement 12-24, item 1; ORDER_TONGCHOU_LOCKS_PRESTART_20261224.md).

usage: fill_locks_01.py <T5> <out file, new>
Reads the three digests from the signature record's claims block (never typed), checks each against the actual file in
cl_mainline_ndp_lock_20261224, checks the note to the coordinator names the same three digests, and checks that the
inventory review pins the numeric-inventory digest that the r10 dry run printed (dry_t1s10_01_call01.txt line 13).
Writes the three cell values and the checks to <out file> (exclusive create). Exit 0 = all checks PASS, 1 = STOP.
"""
import hashlib, os, re, sys

T5, OUT = sys.argv[1], sys.argv[2]
SIG_DIR = os.path.join(T5, 'cl_mainline_signatures_20261224')
NOTE = os.path.join(SIG_DIR, 'NOTE_TO_COORDINATOR_LOCKS_SIGNED_20261224.md')
NOTE_SHA = '39ed4367e60888d03531fbe7d28f8e21d7a9bc8bf4876d8364119ec3f3799e90'  # given with the arrangement
SIG = os.path.join(SIG_DIR, 'SIGNATURE_RECORD_MTR_LOCK_AND_NDP_LOCK_20261224.md')
LOCK = os.path.join(T5, 'cl_mainline_ndp_lock_20261224')
DRY = os.path.join(T5, 'cl1329_keyan11', 'ndp_t1', 'r5', 'l241', 'dry_t1s10_01_call01.txt')
CELLS = [('source', 'SOURCE_NDP_T1_20261224.md'),
         ('fixed_decision_sha256', 'FIXED_DECISION_NDP_T1_20261224.md'),
         ('inventory_review_sha256', 'INVENTORY_REVIEW_NDP_T1_20261224.md')]
HEX = re.compile(r'[0-9a-f]{64}')
lines, ok = [], True


def sha(b):
    return hashlib.sha256(b).hexdigest()


def check(name, observed, expected):
    global ok
    good = observed == expected
    ok = ok and good
    lines.append('%s | observed %s | expected %s | %s' % (name, observed, expected, 'PASS' if good else 'FAIL'))


def claim_shas(text):
    """file name -> digest, from 'Cnn | sha | <path> | <64 hex>' lines of the claims block."""
    out = {}
    block = text.split('```claims', 1)[1].split('```', 1)[0]
    for l in block.splitlines():
        f = [x.strip() for x in l.split('|')]
        if len(f) == 4 and f[1] == 'sha' and HEX.fullmatch(f[3]):
            out.setdefault(f[2].replace('\\', '/').rsplit('/', 1)[-1], []).append((f[0], f[2], f[3]))
    return out


note = open(NOTE, 'rb').read()
check('note digest', sha(note), NOTE_SHA)
sigb = open(SIG, 'rb').read()
lines.append('signature record %s sha256 %s bytes %d' % (os.path.basename(SIG), sha(sigb), len(sigb)))
note_claims = claim_shas(note.decode('utf-8'))
check('note C14 names this signature record', [c[2] for c in note_claims.get(os.path.basename(SIG), [])], [sha(sigb)])
sig_claims = claim_shas(sigb.decode('utf-8'))
values = {}
for cell, name in CELLS:
    got = sig_claims.get(name, [])
    check('%s: claims in the signature record naming %s' % (cell, name), len(got), 1)
    signed = got[0][2] if got else None
    check('%s: claim path folder' % cell, got[0][1].replace('\\', '/').split('/')[1] if got else None,
          'cl_mainline_ndp_lock_20261224')
    actual = sha(open(os.path.join(LOCK, name), 'rb').read())
    check('%s: signed digest equals the file in cl_mainline_ndp_lock_20261224' % cell, actual, signed)
    check('%s: note names the same digest' % cell, [c[2] for c in note_claims.get(name, [])], [signed])
    values[cell] = signed
# the inventory review must pin the digest the r10 dry run printed
dry = open(DRY, 'rb').read().decode('utf-8').splitlines()
m = re.fullmatch(r'.*INVENTORY_MATCH yes ([0-9a-f]{64})', dry[12])
check('dry record line 13 has INVENTORY_MATCH yes <digest>', bool(m), True)
want = m.group(1) if m else None
inv = open(os.path.join(LOCK, CELLS[2][1]), 'rb').read().decode('utf-8')
pin = re.findall(r'数值清单的 SHA-256 是 ([0-9a-f]{64})', inv)
check('inventory review: sentence naming the pinned digest, count', len(pin), 1)
check('inventory review pins the r10 dry digest', pin[0] if pin else None, want)
check('pinned digest starts aad37f41 (arrangement item 1)', (pin[0] if pin else '')[:8], 'aad37f41')
lines.append('RESULT %s' % ('PASS' if ok else 'STOP'))
for cell, _ in CELLS:
    lines.append('CELL %s %s' % (cell, values.get(cell)))
text = '\n'.join(lines) + '\n'
with open(OUT, 'xb') as f:
    f.write(text.encode('utf-8'))
print(text, end='')
sys.exit(0 if ok else 1)
