"""Supersedes make_submission_hold.py, which is kept unchanged (note 02 r2 B).

Why, from diag_submission_hold.py's raw output, written before this runs: the file is valid UTF-8 and parses when decoded
first; Python 3.9.13's file tokenizer failed on it (it has a 531-byte line).  Changes: (a) decode as UTF-8, then compile;
(b) one line in the document lists this case.  Nothing compared and no approved or submitted value changes.

usage: make_submission_hold_02.py WORKFLOW_RESULT
"""
import difflib
import pathlib
import sys

S = pathlib.Path(__file__).resolve().parent
old = (S / 'make_submission_hold.py').read_text(encoding='utf-8')
anchor = '\n## 三、批准前要知道的后果\n'
note = ("- 说明 02 B 节第三例：本文的生成脚本第一次因编码解析报错，rc 1，未写任何文件："
        "{F(R / 'SUBMISSION_HOLD_MAKE_OUTPUT.txt')}；"
        "诊断 {F(R / 'SUBMISSION_HOLD_MAKE_DIAG_OUTPUT.txt')}；"
        "修正与只再跑一次的输出 `SUBMISSION_HOLD_MAKE_RERUN_OUTPUT.txt`。\n")
if old.count(anchor) != 1:
    sys.exit('STOP: anchor does not apply exactly once')
new = old.replace(anchor, note + anchor)
sys.stdout.writelines(difflib.unified_diff(old.splitlines(True), new.splitlines(True),
                                           'make_submission_hold.py', 'make_submission_hold.py as amended by _02', n=0))
sys.stdout.flush()
exec(compile(new, 'make_submission_hold.py (as amended by _02)', 'exec'),
     {'__name__': '__main__', '__file__': str(S / 'make_submission_hold.py')})
