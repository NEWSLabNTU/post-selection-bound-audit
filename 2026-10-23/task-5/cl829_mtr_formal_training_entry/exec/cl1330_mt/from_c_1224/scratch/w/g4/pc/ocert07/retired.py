"""The two order programs that waited for 08 C and ended on its stop mark. Administrative reads only, nothing is changed there."""
import os,json
from pathlib import Path
from supervisor import need,read,sha,enc,HOME
OLD={'08':dict(base='MT_CL1330_ORDER_HIGH_S08_08',package='a8f82cf94b46deb4e0d29aeddf99151c3232c89d10cf23fd7ddfabd68b430063',
               grant='f5bf496de70edb7b531ad55151bba9ca915ce0610f66af299e74f0302f6736a6',
               start='7a98f5266a9bea2c4abca2a2f21506a0c991e21ee62a65414afe72b24002d2c4',
               closed='a0a7051def117da5cdb5ab860f65d728bb279197223fd2a16dfd04b9268ef74b'),
     '07':dict(base='MT_CL1330_ORDER_HIGH_S07_07',package='de01f937d272b4994c7c26b4cb0e23c8a06045d68b8eb5909071ecc8506f3725',
               grant='8696a261bc0cbd3df1693d0be95a35e35b629683cd6799d73928b8c14e5aa562',
               start='07c91a7f991029ce081d5bb54ea9e254d8636bd095ab6977948ccc8690705979',
               closed='82600ca7d33b5feb5bebab9eaf8a144b51655fe659074de7b3638d687aa07e55')}
def gone(pid,tick):
    """True when the recorded process has ended. A later process with the same number has another start tick."""
    try:v=(Path('C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/g4/proc')/str(pid)/'stat').read_bytes().rsplit(b')',1)[1].split()
    except (FileNotFoundError,ProcessLookupError):return True
    return int(v[19])!=tick or v[0] in (b'Z',b'X')
def running(code):
    """Does any process of this account still run a program out of that folder? Relative program names are read against its own folder."""
    for p in Path('C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/g4/proc').iterdir():
        if not p.name.isdigit():continue
        try:
            if p.stat().st_uid!=os.getuid():continue
            args=[os.fsdecode(a) for a in (p/'cmdline').read_bytes().split(b'\0') if a]
            here=os.readlink(p/'cwd') if any(a.endswith(('.py','.sh')) and not a.startswith('/') for a in args) else '/'
        except (FileNotFoundError,ProcessLookupError,PermissionError):continue
        if any(os.path.join(here,a).startswith(str(code)+os.sep) for a in args):return True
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
    need(set(h)=={'phase','error','ns'} and h['phase']=='certificate_admission' and h['error']=='ValueError')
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
