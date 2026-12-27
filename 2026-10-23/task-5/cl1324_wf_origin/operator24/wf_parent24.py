"""WF-O only. Retain one instance inside the real persistent 241 operator.
No command parser, scheduled wake, watched inbox, decision maker or retry.
Called by the authenticated __main__ in the dedicated original tmux."""
import hashlib,json,os,resource,socket,stat,subprocess,sys,threading,time,types
from pathlib import Path
HOME=Path('/home/thsxw')
ROOT=HOME/'WF_CL1324'
STATE=ROOT/'state'
RUN='WF-O-CL1307-a01'
BOX=HOME/(RUN+'.server23')
OP='01a27483-73bf-7a93-9cc9-e91ebdeb2a23'
COORD='01a279ce-2ada-7b43-a86a-dfd5b1985e6f'
EVENT='a5b34407abb5645df633c70458101667fb0ba4777b92e644620a2bda966ce54b'
OFF='cb79ea61a8992450516029dbb4a0a6e56de596f2575812879d4b742a41e53d49'
MAN='ada8ae62927a476b2893e9330c3920c449c2e9fe515e4c707ada18cf4e240976'
PREP='2956760debc5e922077720e9fe27b5f38a349116714d41b2c5051601cc25b7e0'
OWNER='d122b2bd59ac0bd005e3386bb8018a6f473dfa9786bf3196c0da6e73718230dd'
GPU='GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f'
PY='/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'
EXE='181f1035a41fb4dcfe6b56fd0fc7bbe3bd80eb361b55a1d54ad44bcb36c508c8'
PROOFS=frozenset(('review pc_off slot custody peaks runtime operator isolation order code independent '
                  'restricted_output site F_readback C_readback F_exit C_exit full_accept accept32 release').split())

def need(ok):
    if not ok:raise RuntimeError('WF-O preserve number')

def sha(b):
    need(type(b) is bytes)
    return hashlib.sha256(b).hexdigest()

def read(p,pin):
    st=p.lstat()
    need(p.resolve(strict=True)==p and stat.S_ISREG(st.st_mode) and st.st_nlink==1 and
         st.st_uid==1000090 and stat.S_IMODE(st.st_mode)==0o600)
    with os.fdopen(os.open(p,os.O_RDONLY|os.O_NOFOLLOW),'rb') as f:
        need(os.fstat(f.fileno())==st)
        raw=f.read()
        after=os.fstat(f.fileno())
        need(after.st_ctime_ns==st.st_ctime_ns and len(raw)==st.st_size and sha(raw)==pin)
    return raw

def private(p):
    a=p.lstat()
    need(p.resolve(strict=True)==p and stat.S_ISDIR(a.st_mode) and
         a.st_uid==1000090 and stat.S_IMODE(a.st_mode)==0o700)

def vacant(*paths):
    need(all(not os.path.lexists(p) for p in paths))

def identity(handler_sha):
    need(socket.gethostname()=='newslab-server-241' and os.getuid()==os.geteuid()==1000090)
    need(sys.flags.isolated and sys.dont_write_bytecode and not sys.flags.optimize and os.nice(0)==0)
    need(sys.executable==PY and sha(Path(PY).read_bytes())==EXE and sys.version_info[:3]==(3,10,22))
    need(os.environ.get('CUDA_VISIBLE_DEVICES')=='' and not any(os.getenv(k) for k in
         ('LD_PRELOAD','LD_LIBRARY_PATH','PYTHONPATH')))
    need(os.environ['TMUX'].split(',')[0]=='/tmp/tmux-1000090/WFO1307a01')
    pane=os.environ['TMUX_PANE']
    session=subprocess.check_output(['/usr/bin/tmux','-L','WFO1307a01','display-message',
        '-p','-t',pane,'#{session_name}'],stdin=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,timeout=30).strip()
    need(session==RUN.encode('ascii'))
    for p in (HOME,ROOT,STATE,ROOT/'wf24'):private(p)
    main=Path(sys.modules['__main__'].__file__)
    need(main.is_absolute() and main==Path(sys.argv[0]) and main.is_relative_to(HOME)
         and not main.is_relative_to(ROOT) and not main.is_relative_to(HOME/'WF-MAIN-CL1313-a01.entry'))
    read(main,handler_sha)
    need(not any(x.split('.')[0] in {'wf24','wf16'} for x in sys.modules))
    m=json.loads(read(ROOT/'MANIFEST.json',MAN))
    p=json.loads(read(STATE/'prepared.json',PREP))
    need(p['issued'] is False and p['manifest']==MAN and
         p['archive']=='c9b97dd929ab313ab34c406223707b34e62cc27a6952a629240891a3270b6353')
    need(p['site']['runtime']['boot']==Path('/proc/sys/kernel/random/boot_id').read_text().strip())
    need(p['site']['runtime']['exe']==EXE and p['site']['gpu']['info'][1]==GPU)
    for k,h in m.items():read(ROOT/k,h)
    vacant(STATE/'O.HOLD',STATE/'O.event',STATE/'O.handover.json',HOME/'WF_O_CL1306',
           *(HOME/(RUN+x) for x in ('','.issue23','.occupied24','.server23','.entry','.grant.json')))
    return os.getpid(),str(main),pane

