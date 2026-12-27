"""PC draft. For the authenticated original 241 dispatcher only, no CLI.
Called on the accepted scheduling event in the dedicated WFO1307a01 tmux.
No polling, approval by file presence, alternative GPU or recovery path.
"""
from pathlib import Path
import base64, hashlib, json, os, re, socket, stat, subprocess as sp, time, types
HOME=Path('/home/thsxw')
RUN='WF-O-CL1307-a01'
LOG=HOME/RUN
ENTRY=HOME/(RUN+'.entry')
GRANT=HOME/(RUN+'.grant.json')
BOX=HOME/(RUN+'.server23')
MH='1b34aed14ec80fe887a1ed63cb9af2860e5c0913ed2cf07f66c6963004422b5f'
ZH='d45b068a096eca062ce6949648e81b89507bde926c360d2f54a176ecbd3246cf'
BH='d0bd87589b73318f366e9fdc0bfd9b89b7c687609fa14676290602c5a5018903'
DH='24f5000b24ed33d96f3979454e8d5b3552cc943f8da2dabd7aa54aa8193580a0'
RH='4bdb89a3d5d827891cf45808671c7eb4125512016592d4b8e139333c295b750b'
GPU='GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f'
OP='01a27483-73bf-7a93-9cc9-e91ebdeb2a23'
PINS=dict(owner='b24cf9247928eaad8b6341e24e3c1d9f8fec8171f1a439c47022777cbb0e65e5',
          request='ba82e97697462e4a6b6ec67d5a80c1189f63e4cf8095c46816e19954826839ec',
          claims='1412aca1fed041ae1fe40b8029863bcf222bec63a224334782c004237e92abb0',
          rule='0d5a15541a8bedce5739d30757863549fe503123f07791b5d398e7d02dc204be',
          rule_claims='b23601382495c2b6cf6492740991358c6b87d994a5060a88ae320f52b124dc4e')
OWNER23='68e35102bbe03686a1a1f65547908ad7f3c674613713f0a3be27f6d5cc38c3a0'
PRIORITY=('review','site_receipt','mtr06_release','priority_confirmation','pc_prerecord')
def need(x):
    if not x:raise RuntimeError('retain original number')
def sha(b):return hashlib.sha256(b).hexdigest()
def wire(x):return (json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False)+'\n').encode()
def digest(h):return type(h) is str and re.fullmatch('[0-9a-f]{64}',h) and len(set(h))>1
def ready():
    need(socket.gethostname()=='newslab-server-241' and os.getuid()==os.geteuid()==1000090)
    need(HOME.resolve(strict=True)==HOME and HOME.stat().st_uid==1000090 and stat.S_IMODE(HOME.stat().st_mode)==0o700)
    need(os.umask(0o077)==0o077)
def sync(p):
    fd=os.open(p,os.O_RDONLY|os.O_DIRECTORY|os.O_NOFOLLOW)
    try:os.fsync(fd)
    finally:os.close(fd)
def exact(p):
    s=p.lstat()
    need(p.resolve(strict=True)==p and stat.S_ISREG(s.st_mode) and s.st_uid==1000090 and
         stat.S_IMODE(s.st_mode)==0o600 and s.st_nlink==1)
    with os.fdopen(os.open(p,os.O_RDONLY|os.O_NOFOLLOW),'rb') as f:
        z=f.read()
        need(s.st_ino==os.fstat(f.fileno()).st_ino and len(z)==s.st_size)
        return z
def put(p,v):
    b=wire(v)
    with p.open('xb') as f:
        need(f.write(b)==len(b))
        f.flush()
        os.fsync(f.fileno())
    sync(p.parent)
    need(exact(p)==b)
    return sha(b)
def load_source(p,h):
    raw=exact(p)
    need(sha(raw)==h)
    m=types.ModuleType('_verified23')
    m.__file__=str(p)
    exec(compile(raw,str(p),'exec'),vars(m))
    return m
def no_device_users():
    def q(key):
        return sp.check_output(['/usr/bin/nvidia-smi','-i','0','--query-'+key,
            '--format=csv,noheader,nounits'],timeout=30,stderr=sp.DEVNULL).decode().strip()
    need(q('gpu=uuid')==GPU and q('compute-apps=pid')=='')
