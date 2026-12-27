"""The check programs against entry r7: only names of programs change (entry r4 -> r7, landed check r3 -> r4, P/T/U r6 -> r7, the runner's own parts). Every replacement must hit as often as stated; outputs/CHECKS_R7_DIFF.txt holds the differences."""
import difflib, hashlib
from pathlib import Path
H = Path(__file__).resolve().parents[1]; S = H.parent / 'cl1187_dense_checks/code'; diff = ''
def make(src, dst, pairs):
    global diff
    a = b = (S / src).read_text(encoding='utf-8')
    for x, y, n in pairs: assert b.count(x) == n, (src, b.count(x), x); b = b.replace(x, y)
    (H / 'code' / dst).open('xb').write(b.encode()); compile(b, dst, 'exec'); diff += ''.join(difflib.unified_diff(a.splitlines(1), b.splitlines(1), src, dst, n=0)); print(hashlib.sha256(b.encode()).hexdigest(), dst)
make('n0_checks_r6.py', 'n0_checks_r7.py', [("spec_from_file_location('n0_ledger_r4', HERE / 'n0_ledger_r4.py')", "spec_from_file_location('n0_ledger_r7', HERE / 'n0_ledger_r7.py')", 1), ("n0_sha256=n0.sha(HERE / 'n0_ledger_r4.py')", "n0_sha256=n0.sha(HERE / 'n0_ledger_r7.py')", 1), ('the amplitude index of the stream is the registered one; nothing else changed.\n', 'the amplitude index of the stream is the registered one; nothing else changed.\nr7 = r6 run against n0_ledger_r7.py (landed displacement kept as float64); nothing else changed.\n', 1)])
make('kd_in_memory.py', 'kd_in_memory_02.py', [("['n0_ledger_r4.py'", "['n0_ledger_r7.py'", 1), ("['n0_landed_check_r3.py'", "['n0_landed_check_r4.py'", 1), ('entry r4 with --predictor marker, n0_marker_readback_r2, n0_landed_check_r3.', 'entry r7 with --predictor marker, n0_marker_readback_r2, n0_landed_check_r4.', 1)])
make('total_checks.py', 'total_checks_02.py', [("dg['code/n0_ledger_r4.py']", "dg['code/n0_ledger_r7.py']", 1), ("dg['code/n0_checks_r6.py']", "dg['code/n0_checks_r7.py']", 1), ("dg['code/n0_landed_check_r3.py']", "dg['code/n0_landed_check_r4.py']", 1)])
make('run_checks.py', 'run_checks_02.py', [("str(code / 'n0_checks_r6.py')", "str(code / 'n0_checks_r7.py')", 1), ("str(code / 'kd_in_memory.py')", "str(code / 'kd_in_memory_02.py')", 1), ("str(code / 'total_checks.py')", "str(code / 'total_checks_02.py')", 1), ('checks P, T, U (n0_checks_r6), K (marker run of entry r4 + readback r2) and D (landed r3)', 'checks P, T, U (n0_checks_r7), K (marker run of entry r7 + readback r2) and D (landed r4)', 1)])
(H / 'outputs/CHECKS_R7_DIFF.txt').open('xb').write(diff.encode()); print(diff)
