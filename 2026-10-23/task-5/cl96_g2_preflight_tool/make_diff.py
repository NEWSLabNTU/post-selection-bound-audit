"""CL v0.96: DIFF_from_cl90_fix2.diff (remote, runner, each against its CL v0.90 fix2 base) and the process-scan and isolation-ledger
parts against their CL v0.88.1 source, which the fix2 base does not contain.  Reads only; writes only that one file."""
import difflib
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
T5 = HERE.parent
PAIRS = ((T5 / 'cl90_c2r_0001_readonly_check/remote_c2r_0001_readonly_fix2.py', HERE / 'remote_g2_preflight.py'),
         (T5 / 'cl90_c2r_0001_readonly_check/run_c2r_0001_readonly_fix2.py', HERE / 'run_g2_preflight.py'),
         (T5 / 'cl90_c2r_0001_readonly_check/snapshot_old_evidence.py', HERE / 'snapshot_old_evidence.py'))
CL88 = T5 / 'cl88_1_c2r_tools/remote_c2r_v4_1.py'


def lines(path):
    return path.read_text(encoding='utf-8').splitlines(keepends=True)


def between(path, start, end):
    """The text from the line starting with `start` up to the line starting with `end`."""
    out, on = [], False
    for line in lines(path):
        if re.match(start, line):
            on = True
        elif on and re.match(end, line):
            break
        if on:
            out.append(line)
    return out


def main():
    chunks = []
    for old, new in PAIRS:
        chunks.extend(difflib.unified_diff(lines(old), lines(new), old.relative_to(T5).as_posix(), new.relative_to(T5).as_posix(), n=2))
    new = HERE / 'remote_g2_preflight.py'
    for label, s_old, e_old, s_new, e_new in (('process scan', r'class ProcFS', r'def scan\(label\)', r'class ProcOverCap', r'def bound_rec_lists'),
                                              ('isolation ledger read', r'def isolation_ledger', r'def bindings', r'def side_stats', r'# -+ sections')):
        chunks.append('\n# ---- %s: CL v0.88.1 remote_c2r_v4_1.py against remote_g2_preflight.py ----\n' % label)
        chunks.extend(difflib.unified_diff(between(CL88, s_old, e_old), between(new, s_new, e_new), 'cl88_1_c2r_tools/remote_c2r_v4_1.py', 'cl96_g2_preflight_tool/remote_g2_preflight.py', n=2))
    (HERE / 'DIFF_from_cl90_fix2.diff').write_bytes(''.join(chunks).encode('utf-8'))


if __name__ == '__main__':
    main()
