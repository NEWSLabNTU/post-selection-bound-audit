"""Own driver (research 11, 2026-12-24; coordinator acceptance ORDER_TONGCHOU_ACCEPT_S5_FINAL_20261224.md item 1):
one call of receipt_p01.accept (943b62d9..., the 12-22 plan) on the ssh_log collection #11449 that receive5.py
verified (stdout 736dfa05...), the E9.json bytes fetched by fetch_e9_01.sh (#11460) and decoded by decode_e9_01.py,
and the fixed group table GROUPS_CL1318.tsv (55a76083...).  Writes the projection receipt once to
restricted_pc/S5_PROJECTION.json (site_custody.pack, one line), re-reads it the way t1_run.py line 334 does and checks
the fields the T1 path uses (kit05 t1_run.py 334-338, bind_pc.py 101-105).  Prints counts, digests and booleans of the
receipt's own guards only: never a row, an event, a diagnostic or any S5 value.
Usage: python run_receipt_p01_01.py"""
import ast
import hashlib
import json
import sys
from pathlib import Path

HOME = Path(__file__).resolve().parent
PORT = HOME.parent
KIT = PORT.parent / 'ndp_t1/r5/kit05/t1'
sys.path.insert(0, str(HOME))
import receipt_p01 as R

RECEIPT_SHA = '943b62d99f20db8627422a132595fd0c9908701560bb26cded5ced88278cb2fa'
BIND_PC_SHA = '656282b4a54898755ad4ae7669e6a9fb31a3d1be3ce5f31c4158809db735e834'
N, CLOSED = 11449, '736dfa05751b06dec976f6c88384154369c749bed7c64fab1853f517a23b19e2'
E9_SHA = 'ac384d0f8e68f6bbb7967d5a69d80fcbb456c1e8a99b4f6e44a2970a31073c27'


def sha(b):
    return hashlib.sha256(b).hexdigest()


def need(ok, why):
    if not ok:
        raise SystemExit('STOP ' + why)


def unique(pairs):
    x = dict(pairs)
    need(len(x) == len(pairs), 'duplicate key')
    return x


need(sha(Path(R.__file__).read_bytes()) == RECEIPT_SHA, 'receipt_p01 digest')
blob = (HOME / 'restricted_pc/E9.json').read_bytes()
need(sha(blob) == E9_SHA, 'E9 bytes')
plan = (PORT / 'nl04/code/retained107/GROUPS_CL1318.tsv').read_bytes()
need(sha(plan) == R.PLAN, 'group table')
out = R.accept(N, CLOSED, blob, plan)
data = R.pack(out) + b'\n'
target = HOME / 'restricted_pc/S5_PROJECTION.json'
need(not target.exists(), 'target exists')
with open(target, 'xb') as f:
    f.write(data)
back = target.read_bytes()
need(back == data, 'written bytes')
p = json.loads(back, object_pairs_hook=unique)
# The fields the T1 path reads (t1_run.py 334-338) and compares (bind_pc.py 101-105).
src = (KIT / 'bind_pc.py').read_bytes()
need(sha(src) == BIND_PC_SHA, 'kit05 bind_pc digest')
node = next(n for n in ast.parse(src).body if isinstance(n, ast.Assign) and getattr(n.targets[0], 'id', '') == 'MATCH')
match = {k.arg: ast.literal_eval(k.value) for k in node.value.keywords}
checks = dict(
    match=all(p[k] == v for k, v in match.items()),
    rows_107=len(p['rows']) == 107,
    events_24=len(p['events']) == 24,
    closed=p['closed'] == CLOSED,
    restricted=p['restricted'] == E9_SHA,
    flags_false=p['release'] is False and p['certified'] is False and p['zero_proven'] is False,
    hex=all(len(p[k]) == 64 and all(c in '0123456789abcdef' for c in p[k]) for k in ('closed', 'restricted')),
)
print('RECEIPT_P01 accept passed: record', N, 'closed', CLOSED, 'restricted', E9_SHA)
print('PROJECTION_FILE', target, 'bytes', len(back), 'sha256', sha(back), 'lines', back.count(b'\n'))
print('KEYS', sorted(p))
print('T1_FIELDS', ' '.join('%s=%s' % kv for kv in checks.items()))
print('RESULT', 'PASS' if all(checks.values()) else 'FAIL')
