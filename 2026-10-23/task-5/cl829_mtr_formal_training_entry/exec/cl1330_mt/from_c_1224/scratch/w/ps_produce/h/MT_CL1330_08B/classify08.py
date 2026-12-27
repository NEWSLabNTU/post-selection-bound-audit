"""08B step 0. Where did MT139-CL1311-08-a01 stop? Administrative files only, no write, standard library only.
Used twice: alone on stdin of /usr/bin/python3 -IBS - before any ticket, and inside the ticketed run.
Rows are those of REQUEST_08B section 3. Only RESOURCE_MARGIN may continue; every other row goes back to the mainline.
From parent.log nothing leaves but file name, line, function and exception type.
"""
import os,sys,stat,socket,json,hashlib,re
from pathlib import Path
HOME=Path('C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/ps_produce/h')
PROC=Path('C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/ps_produce/proc')
UID=1000090
RUN='MT139-CL1311-08-a01'
TOP=HOME/RUN
CODE=TOP/'code'
PRIOR=HOME/'MT139-CL1311-07-a01'
BASE=HOME/(PRIOR.name+'.CL1330_08')
START='8adacdd7acceb678a2cce106321552ab38ef88101e8dd877fb8fa3d22275d364'
PACKAGE='ca69dbc921f3f7a2e004a6e40ad893b125542d0b9c2cd0037758f0b602f3ba0d'
PARENT,PARENT_TICK=83612,1141562446
WORKER,WORKER_TICK=76028,1142361740
STAGES=tuple(r+'_'+p for r in ('formal','certificate') for p in ('produce','original_readback'))
# Every folder whose common stop mark stops the original line. The second list may carry no stop mark at all.
COMMON=(TOP,PRIOR,BASE,BASE/'reserved',BASE/'journal',HOME/(PRIOR.name+'.CL1330'),HOME/(PRIOR.name+'.CL1330_07B'),
        HOME/'MT_CL1330_07B',HOME/(PRIOR.name+'.CL1324'),HOME/(PRIOR.name+'.CL1324')/'reserved')
CLEAN=(BASE,BASE/'reserved',BASE/'journal',HOME/(PRIOR.name+'.CL1330_07B'),HOME/'MT_CL1330_07B',HOME/(PRIOR.name+'.CL1324'))
TITLE='Traceback (most recent call last):'
FRAMES=(('caller.py',14,'<module>'),('control.py',106,'request'),('site139.py',129,'gpu_idle'),
        ('site139.py',117,'assess30'),('pair139.py',16,'need'))
ERROR='ValueError: 139 pair mismatch'
def need(ok):
    if not ok:raise ValueError('08B classification')
def sha(b):return hashlib.sha256(b).hexdigest()
def enc(x):return (json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False)+'\n').encode()
HOLD=enc(dict(category='ValueError',parent=PARENT))
def stamp(s):return s.st_dev,s.st_ino,s.st_uid,s.st_mode,s.st_nlink,s.st_size,s.st_mtime_ns,s.st_ctime_ns
def read(p,pin=None):
    """One regular file of this account, not a link, unchanged while it is read."""
    need(p.resolve(strict=True)==p)
    s=p.lstat()
    need(stat.S_ISREG(s.st_mode) and s.st_uid==UID and s.st_nlink==1 and not s.st_mode&0o022)
    with os.fdopen(os.open(p,os.O_RDONLY|os.O_NOFOLLOW|os.O_NONBLOCK),'rb') as f:
        need(stamp(os.fstat(f.fileno()))==stamp(s))
        b=f.read()
        need(len(b)==s.st_size and stamp(os.fstat(f.fileno()))==stamp(s))
    need(stamp(p.lstat())==stamp(s) and (pin is None or sha(b)==pin))
    return b
def has(p):return os.path.lexists(p)
def plain(p):
    """The conditions of read(), without opening the file."""
    s=p.lstat()
    return stat.S_ISREG(s.st_mode) and s.st_uid==UID and s.st_nlink==1 and not s.st_mode&0o022 and p.resolve(strict=True)==p
def unfit():
    """08B has one start. Anything it would refuse to open, or that changed after the stop, is named before that start is used."""
    paths=json.loads(read(TOP/'START.json',START))['site']['plan']['paths'];audit=Path(paths['audit'])
    files=[TOP/n for n in ('release.json','START.json','formal.json','certificate.json')]+[BASE/'reserved/issue08.once',BASE/'reserved/received',audit/'comparison.json',audit/'census08.json']
    files+=[TOP/(s+'.'+e) for s in STAGES for e in ('exit','pid','task','done','log')]
    files+=[Path(paths[k])/r/n for k,r in (('hot','formal'),('cold','certificate')) for n in ('RUN_IDENTITY.json','HEADER.json','LEDGER.jsonl','READBACK.json','RUNTIME_END.json')]
    limit=(TOP/'HOLD').lstat().st_ctime_ns
    bad=[p.name for p in files if not has(p) or not plain(p) or p.lstat().st_ctime_ns>limit]
    each=list(os.scandir(audit/'diagnostics'));n=json.loads(read(TOP/'certificate.json'))['counts'][0]
    if len(each)!=n:bad.append('diagnostics %d'%len(each))
    for e in each:
        s=e.stat(follow_symlinks=False)
        if not (stat.S_ISREG(s.st_mode) and s.st_uid==UID and s.st_nlink==1 and not s.st_mode&0o022 and s.st_ctime_ns<=limit):bad.append(e.name)
    return bad[:5]
