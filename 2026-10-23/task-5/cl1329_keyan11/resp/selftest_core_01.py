"""Run response_core.selftest on the PC (synthetic only).  usage: selftest_core_01.py <response_core sha256> [break]"""
import hashlib, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
assert hashlib.sha256((HERE / 'response_core.py').read_bytes()).hexdigest() == sys.argv[1]
sys.path.insert(0, str(HERE))
import response_core as rc
res = rc.selftest(break_one=sys.argv[2:] == ['break'])
for name, ok, info in res:
    print('SELFTEST', 'PASS' if ok else 'FAIL', name, info if not ok else '')
print('SELFTEST_RESULT', 'PASS' if all(ok for _, ok, _ in res) else 'FAIL', len(res))
