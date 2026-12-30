"""One local check of pinned in-memory interfaces. No real loader or summaries."""
import hashlib
import sys
import traceback
import types
from pathlib import Path

W = Path(__file__).resolve().parent
T = W.parents[1]
TABLE = [
 [
  "history_d1",
  "cl1329_keyan11/range_a04_28d_distance/history_d1.py",
  "7caeb89e867544c3aceb342f662d82c3046469895f3747af4361261408dea281"
 ],
 [
  "nm28h",
  "cl1332_mtr_nuplan_118/range_a04_28h/nm28h.py",
  "77cc4168d05914e628e412172f48a3144bd5860008f6aa9b5b075e0eb96c708a"
 ],
 [
  "cases_nm28h",
  "cl1332_mtr_nuplan_118/range_a04_28h/cases_nm28h.py",
  "6b7754cff3b95115b34f4b56dd8fc81f3a5d651995fbb20c493ab79c246224ad"
 ],
 [
  "verify_nm28h",
  "cl1332_mtr_nuplan_118/range_a04_28h/verify_nm28h.py",
  "8132a2a5659f67a348c9fbeef6c000cd0814b6a101c9a444e225821fccb56f08"
 ]
]


def sha(data):
    return hashlib.sha256(data).hexdigest()


def run(out, script_sha, plan_sha, receipt_sha):
    def check(label, obs, want):
        print(label, 'observed', repr(obs), 'expected', repr(want), file=out, flush=True)
        if type(obs) is not type(want) or obs != want:
            raise ValueError(label)

    pins = [(Path(__file__),script_sha), (W/'PLAN_NM_A04_28H.md',plan_sha),
            (W/'CLAIMS_PLAN_NM_A04_28H.txt',receipt_sha)]
    pins += [(T/p,h) for _,p,h in TABLE]
    src = {}
    for path, digest in pins:
        data = path.read_bytes()
        check('before '+path.name, sha(data), digest)
        src[path] = data
    lines = src[pins[2][0]].decode('utf-8-sig').splitlines()
    check('plan final', lines[-1], 'RESULT: PASS')
    check('plan digest', [s for s in lines if s.startswith('draft sha256 after fill:')],
          ['draft sha256 after fill: '+plan_sha])
    try:
        for name, path, _ in TABLE:
            check('fresh '+name, name in sys.modules, False)
            module = types.ModuleType(name)
            sys.modules[name] = module
            exec(compile(src[T/path], path, 'exec'), module.__dict__)
        count = sys.modules['verify_nm28h'].verify(check)
        print('One structural fixture. Single-field denials:', count, file=out, flush=True)
    finally:
        for path, digest in pins:
            check('after '+path.name, sha(path.read_bytes()), digest)


if __name__ == '__main__':
    with (W/'records/accept_nm28h.txt').open('x',encoding='utf-8') as out:
        try:
            run(out,*sys.argv[1:])
        except BaseException:
            traceback.print_exc(file=out)
            raise
        print('RESULT: PASS', file=out)
    print('28H NM fictional routing only, complete.')
