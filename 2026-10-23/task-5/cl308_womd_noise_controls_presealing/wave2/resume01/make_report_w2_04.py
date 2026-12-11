# -*- coding: utf-8 -*-
"""Supersedes make_report_w2_03.py, which is kept unchanged.  Its one run stopped before writing anything
(records/REPORT_W2_03_MAKE_OUTPUT.txt: '只再跑一次' matches two lines of the note-02 record).

Why, written before this runs: the first-case result is on the line that starts '- 新旧 diff：' (line 52); line 53 also
contains the phrase.  Changes:
  a. that pattern becomes r'^- 新旧 diff：';
  b. the report's second line names this wrapper and the stopped run as well.
Nothing else; no check is removed.  Each replacement must apply exactly once; the diff is printed.
usage: make_report_w2_04.py MAP_WORKFLOW_OUTPUT MAP_JOURNAL MAP_WORKFLOW_SCRIPT XCHECK_OUTPUT
"""
import difflib
import pathlib
import sys

S = pathlib.Path(__file__).resolve().parent
old = (S / 'make_report_w2_03.py').read_text(encoding='utf-8')
changes = [
    ("note02_rerun = one(NOTE02, r'只再跑一次')", "note02_rerun = one(NOTE02, r'^- 新旧 diff：')"),
    ("    '本版是第二版：数字、时刻、摘要与引文都由 %s 从保存的文件读出。",
     "    '本版是第二版：数字、时刻、摘要与引文都由 %s（在内存里改 %s 一处匹配式，后者唯一一次运行在写任何文件之前停下：%s）从保存的文件读出。' "
     "% (ref(X / 'make_report_w2_04.py'), ref(X / 'make_report_w2_03.py'), ref(R / 'REPORT_W2_03_MAKE_OUTPUT.txt')) + '"),
    ("'越界调用的记录 %s 与审查方裁定 %s。本版没有用任何代理。' % (ref(X / 'make_report_w2_03.py'), ref(R / 'REPORT_CL308_WAVE2_DRAFT.md'), ref(R13), ref(CL640)),",
     "'越界调用的记录 %s 与审查方裁定 %s。本版没有用任何代理。' % (ref(R / 'REPORT_CL308_WAVE2_DRAFT.md'), ref(R13), ref(CL640)),"),
]
new = old
for a, b in changes:
    if new.count(a) != 1:
        print('STOP: replacement does not apply exactly once:', a[:80])
        sys.exit(1)
    new = new.replace(a, b)
sys.stdout.writelines(difflib.unified_diff(old.splitlines(True), new.splitlines(True), 'make_report_w2_03.py',
                                           'make_report_w2_03.py as amended by _04', n=0))
exec(compile(new, 'make_report_w2_03.py (as amended by _04)', 'exec'),
     {'__name__': '__main__', '__file__': str(S / 'make_report_w2_03.py')})
