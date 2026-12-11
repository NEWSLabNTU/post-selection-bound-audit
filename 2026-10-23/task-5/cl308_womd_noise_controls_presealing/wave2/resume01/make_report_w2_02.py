# -*- coding: utf-8 -*-
"""Supersedes make_report_w2.py, which is kept unchanged.  Its one run stopped before writing anything
(records/REPORT_W2_MAKE_OUTPUT.txt: TypeError at line 347).

Why, written before this runs: line 347 wrote R / 'NAME_%s.txt' % p, which Python reads as (R / 'NAME_%s.txt') % p.
Changes:
  a. the two expressions on that line get parentheses: R / ('NAME_%s.txt' % p);
  b. the report's second line names this wrapper, the original and the stopped first run, with their digests.
Nothing else; no check is removed.  Each replacement must apply exactly once; the diff is printed.
usage: make_report_w2_02.py MAP_WORKFLOW_OUTPUT MAP_JOURNAL MAP_WORKFLOW_SCRIPT
"""
import difflib
import pathlib
import sys

S = pathlib.Path(__file__).resolve().parent
old = (S / 'make_report_w2.py').read_text(encoding='utf-8')
changes = [
    ("R / 'PARTITION_REHEARSAL_20261006_%s_CHECK_OUTPUT.txt' % p", "R / ('PARTITION_REHEARSAL_20261006_%s_CHECK_OUTPUT.txt' % p)"),
    ("R / 'PARTITION_REHEARSAL_20261006_%s_CHECK_RERUN_OUTPUT.txt' % p", "R / ('PARTITION_REHEARSAL_20261006_%s_CHECK_RERUN_OUTPUT.txt' % p)"),
    ("    '数字、时刻、摘要与引文都由 `wave2/resume01/make_report_w2.py` 从保存的文件读出；行号与来源随处注明。',\n",
     "    '数字、时刻、摘要与引文都由 %s 从保存的文件读出；它在内存里改 %s 一行的运算优先级，后者唯一一次运行在写任何文件之前报错（%s）。行号与来源随处注明。'\n"
     "    % (ref(X / 'make_report_w2_02.py'), ref(X / 'make_report_w2.py'), ref(R / 'REPORT_W2_MAKE_OUTPUT.txt')),\n"),
]
new = old
for a, b in changes:
    if new.count(a) != 1:
        print('STOP: replacement does not apply exactly once:', a[:80])
        sys.exit(1)
    new = new.replace(a, b)
sys.stdout.writelines(difflib.unified_diff(old.splitlines(True), new.splitlines(True), 'make_report_w2.py',
                                           'make_report_w2.py as amended by _02', n=0))
exec(compile(new, 'make_report_w2.py (as amended by _02)', 'exec'),
     {'__name__': '__main__', '__file__': str(S / 'make_report_w2.py')})
