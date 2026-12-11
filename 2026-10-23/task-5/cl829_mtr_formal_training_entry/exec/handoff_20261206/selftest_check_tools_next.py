"""Self-test of check_prepared_next.py and read_readback_next.py (night watch 2026-12-07). Writes only under SCRATCH.
With N=13 and the real calls #6181/#6214/#6215 their output must equal CHECK_PREPARED13_1.txt,
CHECK_PREPARED13_ROOTS_1.txt and READBACK13_1.txt (the readback tool adds one final code_and_config line), and the
materialized files must equal recovery13/observed/6214 and 6215 byte for byte.
usage: python -B selftest_check_tools_next.py SCRATCH
"""
import subprocess, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
R13 = HERE / 'recovery13'


def run(script, *args):
    p = subprocess.run([sys.executable, '-B', str(HERE / script), *map(str, args)], capture_output=True, text=True, encoding='utf-8')
    return p.returncode, p.stdout.splitlines()


def ref(name):
    return (R13 / name).read_text(encoding='utf-8').splitlines()


def same_dir(a, b):
    names = sorted(p.name for p in a.iterdir())
    return names == sorted(p.name for p in b.iterdir()) and all((a / n).read_bytes() == (b / n).read_bytes() for n in names)


def main():
    scratch = Path(sys.argv[1])
    scratch.mkdir(parents=True, exist_ok=False)
    ok = []
    rc, out = run('check_prepared_next.py', 'files', 13, 6181, 6214, scratch / 'obs')
    good = rc == 0 and out == ref('CHECK_PREPARED13_1.txt') and same_dir(scratch / 'obs/6214', R13 / 'observed/6214')
    print('CASE files_equal %s rc=%s' % ('PASS' if good else 'FAIL', rc))
    ok.append(good)
    rc, out = run('check_prepared_next.py', 'roots', 13, 6181, 6214, scratch / 'obs')
    good = rc == 0 and out == ref('CHECK_PREPARED13_ROOTS_1.txt')
    print('CASE roots_equal %s rc=%s' % ('PASS' if good else 'FAIL', rc))
    ok.append(good)
    rc, out = run('read_readback_next.py', 13, 6215, scratch / 'obs2')
    good = rc == 0 and out[:-1] == ref('READBACK13_1.txt') and out[-1] == 'code_and_config {"all_entry_code_unchanged": true, "config_and_canonical_binding_equal": true}' \
        and same_dir(scratch / 'obs2/6215', R13 / 'observed/6215')
    print('CASE readback_equal %s rc=%s last=%s' % ('PASS' if good else 'FAIL', rc, out[-1:] ))
    ok.append(good)
    rc, out = run('check_prepared_next.py', 'files', 13, 6181, 6214, scratch / 'obs')
    refused = rc != 0
    print('CASE existing_observed_dir_refused %s rc=%s' % ('PASS' if refused else 'FAIL', rc))
    ok.append(refused)
    print('RESULT %s %d/%d' % ('PASS' if all(ok) else 'FAIL', sum(ok), len(ok)))


if __name__ == '__main__':
    main()
