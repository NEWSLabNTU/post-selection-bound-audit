"""The two order programs that waited for 08 C and ended on its stop mark. Administrative reads only, nothing is changed there."""
import os,json,re
from pathlib import Path
from supervisor import need,read,sha,enc,HOME
OLD={'08':dict(base='MT_CL1330_ORDER_HIGH_S08_08',package='a8f82cf94b46deb4e0d29aeddf99151c3232c89d10cf23fd7ddfabd68b430063',
               grant='f5bf496de70edb7b531ad55151bba9ca915ce0610f66af299e74f0302f6736a6',
               start='7a98f5266a9bea2c4abca2a2f21506a0c991e21ee62a65414afe72b24002d2c4',
               closed='38e40cacbe29b3b9f01e921de52545f3540462e95a3eeb466cab6499903b644f'),
     '07':dict(base='MT_CL1330_ORDER_HIGH_S07_07',package='de01f937d272b4994c7c26b4cb0e23c8a06045d68b8eb5909071ecc8506f3725',
               grant='8696a261bc0cbd3df1693d0be95a35e35b629683cd6799d73928b8c14e5aa562',
               start='07c91a7f991029ce081d5bb54ea9e254d8636bd095ab6977948ccc8690705979',
               closed='f8bbbfda40782e8ea7e54e44f921f78be36c9fee2d5b710d8916c256a8d579ac')}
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
