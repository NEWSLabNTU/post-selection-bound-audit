# -*- coding: utf-8 -*-
"""Supersedes make_addendum_n1b_3.py, which is kept unchanged.  Its one run stopped before writing anything
(records/ADDENDUM_N1b_3_MAKE_OUTPUT.txt).

Why, written before this runs: it looked for the runner's closing digest line as 'script NAME sha256 after', but
run_check2.sh writes 'script sha256 after HASH' (no name), so it stopped at the first run output.  Changes:
  a. that one pattern;
  b. one paragraph before section 1 that says so, with the digests of both scripts and the stopped output.
Nothing else; no check is removed.  Each replacement must apply exactly once; the diff is printed.
usage: make_addendum_n1b_3_02.py WORKFLOW_OUTPUT JOURNAL WORKFLOW_SCRIPT
"""
import difflib
import pathlib
import sys

S = pathlib.Path(__file__).resolve().parent
old = (S / 'make_addendum_n1b_3.py').read_text(encoding='utf-8')
H1 = "    '## 1 这一分区由存好的脚本复核（CL566 第 3 节）',\n"
changes = [
    ("one(po, r'^script \\S+ sha256 after ')", "one(po, r'^script sha256 after ')"),
    (H1,
     "    '本补充由 %s 生成。它取代 %s：后者唯一一次运行在写任何文件之前停下（%s：`%s`），因为它把运行器末行的摘要格式写错了。'\n"
     "    '这是本机自己的生成脚本的错误，不涉及服务器；照纪律第 9 条另存新名，原文件不改。改动见 _02 的说明。'\n"
     "    % (ref(X / 'make_addendum_n1b_3_02.py'), ref(X / 'make_addendum_n1b_3.py'),\n"
     "       ref(R / 'ADDENDUM_N1b_3_MAKE_OUTPUT.txt'), one(R / 'ADDENDUM_N1b_3_MAKE_OUTPUT.txt', r'^STOP: ')),\n"
     "    '',\n" + H1),
]
new = old
for a, b in changes:
    if new.count(a) != 1:
        print('STOP: replacement does not apply exactly once:', a)
        sys.exit(1)
    new = new.replace(a, b)
sys.stdout.writelines(difflib.unified_diff(old.splitlines(True), new.splitlines(True), 'make_addendum_n1b_3.py',
                                           'make_addendum_n1b_3.py as amended by _02', n=0))
exec(compile(new, 'make_addendum_n1b_3.py (as amended by _02)', 'exec'),
     {'__name__': '__main__', '__file__': str(S / 'make_addendum_n1b_3.py')})
