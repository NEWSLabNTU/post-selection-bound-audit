"""CL739 own tooling (not a check of the deliverable): byte-compile the r5 files changed or added, without writing
bytecode, so a syntax error is not first met inside the acceptance run.  usage (from v1_3_r5/code):
python -B ../../tools/smoke_import_r5.py"""
import sys

for p in ('cl162/run_planted.py', 'cl162/s07_watchdog.py', 'tests/test_cl739_supp09_r3_fix1.py', 'tests/standin_sigalrm_sigblock.py'):
    src = open(p, encoding='utf-8').read()
    try:
        compile(src, p, 'exec')
        print('compiles', p)
    except SyntaxError as e:
        print('SYNTAX', p, e)
        sys.exit(1)