def held(root):
    need(root.parent==HOME and root.resolve(strict=True)==root)
    st=root.lstat()
    need(stat.S_ISDIR(st.st_mode) and st.st_uid==1000090 and stat.S_IMODE(st.st_mode)==0o700)
def prepare(root,auth):
    # auth belongs to the trusted operator, never instantiated from a supplied file.
    ready()
    held(root)
    need(auth.verify_origin(OP,RUN,OWNER23,PINS.copy(),sha(Path(__file__).read_bytes())) is True)
    need(auth.server_is_sole_issuer_and_pc_disabled(RUN) is True)
    need(os.environ.get('TMUX','').split(',')[0]=='/tmp/tmux-1000090/WFO1307a01')
    need(sp.check_output(['/usr/bin/tmux','-L','WFO1307a01','display-message','-p','-t',
                          os.environ['TMUX_PANE'],'#{session_name}']).strip()==RUN.encode())
    need(not any(os.path.lexists(p) for p in (ENTRY,GRANT,LOG,BOX,HOME/'WF_O_CL1306')))
    binder=load_source(root/'bind_pc.py',BH)
    verifier=load_source(root/'receipts.py',RH)
    z=exact(root/'WF_O_ENTRY.zip')
    dispatch=exact(root/'dispatch.sh')
    need(sha(z)==ZH and sha(dispatch)==DH and verifier.MH==MH and binder.MH==MH)
    # Same deployment and both original idle checks inside the already bound session.
    socket_check=b'test ! -e "/tmp/tmux-$(id -u)/WFO1307a01"\n'
    start=b'/usr/bin/tmux -L WFO1307a01 -f /dev/null new-session '
    need(dispatch.count(socket_check)==dispatch.count(start)==1)
    stage=dispatch.split(start)[0].replace(socket_check,b'')
    need(stage.count(b'@ZIP_BYTES@')==1 and stage.count(b'@GRANT_BYTES@')==1 and stage.count(b'@GRANT_SHA@')==1)
    # The original dispatcher verifies raw signed decisions, both MTR arms, 32/full
    # acceptance, HP order, resource bounds and fresh site receipt before returning.
    records=dict(auth.authenticated_scheduling_records(RUN,GPU))
    need(set(records)==set(PRIORITY) and all(type(v) is bytes and v for v in records.values()))
    q=json.loads(records['priority_confirmation'])
    g=dict(run=RUN,state='ACTIVE_ONCE',operator=OP,manifest=MH,gpu=GPU,priority=q['priority'],
           sequence=q,**PINS,**{k:sha(v) for k,v in records.items()})
    binder.verify_sequence(g,need)
    need(auth.validate_full_sequence(wire(g),dict(records)) is True)
    no_device_users()
    v=os.statvfs(HOME)
    need(v.f_bavail*v.f_frsize>=10*2**30 and v.f_favail>=18000)
    return g,stage,z,verifier,records
def issue_once(root,auth):
    g,stage,z,verifier,records=prepare(root,auth)
    raw=wire(g)
    gh=sha(raw)
    stage=stage.replace(b'@GRANT_SHA@',gh.encode()).replace(b'@GRANT_BYTES@',base64.b64encode(raw)).replace(b'@ZIP_BYTES@',base64.b64encode(z))
    env=dict(HOME=str(HOME),PATH='/usr/bin:/bin',LC_ALL='C.UTF-8',TMUX=os.environ['TMUX'],
             TMUX_PANE=os.environ['TMUX_PANE'],CUDA_VISIBLE_DEVICES='')
    need(auth.claim_single_slot(RUN,gh,dict(records)) is True)
    BOX.mkdir(mode=0o700)
    sync(HOME)
    held(BOX)
    try:
        put(BOX/'intent.json',dict(at=time.time_ns(),grant=gh,scope=g,package=ZH,stage=sha(stage),pid=os.getpid(),
            record_origin='server',compatibility_field='pc_prerecord',binder=BH,dispatch=DH))
        need(auth.slot_still_valid(RUN,gh) is True)
        stage_rc=sp.run(['/bin/bash','--noprofile','--norc','-s'],input=stage,env=env,cwd=HOME,
                        stdout=sp.DEVNULL,stderr=sp.DEVNULL).returncode
        put(BOX/'stage.json',dict(rc=stage_rc,at=time.time_ns(),grant=gh))
        need(stage_rc==0 and exact(GRANT)==raw and sha(exact(ENTRY/'FILES.json'))==MH)
        no_device_users()
        need(auth.slot_still_valid(RUN,gh) is True)
        cmd=['/bin/bash','--noprofile','--norc',str(ENTRY/'outer.sh'),MH,gh]
        done=wait_shell(BOX,cmd,env,HOME,gh)
        result=collect(g,gh,verifier,done)
        pin=put(BOX/'received.json',result)
        need(auth.commit_receipt_and_handover(RUN,pin) is True)
        return pin
    except BaseException:
        put(BOX/'HOLD.json',dict(at=time.time_ns(),grant=gh))
        raise
