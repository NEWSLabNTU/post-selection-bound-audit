"""Two certificates on one card. Owner ruling 2026-12-22, item 4: each needs 8,192 MiB free when it starts; both run together
when both fit; when only one fits, 07 waits for the result of 08B and 08 goes first. Other programs only count as used memory."""
import os,json,time
from pathlib import Path
from supervisor import need,read,HOME,dest
import retired
EACH=8192
JOB=HOME/'MT_CL1330_08B'
def has(p):return os.path.lexists(p)
def number(s):
    """absent, waiting, loading (started, its memory may not be taken yet), loaded, ended."""
    base=dest(s);code=base.with_name(base.name+'_code');arm=base/'certificate'
    if not has(code):return 'absent'
    if has(code/'EXIT'):return 'ended'
    if not has(arm/'START'):
        # A delivery that broke off leaves a folder in which nothing runs and nothing can be started again.
        return 'waiting' if time.time()-code.lstat().st_mtime<600 or retired.running(code) else 'ended'
    if not Path('C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/o1c/proc',str(json.loads(read(arm/'START'))['parent'])).exists():return 'ended'
    # The host check runs the 128-row and one-row batches first, so its receipt means the memory is taken.
    return 'loaded' if has(arm/'HOST_CHECK_RECEIPT.json') else 'loading'
def rule(s,g):
    """What the other number is doing, and for how many programs there must be room before this one starts."""
    if s=='08':
        o=number('07');return '07_'+o,2 if o=='loading' else 1
    need(s=='07' and type(g['s08_expected']) is bool)
    o=number('08')
    if o in ('loading','loaded','ended'):return '08_'+o,2 if o=='loading' else 1
    if o=='absent' and not g['s08_expected']:return '08_not_expected',1
    if not has(JOB/'EXIT'):return '08B_open',2
    return ('08B_passed',2) if read(JOB/'EXIT')==b'0\n' else ('08B_not_passed',1)
