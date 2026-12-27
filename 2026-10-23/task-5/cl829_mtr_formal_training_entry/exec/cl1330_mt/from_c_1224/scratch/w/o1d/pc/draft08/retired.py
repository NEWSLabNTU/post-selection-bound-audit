"""The two order programs that waited for 08 C and ended on its stop mark. Administrative reads only, nothing is changed there."""
import os,json,re
from pathlib import Path
from supervisor import need,read,sha,enc,HOME
OLD={'08':dict(base='MT_CL1330_ORDER_HIGH_S08_08',package='706acea7bb8b78dfe5e88e65be14470fce2a6d13d3127281bfd794832e4a9f55',
               grant='0e92d90f7a2215ca66b902b6562234f439d1234f94325b22f750324f08e4c5eb',
               start='7e9b516a93b60dfe15ff698df79b7d0ca9fcb026e9bbe3f10ff7743c0048c310',
               closed='fdac890182183c41c7342aedf2e8e90e93d8fc0e160df12191bd435855ef003e'),
     '07':dict(base='MT_CL1330_ORDER_HIGH_S07_07',package='a870969ad2033aa715b7e4b8d2035ffbc340bd6c072553270508158f01f73079',
               grant='e362462baf8b0dcf587fc82f9284af3528e41c3315a3c1ce9184ed1c5d914928',
               start='1dbb6d30ac49cd9f0c1a12458d48530fed03fd11a25c72a788fe59efd27ba2b4',
               closed='e4bcfd3f046507f8893ca038dea6c06b3e5a2eb3526c63b55dec387b4cc09b31')}
def gone(pid,tick):
    """True when the recorded process has ended. A later process with the same number has another start tick."""
    try:v=(Path('C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/o1d/proc')/str(pid)/'stat').read_bytes().rsplit(b')',1)[1].split()
    except (FileNotFoundError,ProcessLookupError):return True
    return int(v[19])!=tick or v[0] in (b'Z',b'X')
def running(code):
    """Does any python or shell of this account still execute a program out of that folder? Relative names are read against its own folder.
    A tmux server keeps the command line of its first session for as long as it lives, so other programs are not looked at."""
    for p in Path('C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/o1d/proc').iterdir():
        if not p.name.isdigit():continue
        try:
            if p.stat().st_uid!=os.getuid():continue
            args=[os.fsdecode(a) for a in (p/'cmdline').read_bytes().split(b'\0') if a]
        except (FileNotFoundError,ProcessLookupError,PermissionError):continue
        if not args or not re.match('(python|bash|sh|dash)',args[0].rsplit('/',1)[-1].lstrip('-')):continue
        try:here=os.readlink(p/'cwd')
        except OSError:here='/'
        if any(os.path.join(here,a).startswith(str(code)+os.sep) for a in args[1:] if a.endswith(('.py','.sh'))):return True
    return False
def ended(s):
    z=OLD[s];base=HOME/z['base'];code=base.with_name(base.name+'_code')
    read(code/'FILES',z['package']);read(code/'grant.json',z['grant'])
    need(read(code/'EXIT')==read(base/'EXIT')==b'1\n' and not running(code))
    for d in (base,code):need(not os.path.lexists(d/'COMMON_STOP'))
    need(not os.path.lexists(base/'certificate'))
    return base
def unused(s,hold):
    """The old number ended while it waited, its certificate never began, and its formal arm is still the accepted one."""
    base=ended(s);z=OLD[s]
    h=json.loads(read(base/'HOLD',hold))
    # Why the last question failed does not matter; that it was the waiting phase does. The exact mark is bound by its digest.
    need(set(h)=={'phase','error','ns'} and h['phase']=='certificate_admission')
    for n in ('CLOSED','DEFERRED'):need(not os.path.lexists(base/n))
    arm=base/'formal'
    read(arm/'START',z['start']);v=json.loads(read(arm/'CLOSED',z['closed']))
    need(v['role']=='formal' and v['start']==z['start'] and v['release'] is False)
    need(v['stages']==[json.loads(read(arm/(x+'.exit'))) for x in ('produce','verify')] and [x['rc'] for x in v['stages']]==[0,0])
    need(v['totals']['windows']==32 and v['totals']['actions']==273)
    d=arm/'ledger'
    need(sha(read(d/'ORDER_VERIFIED.json'))==v['verification'] and sha(read(d/'SHA256SUMS.txt'))==v['manifest'])
    need(set(v['pins'])=={'RUN_IDENTITY.json','HEADER.json','LEDGER.jsonl','READBACK.json'})
    for n,p in v['pins'].items():read(d/n,p)
    return v