def adjudication(reg,pin,raw,proofs):
    need(type(proofs) is dict and sha(raw)==pin)
    d=json.loads(raw)
    need((json.dumps(d,sort_keys=True,separators=(',',':'),allow_nan=False)+'\n').encode()==raw)
    need(d['registration']==reg and d['manifest']==MAN and d['prepared']==PREP)
    need(d['run']==RUN and d['owner']==OWNER and d['op']==OP and d['gpu']==GPU)
    need(d['priority'] in ('WF_O_FIRST','CLEARED_GAP','AFTER_HP07'))
    keys=PROOFS|({'hp_finished','hp_release'} if d['priority']=='AFTER_HP07' else set())
    need(set(proofs)==keys and all(type(x) is bytes and x for x in proofs.values()))
    need(d['proofs']=={k:sha(v) for k,v in proofs.items()} and d['proofs']['pc_off']==OFF)
    need(d['issuer']=='server-241' and d['exclusive'] is True and d['pc_disabled'] is True)
    need(d['decision']=='APPROVED_ONCE' and d['downstream_release'] is False)
    now=time.time_ns()
    duration=d['budget']['seconds']
    need(type(duration) is int and duration>0 and d['from_ns']<=now and now+duration*10**9<d['until_ns'])
    return d

def reconcile(reg,pin,d,result):
    need(set(result)=={'received','handover'})
    for p in (BOX,STATE/'O.event',HOME/(RUN+'.issue23')):private(p)
    vacant(BOX/'HOLD.json',STATE/'O.HOLD')
    read(STATE/'O.registration.json',reg)
    read(STATE/'O.event'/'authority.json',pin)
    h=json.loads(read(STATE/'O.handover.json',result['handover']))
    r=json.loads(read(BOX/'received.json',result['received']))
    need(h['authority']==pin and h['received']==result['received'] and h['priority']==d['priority'])
    need(h['order']==d['proofs']['order'] and h['gpu']['info'][1]==GPU and h['gpu']['apps']==[])
    need(h['downstream_release'] is False and r['downstream_release'] is False)
    lock=json.loads(read(HOME/(RUN+'.occupied24'),h['lock']))
    w=r['o_wait']
    need(lock['slot']==d['proofs']['slot'] and lock['authority']==pin and lock['gpu']==GPU)
    need(w['run']==RUN and w['grant']==lock['grant']==r['o_pins']['grant'] and len(r['o_pins'])==39)
    read(HOME/(RUN+'.issue23')/'ACTIVE.json',lock['pre'])
    need(r['o_priority']['pc_prerecord']==lock['pre'] and r['o_priority']['mtr06_release']==d['proofs']['release'])
    shell=json.loads(read(BOX/'shell.json',w['shell_wait']))
    raw=read(BOX/'raw.log',w['outer_wait']).splitlines()
    need(shell['grant']==w['grant'] and shell['rc']==w['shell_rc']==w['outer_rc']==0)
    need(raw[-1].split()[:2]==[b'RAW_OUTER_EXIT',b'0'] and sum(x.startswith(b'RAW ') for x in raw)==6)
    need(d['from_ns']<=lock['at']<=shell['at']<=r['at']<=h['at']<d['until_ns'])
    return dict(result)

class OriginalO:
    """Registrar gets the registration pin, then delivers one authenticated event
    to this same object. No reconstruction after process loss."""
    def __init__(self,approved_main_sha,event_source):
        os.umask(0o077)
        resource.setrlimit(resource.RLIMIT_CORE,(0,0))
        self.guard=threading.Lock()
        self.gate='HOLD'
        self.main=approved_main_sha
        self.who=identity(self.main)
        vacant(STATE/'O.registration.json')
        need(sha(event_source)==EVENT)
        m=types.ModuleType('_wf_coordinator241')
        exec(compile(event_source,'event241.py','exec',dont_inherit=True),vars(m))
        need((m.MAN,m.PREP,m.OFF,m.COORD)==(MAN,PREP,OFF,COORD))
        self.coord=m
        self.registration=m.register('O',self.main)
        record=json.loads(read(STATE/'O.registration.json',self.registration))
        need((record['role'],record['pid'],record['handler'],record['handler_sha'])==
             ('O',self.who[0],self.who[1],self.main))
        self.gate='REGISTERED'

    def on_release(self,registration,decision_pin,decision,originals):
        need(self.guard.acquire(blocking=False))
        need(self.gate=='REGISTERED')
        self.gate='HOLD'
        need(registration==self.registration and identity(self.main)==self.who)
        read(STATE/'O.registration.json',registration)
        need(type(originals) is dict)
        records=originals.copy()
        d=adjudication(registration,decision_pin,decision,records)
        result=self.coord.wayformer('O',registration,decision_pin,decision,records)
        verified=reconcile(registration,decision_pin,d,result)
        self.gate='RECEIVED'
        return verified

def persist(approved_main_sha,coordinator_bytes):
    """One in-process continuation per authorized operator process.
    First yield is physical registration only. The original scheduler keeps
    this continuation and its own lease, then sends its one adjudication.
    Normal completion returns the two observed pins in StopIteration.value.
    Propagate even an unexpected StopIteration from the underlying operations
    as failure. Never translate a missing return into a handover."""
    holder=OriginalO(approved_main_sha,coordinator_bytes)
    packet=yield holder.registration
    need(type(packet) is tuple and len(packet)==4)
    return holder.on_release(*packet)