def wait_shell(box,cmd,env,cwd,gh):
    # True shell wait separate from the child's exit recorded by outer.sh.
    data=box/'raw.log'
    with data.open('xb') as f:
        p=sp.Popen(cmd,env=env,cwd=cwd,stdin=sp.DEVNULL,stdout=f,stderr=sp.DEVNULL,close_fds=True)
        rc=p.wait()
        os.fsync(f.fileno())
    shell=put(box/'shell.json',dict(pid=p.pid,rc=rc,at=time.time_ns(),argv=sha(wire(cmd)),grant=gh))
    log=exact(data)
    lines=log.splitlines()
    exits=[l for l in lines if l.startswith(b'RAW_OUTER_EXIT ')]
    need(len(exits)==1 and exits[0].split()[1]==b'0' and rc==0)
    if box==BOX:
        starts=[l for l in lines if l.startswith(b'OUTER_START ')]
        need(len(starts)==1 and int(starts[0].split()[-1])==p.pid)
        need(lines[-1]==exits[0] and len([l for l in lines if l.startswith(b'RAW ')])==6)
    return dict(shell_wait=shell,shell_rc=rc,outer_wait=sha(log),outer_rc=0)
def collect(g,gh,verifier,wait):
    held(LOG)
    names={'intent','complete'}|{'%02d_%s'%(i,k) for i in range(6) for k in ('start','pid','claim','commit','raw','exit')}
    need({p.name for p in LOG.iterdir()}=={n+'.json' for n in names})
    data={n:exact(LOG/(n+'.json')) for n in names}
    data['grant']=exact(GRANT)
    need(data['grant']==wire(g) and sha(data['grant'])==gh)
    pid=json.loads(data['intent'])['pid']
    log=exact(BOX/'raw.log')
    need(sha(log)==wait['outer_wait'])
    need([line[6:] for line in log.splitlines() if line.startswith(b'START ')]==[data['intent'].rstrip(b'\n')])
    need([line[4:] for line in log.splitlines() if line.startswith(b'RAW ')]==
         [data['%02d_raw'%i].rstrip(b'\n') for i in range(6)])
    class Evidence:
        def original_o_receipts(self,r,x,m,h):
            return (r,m,h)==(RUN,MH,PINS['rule']) and x is data
        def verify_original_release_and_priority(self,x):
            return x==g and sha(wire(x))==gh
        def waited_shell_and_outer(self,r,p,h,outer,shell):
            return (r,p,h,outer,shell)==(RUN,pid,gh,wait['outer_rc'],wait['shell_rc']) and wait['outer_wait']!=wait['shell_wait']
    z=verifier.accepted(Evidence(),data,exact(ENTRY/'F.json'),exact(ENTRY/'FILES.json'))
    need(len(z)==3 and sum(v.order['tally']['actions'] for v in z.values())==445404)
    return dict(o_wait=dict(wait,run=RUN,pid=pid,grant=gh),o_pins={k:sha(v) for k,v in data.items()},
                o_priority={k:g[k] for k in PRIORITY},at=time.time_ns(),downstream_release=False)