def gone(pid,tick):
    """True when the recorded process has ended. A later process with the same number has another start tick."""
    try:raw=(PROC/str(pid)/'stat').read_bytes()
    except (FileNotFoundError,ProcessLookupError):return True
    v=raw.rsplit(b')',1)[1].split()
    return int(v[19])!=tick or v[0] in (b'Z',b'X')
def package():
    """Digests of the deployed programs; the four that can appear in the stack are read against them."""
    pins={n:h for h,n in (l.split('  ') for l in read(CODE/'PACKAGE.sha256',PACKAGE).decode().splitlines())}
    return pins,{n:read(CODE/n,pins[n]).decode().splitlines() for n in sorted({f[0] for f in FRAMES})}
def expected(source,main):
    """The launcher starts code/caller.py by its relative name; the interpreter may show it that way or in full."""
    return TITLE+'\n'+''.join(f'  File "{main if n=="caller.py" else CODE/n}", line {l}, in {f}\n    {source[n][l-1].strip()}\n' for n,l,f in FRAMES)+ERROR+'\n'
def stack(text):
    """Frames and exception type of the only stack in the log, or None when it is not one complete stack."""
    lines=text.split('\n')
    if lines.count(TITLE)!=1 or lines[-1]!='':return None
    frames=[];kind=None
    for line in lines[lines.index(TITLE)+1:-1]:
        m=re.fullmatch(r'  File "([^"]+)", line ([0-9]+), in (.+)',line)
        if m:
            if kind:return None
            frames.append([Path(m[1]).name,int(m[2]),m[3]])
        elif not line.startswith('    '):
            m=re.match(r'([A-Za-z_][A-Za-z_0-9.]*)(?::|$)',line)
            if kind or not m:return None
            kind=m[1].rsplit('.',1)[-1]
    return (frames[-12:],kind) if frames and kind else None
def classify():
    need(socket.gethostname()=='newslab-server139' and os.getuid()==os.geteuid()==UID)
    need(HOME.resolve(strict=True)==HOME and TOP.resolve(strict=True)==TOP)
    z=dict(run=RUN,row='UNCLEAR',why=None,exit_sha=None,hold_sha=None,log_sha=None,stages=None,frames=None,error=None)
    def row(name,why):return dict(z,row=name,why=why)
    if any(has(d/'COMMON_STOP') for d in COMMON):return row('UNCLEAR','common_stop')
    if any(has(d/'HOLD') for d in CLEAN):return row('UNCLEAR','other_hold')
    if not has(TOP/'EXIT'):return row('UNCLEAR','no_exit')
    ended=read(TOP/'EXIT');z['exit_sha']=sha(ended)
    if ended==b'0\n' and has(TOP/'CLOSED.json'):return row('CLOSED','original_flow_applies')
    if has(TOP/'CLOSED.json'):return row('UNCLEAR','closed_but_exit_not_zero')
    if ended!=b'1\n':return row('UNCLEAR','other_exit')
    if not (gone(PARENT,PARENT_TICK) and gone(WORKER,WORKER_TICK)):return row('UNCLEAR','process_alive')
    read(TOP/'START.json',START)
    pins,source=package()
    rc={}
    for name in STAGES:
        rc[name]=None
        if has(TOP/(name+'.exit')):
            e=json.loads(read(TOP/(name+'.exit')))
            need(e['stage']==name and type(e['rc']) is int)
            rc[name]=e['rc']
    z['stages']=rc
    if not has(TOP/'HOLD'):return row('UNCLEAR','no_hold')
    mark=read(TOP/'HOLD');z['hold_sha']=sha(mark)
    log=read(TOP/'parent.log');z['log_sha']=sha(log)
    text=log.decode('utf-8','replace')
    found=stack(text)
    if found:z['frames'],z['error']=found
    if any(v!=0 for v in rc.values()):return row('STAGE','production_or_readback')
    if mark!=HOLD:return row('UNCLEAR','other_hold_mark')
    if not found:return row('UNCLEAR','incomplete_stack')
    at=[f for f in z['frames'] if f[0]=='control.py' and f[2]=='request']
    if len(at)!=1:return row('UNCLEAR','no_control_line')
    if at[0][1]!=FRAMES[1][1]:return row('EARLIER' if 97<=at[0][1]<=105 else 'UNCLEAR','control_line')
    if text[text.index(TITLE):] not in [expected(source,m) for m in (CODE/'caller.py','code/caller.py')]:return row('CARD_OTHER','not_the_margin_line')
    # The same line stops a resource ticket that has run out; that is not the approved row.
    if (TOP/'HOLD').lstat().st_mtime_ns>=json.loads(read(BASE/'reserved/received'))['resource']['schedule']['expires_ns']:return row('CARD_OTHER','resource_ticket_expired')
    bad=unfit()
    if bad:return row('UNCLEAR','files '+' '.join(bad))
    return row('RESOURCE_MARGIN','last_check_only')
if __name__=='__main__':
    try:out=enc(classify())
    except BaseException as e:
        print('STOP',type(e).__name__);sys.exit(1)
    sys.stdout.write(out.decode())
