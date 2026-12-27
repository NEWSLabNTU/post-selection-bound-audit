"""CL1326. Synchronous O branch in the authenticated registrar's existing 241 tmux.
Physical registration is inherited once under the common issuer lock. No connection
to the legacy socket, no 06 status substitution, no CLI and no downstream call.
"""
import fcntl,hashlib,json,os,stat,sys,time,threading,types,zipfile,io
from pathlib import Path
import contract26 as c
from contract26 import need,sha,wire,OP,COORD,GPU,RUN,REG,READY,MAN,PREP

HOME=Path('/home/thsxw')
ROOT=HOME/'WF_COORD27R'
BASE=HOME/'WF_CL1324'
STATE=BASE/'state'
LINK=HOME/'WF_O_LINK24'
OLD='97734880ad04bb5ae60c679af2c38fd23ce7f8ccff2126d015d970a84485b150'
SEND='c9de0997c4563aeeb50d5fe2959d5e6545069cc1dbf6f56458b0e8881acf281d'
NAMES=set('contract26.py registrar.py bridge26.py FILES.json server26.py event26.py WF_O_ENTRY.zip dispatch.sh receipts.py bind_pc.py'.split())
LOCK=HOME/(RUN+'.occupied24')
ONCE=threading.Lock()

def load(name,path,pin):
    st=path.lstat()
    need(path.resolve(strict=True)==path and st.st_uid==1000090 and st.st_nlink==1)
    need(stat.S_ISREG(st.st_mode) and stat.S_IMODE(st.st_mode)==0o600)
    raw=path.read_bytes()
    need(sha(raw)==pin and path.lstat().st_ctime_ns==st.st_ctime_ns and name not in sys.modules)
    obj=types.ModuleType(name)
    obj.__file__=str(path)
    obj.__package__=name.rpartition('.')[0]
    sys.modules[name]=obj
    exec(compile(raw,str(path),'exec',dont_inherit=True),vars(obj))
    return obj

def check_layout(m,pin):
    st=ROOT.lstat()
    need(ROOT.resolve(strict=True)==ROOT and st.st_uid==m.UID and stat.S_ISDIR(st.st_mode)
         and stat.S_IMODE(st.st_mode)==0o700)
    pins=m.parse(m.exact(ROOT/'LAYOUT.json',pin))
    need(set(pins)==NAMES)
    for n,h in pins.items():m.exact(ROOT/n,h)
    return pins

def coordinator26(m):
    # Same server and pane checks as send24.pane(False), distinct target only.
    path,server,_=os.environ['TMUX'].split(',')
    need(path=='/tmp/tmux-1000090/WFO1307a01' and server=='503573')
    target=RUN+'-coord27'
    def display(ref):
        return m.subprocess.check_output(['/usr/bin/tmux','-N','-L','WFO1307a01','display-message','-p','-t',ref,
            '#{session_name}|#{pane_pid}|#{pane_dead}|#{window_panes}|#{session_windows}|#{pid}|#{pane_id}|#{pane_dead_status}'],
            env={'HOME':str(HOME),'PATH':'/usr/bin:/bin','LC_ALL':'C'},stdin=m.subprocess.DEVNULL,
            stderr=m.subprocess.DEVNULL,timeout=15).decode('ascii').strip().split('|')
    prior=display('%1')
    need(prior==[RUN+'-coord','2548266','1','1','1',server,'%1','47'])
    m.exact(HOME/'WF_COORD26'/'LAYOUT.json','5a9f9fa9ef1a27560c9ae33d6f918a7b16fe50c87a9cc8c26f476d61ae8d5a52')
    m.exact(HOME/'WF_COORD26'/'event26.json','92453f08dee4628d7925d8dd6d8ce1fec1b339fc072de179b8ca692ec060823c')
    second=display('%2')
    # Historical tmux status unavailable. Require identity and death, never infer rc.
    need(second[:7]==[RUN+'-coord26','2979329','1','1','1',server,'%2'])
    m.exact(HOME/'WF_COORD26B'/'LAYOUT.json','4a7d8fd3e4a525b43651666ad7b43a337ed1a456d9aa9adcf3796592793d64dc')
    m.exact(HOME/'WF_COORD26B'/'event26.json','1c53cb79aba20298caf20d8595e144e7d0e8f6d98cdb6dd8cc2b5ee093144e65')
    # Parent must already have established the permitted cause of C2's exit.
    # No authority from time alone. Corroborate physical pane and original pins.
    prior_c=display('%3')
    need(prior_c[:7]==[RUN+'-coord26c','3289404','1','1','1',server,'%3'])
    need(prior_c[7]=='47' and not os.path.lexists('/proc/3289404'))
    m.exact(HOME/'WF_COORD26C'/'LAYOUT.json','4de6718b484deb0579b22f6aa2b05002d1ef049d30a4e264b76fcf1e583c634d')
    m.exact(HOME/'WF_COORD26C'/'event26.json','24b1c2cd41f3004003ef15553f788e7b6903a36a797cd0a3a94e80dd8096ff6c')
    row=display(target+':')
    need(row[0]==target and row[2:6]==['0','1','1',server])
    need(row[6]==os.environ['TMUX_PANE'] and row[6] not in ('%0','%1','%2','%3'))
    return int(row[1])

def identity(m):
    m.harden()
    pid=os.getpid()
    need(coordinator26(m)==pid)
    proc=Path('/proc/self')
    argv=(proc/'cmdline').read_bytes()
    need(argv==b''.join(x.encode()+b'\0' for x in (m.PY,'-I','-B',str(ROOT/'registrar.py'))))
    need((proc/'exe').samefile(m.PY) and proc.stat().st_uid==m.UID)
    return dict(pid=pid,tick=int((proc/'stat').read_bytes().rsplit(b')',1)[1].split()[19]),
                boot=m.BOOT,argv=sha(argv))

def waiting(m):
    legacy=m.check_code(OLD)
    a=m.parse(m.exact(m.STATE/'READY',READY))
    need(a['registration']==REG and a['role']==OP and a['run']==RUN)
    who=a['physical']
    need(who['pid']==503574 and who['tick']==14415758 and who['server']=='503573')
    need(m.physical(503574,True,OLD)==who)
    m.check_reg(REG,who,legacy['wf_main.py'])
    sock=(m.STATE/'release.sock').lstat()
    need(stat.S_ISSOCK(sock.st_mode) and sock.st_uid==m.UID and sock.st_mode&0o077==0)
    return who

def untouched(m,t):
    t.o_unused()
    t.cpu_unused()
    # Repeat the same HP check after a potentially long wait and under the original lock.
    hp=HOME/'cl131/cl1005_multiobj/heldout'
    t.vacant([hp/('HP07-a01'+ext) for ext in ('.coord','.code','.slot24')]+[hp/'pair1303/HP07-a01'])
    t.vacant([STATE/x for x in ('O.event','O.HOLD','O.handover.json')])
    t.vacant([m.STATE/x for x in (
        'REGISTRAR25 SCHEDULE25 BRIDGE25 BRIDGE25_HOLD RETURN25 COORD_INTENT COORD_HOLD '
        'WF_HOLD COMMITMENT DELIVERY WF_RETURN COORD_RETURN COORD_WAIT COORD_SIGNED '
        'COORD_ALLOCATION COORD_ENDORSED COORD_SETTLED').split()])

def prepare_modules(m,pins):
    # Verify every original admin source before loading site24. No reader import.
    old=m.parse(m.exact(BASE/'MANIFEST.json',MAN))
    for k,h in old.items():m.exact(BASE/k,h)
    need(not any(k.split('.')[0] in ('wf24','wf16','_op26') for k in sys.modules))
    sys.path.insert(0,str(BASE))
    try:
        from wf24 import site24 as t,issuer24 as issuer
    finally:sys.path.pop(0)
    need(issuer.integrity(MAN)==old and t.verify_tree()==t.c.CODE)
    prepared=m.parse(m.exact(STATE/'prepared.json',PREP))
    need(prepared['manifest']==MAN and prepared['issued'] is False)
    need(prepared['site']['runtime']==t.runtime() and prepared['site']['tree']==t.c.CODE)
    pkg=types.ModuleType('_op26')
    pkg.__path__=[]
    sys.modules['_op26']=pkg
    s=load('_op26.server26',ROOT/'server26.py',pins['server26.py'])
    e=load('_op26.event26',ROOT/'event26.py',pins['event26.py'])
    need(s.MH==pins['FILES.json'] and s.ZH==pins['WF_O_ENTRY.zip'] and s.DH==pins['dispatch.sh'])
    need(s.BH==pins['bind_pc.py'] and s.RH==pins['receipts.py'] and s.OP==OP and s.GPU==GPU)
    with zipfile.ZipFile(io.BytesIO(m.exact(ROOT/'WF_O_ENTRY.zip',s.ZH))) as z:
        mb=m.exact(ROOT/'FILES.json',s.MH)
        need(z.read('FILES.json')==mb)
        members=json.loads(mb)
        need(len(members)==18 and len(z.namelist())==19 and set(z.namelist())==set(members)|{'FILES.json'})
        for name,h in members.items():need(sha(z.read(name))==h)
    return t,issuer,s,e

def check_time(d,seconds=0):
    now=time.time_ns()
    need(d['from_ns']<=now and now+seconds*10**9<d['until_ns'])

def get_gpu(t,ended=()):
    g=t.gpu(False)
    rows=[tuple(map(int,line.split(','))) for line in g['apps']]
    need(all(len(r)==2 and r[0]>0 and r[1]>=0 for r in rows))
    need(not set(ended).intersection(r[0] for r in rows))
    return g

def verify_waits(m,s,grant,wait):
    # True shell wait hash, terminal log bytes and the ordered six raw waits.
    h=sha(wire(grant))
    shell=m.parse(m.exact(s.BOX/'shell.json',wait['shell_wait']))
    lines=m.exact(s.BOX/'raw.log',wait['outer_wait']).splitlines()
    need(shell['grant']==h==wait['grant'] and shell['rc']==wait['shell_rc']==wait['outer_rc']==0)
    need(shell['argv']==sha(wire(['/bin/bash','--noprofile','--norc',str(s.ENTRY/'outer.sh'),s.MH,h])))
    starts=[x for x in lines if x.startswith(b'OUTER_START ')]
    need(len(starts)==1 and int(starts[0].split()[-1])==shell['pid'])
    need([x for x in lines if x.startswith(b'RAW_OUTER_EXIT ')]==[lines[-1]])
    need(lines[-1].split()[:2]==[b'RAW_OUTER_EXIT',b'0'])
    raw=[x[4:] for x in lines if x.startswith(b'RAW ')]
    need(len(raw)==6)
    pids={shell['pid'],wait['pid']}
    need(len(pids)==2)
    for i,line in enumerate(raw):
        row=m.parse(line+b'\n')
        need((row['step'],row['seed'],row['job'],row['rc'])==
             (i,20261006+i//2,('ORDER','REREAD')[i%2],0))
        need(type(row['pid']) is int and row['pid']>1 and row['pid'] not in pids)
        pids.add(row['pid'])
    return pids,shell

def verify_result(m,s,r,gh):
    pins=r['o_pins']
    need(r['downstream_release'] is False and len(pins)==39 and pins['grant']==gh)
    data={n:m.exact(s.GRANT if n=='grant' else s.LOG/(n+'.json'),v) for n,v in pins.items()
          if n=='grant' or n in ('intent','complete') or n in
          {'%02d_%s'%(i,k) for i in range(6) for k in ('start','pid','claim','commit','raw','exit')}}
    need(len(data)==39)
    grant=m.parse(data['grant'])
    need(r['o_priority']=={k:grant[k] for k in s.PRIORITY})
    need(grant['shared']==c.OWNER and grant['priority']=='SHARED_O')
    need(m.parse(data['intent'])['pid']==r['o_wait']['pid'])
    pids,shell=verify_waits(m,s,grant,r['o_wait'])
    summary=[]
    for i in range(6):
        def rec(k):return m.parse(data['%02d_%s'%(i,k)])
        raw,commit,ex=rec('raw'),rec('commit'),rec('exit')
        need(raw['pid'] in pids and ex==dict(raw,commit=pins['%02d_commit'%i]))
        need(commit['pid']==raw['pid'] and commit['seed']==20261006+i//2)
        need(commit['tally']['windows']==5858 and commit['tally']['actions']==148468)
        if i%2==0:
            prev=commit
            need(prev['gpu_proof']['own_pid']==raw['pid'] and prev['gpu_proof']['uuid']==GPU)
        else:
            need(all(commit[k]==prev[k] for k in ('tally','reference','producer','index','packages')))
            summary.append(dict(seed=prev['seed'],tally=prev['tally'],peak=prev['peak'],
                reserved=prev['reserved'],same_input=commit['same_input'],F=prev['reference'],
                O=prev['producer'],packages=prev['packages'],gpu=prev['gpu_proof']))
    return pids,shell,summary

def live_budget(d):
    base=d['budget']
    need(base['other_ram']==0 and base['memory']==24*2**30 and base['reserve']==4*2**30)
    price=sys.modules['__main__'].k6()
    other=price['increment']
    need(type(other) is int and other>=0 and ((price['active'] is True and other>0)
         or (price['active'] is False and other==0)))
    return dict(base,other_ram=other)

class Shared:
    """Replacement for the O scheduling clauses only. No MTR acceptance statements."""
    def __init__(self,m,t,issuer,s,e,pins,d,records,layout,order,leader):
        self.m,self.t,self.issuer,self.s,self.e=m,t,issuer,s,e
        self.pins,self.d,self.records,self.layout=pins,d,records,layout
        self.order,self.leader=order,leader
        self.authority=sha(wire(d))
        self.folder=STATE/'O.event'
        limits=live_budget(d)
        self.site=dict(runtime=t.runtime(),tree=t.verify_tree(),resources=t.resources(),
                       at=time.time_ns(),gpu=get_gpu(t))
        t.budget(self.site['resources'],limits,'O')
        need(self.site['runtime']==m.parse(m.exact(STATE/'prepared.json',PREP))['site']['runtime'])
        self.room()
    def room(self):
        check_time(self.d,self.d['budget']['seconds'])
        g=get_gpu(self.t)
        need(int(g['info'][4])>=sum(self.d['vram'].values()))
        return g
    def validate(self):
        m,t=self.m,self.t
        need(identity(m)==self.leader and check_layout(m,self.layout)==self.pins)
        m.exact(ROOT/'event26.json',self.order)
        self.issuer.integrity(MAN)
        need(t.verify_tree()==t.c.CODE and t.runtime()==self.site['runtime'])
        limits=live_budget(self.d)
        t.budget(t.resources(),limits,'O')
        self.room()
    def authenticate(self,op,run,owner,prior,entry,ev):
        s=self.s
        need((op,run,owner,prior)==(OP,RUN,s.OWNER23,s.PINS))
        need((entry,ev)==(self.pins['server26.py'],self.pins['event26.py']))
        return self.d['entry']==s.MH and self.d['owner']==c.OWNER
    def exclusive_source(self,run,host,legacy_pc_disabled):
        return run==RUN and host=='241' and legacy_pc_disabled is True and self.d['pc_disabled'] is True
    def originals(self,run,keys):
        need(run==RUN and keys==self.s.PRIORITY[:4])
        q=dict(run=RUN,gpu=GPU,rule=self.s.PINS['rule'],priority='SHARED_O',
            site_receipt=sha(wire(self.site)),shared=c.OWNER,amendment=c.OWNER,claims=c.CLAIMS,
            wf_o_ready=self.d['accepted']['site'],**{k:self.d['accepted'][k] for k in
            ('sole_issuer','no_hp_delay','mtr_science_preserved')},
            **{k:self.d[k] for k in ('seconds','from_ns','until_ns','vram')})
        self.raw=dict(review=self.records['review'],site_receipt=wire(self.site),
                      shared=self.records['shared'],priority_confirmation=wire(q))
        return self.raw
    def verify_approved_revision(self,run,packet,pre):
        g=json.loads(packet)
        need(run==g['run']==RUN and g['manifest']==self.s.MH and g['gpu']==GPU)
        need(g['priority']==self.d['priority'] and g['pc_prerecord']==sha(pre))
        need(all(g[k]==sha(v) for k,v in self.raw.items()))
        need(json.loads(pre)['inputs']=={k:g[k] for k in self.raw})
        self.packet,self.pre=packet,pre
        return True
    def verify_fact(self,key,packet,records):
        need(packet==self.packet and records==self.raw)
        keys=('shared',) if key=='shared_schedule' else self.issuer.FACTS[key]
        for k in keys:need(sha(self.records[k])==self.d['proofs'][k])
        return True
    def retain(self):
        t=self.t
        t.fresh(self.folder)
        t.save(self.folder/'authority.json',wire(self.d))
        t.save(self.folder/'site.json',wire(self.site))
        for k,v in self.records.items():
            need(k in c.PROOFS)
            t.save(self.folder/(k+'.original'),v)
    def owned(self):
        for name,h in self.locks.items():self.m.exact(self.m.STATE/name,h)
        self.m.exact(self.folder/'authority.json',self.authority)
        for k,h in self.d['proofs'].items():self.m.exact(self.folder/(k+'.original'),h)
        self.t.vacant([self.m.STATE/k for k in ('WF_HOLD','COORD_HOLD','WF_RETURN','COORD_RETURN','COMMITMENT','DELIVERY')])
        self.t.vacant([self.s.BOX/'HOLD.json',STATE/'O.HOLD'])
    def claim_exclusive_once(self,run,gpu,gh,pre):
        need((run,gpu,gh,pre)==(RUN,GPU,sha(self.packet),sha(self.pre)))
        self.validate()
        self.owned()
        self.t.o_unused()
        self.t.save(self.folder/'priority.json',self.raw['priority_confirmation'])
        self.lock=self.s.put(LOCK,dict(operator=OP,authority=self.authority,grant=gh,pre=pre,
            gpu=gpu,slot=self.d['proofs']['slot'],until=self.d['until_ns'],at=time.time_ns()))
        return True
    def exclusive_live(self,run,gpu,gh):
        need((run,gpu,gh)==(RUN,GPU,sha(self.packet)))
        self.m.exact(LOCK,self.lock)
        self.owned()
        self.validate()
        return True
    def finish_and_release(self,run,gpu,gh,pin):
        m,s=self.m,self.s
        need((run,gpu,gh)==(RUN,GPU,sha(self.packet)))
        self.owned()
        self.received=pin
        r=m.parse(m.exact(s.BOX/'received.json',pin))
        pids,shell,self.summary=verify_result(m,s,r,gh)
        lock=m.parse(m.exact(LOCK,self.lock))
        need(lock['at']<=shell['at']<=r['at']<=time.time_ns())
        status=get_gpu(self.t,pids)
        check_time(self.d)
        self.result=s.put(STATE/'O.handover.json',dict(received=pin,authority=self.authority,
            lock=self.lock,order=self.d['proofs']['order'],gpu=status,priority=self.d['priority'],
            own_exited=sorted(pids),at=time.time_ns(),downstream_release=False))
        return True


def throughput():
    """Only completed administrative C_PROGRESS lines from the existing 06 log.
    No extra readback, no polling. Missing intervals cannot provide a rate."""
    import datetime as dt
    p=HOME/'cl1286_mtr06_gpu0'/'run.log'
    out=dict(at=time.time_ns(),points=[],actions_per_second=None)
    try:
        if p.resolve(strict=True)!=p:return out
        st=p.lstat()
        if not stat.S_ISREG(st.st_mode) or st.st_uid!=1000090:return out
        with os.fdopen(os.open(p,os.O_NOFOLLOW|os.O_RDONLY),'rb') as f:
            if not os.path.samestat(st,os.fstat(f.fileno())):return out
            for line in f:
                if not line.startswith(b'C_PROGRESS ') or not line.endswith(b'\n'):continue
                _,w,n,a,total,new,count,ts=line.split()
                if (n,total,new)!=(b'5858',b'3150786',b'new'):continue
                stamp=dt.datetime.fromisoformat(ts.decode('ascii'))
                if stamp.tzinfo is not None:
                    out['points']=(out['points']+[[int(w),int(a),stamp.timestamp()]])[-2:]
        if len(out['points'])==2:
            x,y=out['points']
            if all(i<j for i,j in zip(x,y)):
                out['actions_per_second']=(y[1]-x[1])/(y[2]-x[2])
    except (OSError,ValueError,OverflowError):
        out['unconfirmed']=True
    return out


def on_slot(*,layout,anchor,decision,originals,authenticate,assign,order):
    need(ONCE.acquire(False) and threading.active_count()==1)
    m=load('_wf_send26',LINK/'code'/'send24.py',SEND)
    leader=identity(m)
    pins=check_layout(m,layout)
    need(Path(__file__)==ROOT/'bridge26.py' and Path(sys.argv[0])==ROOT/'registrar.py')
    m.exact(ROOT/'event26.json',order)
    records=originals.copy()
    d=m.parse(decision)
    need(c.project({k:d[k] for k in c.FIELDS},records,pins['FILES.json'],layout)==decision)
    need(d['proofs']['shared']==c.OWNER and anchor==c.anchor_for(decision))
    # Same approved run, ledger, entry and 4h work budget. Only the order window changes.
    need(d['budget']['seconds']==14400 and d['seconds']['gap']>=14400)
    need(json.loads(records['custody'])['extension']=='e7a3a04b8517b701d4027cd45fd2eb76caec3c7364cde0385a6f1d3cb3b953d8')
    need(authenticate('WF-O',anchor,decision,records.copy()) is True)
    allocpin,allocation=assign(leader.copy(),anchor,decision)
    a=m.parse(allocation)
    expected=c.assignment_fields(decision,anchor,m.BOOT,d['from_ns'],d['until_ns'])
    need(allocation==wire(dict(expected,pid=os.getpid())) and sha(allocation)==allocpin)
    registered=waiting(m)
    t,issuer,s,e=prepare_modules(m,pins)
    untouched(m,t)
    # Keep the original supplemental HP interlock through the full settlement.
    fd=os.open(HOME,os.O_RDONLY|os.O_NOFOLLOW|os.O_DIRECTORY|os.O_CLOEXEC)
    try:
        fcntl.flock(fd,fcntl.LOCK_EX|fcntl.LOCK_NB)
        event=Shared(m,t,issuer,s,e,pins,d,records,layout,order,leader)
        # Validate every original issue prerequisite without staging or consuming.
        g,_,_,_,_=s.prepare(ROOT,e.Origin(event))
        need(g['manifest']==s.MH and g['shared']==c.OWNER)
        before=throughput()
        need(authenticate('WF-O',anchor,decision,records.copy()) is True)
        event.validate()
        need(waiting(m)==registered)
        untouched(m,t)
        # Same O_EXCL file as registrar.py CL1325. Once taken, any failure
        # holds the same scope. Never send fictitious 06 clearance to #9705.
        intent=m.publish('REGISTRAR25',dict(order=order,parent=os.getpid(),at=time.time_ns(),
            layout=layout,mode='SHARED_O',registration=REG,ready=READY,authority=event.authority,
            mtr_before=before))
        try:
            locks=event.locks={'REGISTRAR25':intent}
            locks['COORD_INTENT']=m.publish('COORD_INTENT',dict(mode='SHARED_O_TRANSFER_ONLY',
                original=registered,registration=REG,ready=READY,order=order,registrar=leader,
                admission=intent,anchor=sha(anchor),at=time.time_ns()))
            locks['SCHEDULE25']=m.publish('SCHEDULE25',dict(order=order,leader=leader,assignment=allocpin))
            locks['COORD_ALLOCATION']=m.publish('COORD_ALLOCATION',a)
            need(locks['COORD_ALLOCATION']==allocpin and waiting(m)==registered)
            event.retain()
            event.owned()
            receipt=e.on_release(ROOT,event)
            need(receipt==event.received)
            event.owned()
            h=m.parse(m.exact(STATE/'O.handover.json',event.result))
            r=m.parse(m.exact(s.BOX/'received.json',receipt))
            lock=m.parse(m.exact(LOCK,event.lock))
            need(h['received']==receipt and h['authority']==lock['authority']==sha(decision))
            need(h['order']==d['proofs']['order'] and h['lock']==event.lock and h['downstream_release'] is False)
            need(lock['slot']==d['proofs']['slot'] and lock['pre']==r['o_priority']['pc_prerecord'])
            need(lock['until']==d['until_ns'] and lock['gpu']==GPU and lock['operator']==OP)
            pids,shell,summary=verify_result(m,s,r,lock['grant'])
            need(summary==event.summary and sorted(pids)==h['own_exited'])
            need(d['from_ns']<=lock['at']<=shell['at']<=r['at']<=h['at']<=time.time_ns())
            need(identity(m)==leader and check_layout(m,layout)==pins)
            after=throughput()
            final=get_gpu(t,pids)
            check_time(d)
            body=dict(role=COORD,operator=OP,run=RUN,owner=c.OWNER,gpu=GPU,registration=REG,
                leader=leader,ready=READY,layout=layout,anchor=sha(anchor),decision=sha(decision),
                slot=lock['slot'],order=h['order'],shared=c.OWNER,lock=event.lock,grant=lock['grant'],
                verified=dict(received=receipt,handover=event.result),pins=sha(wire(r['o_pins'])),
                waits=r['o_wait'],exits=[r['o_pins']['%02d_exit'%i] for i in range(6)],
                completed_ns=h['at'],elapsed_ns=h['at']-lock['at'],seeds=summary,
                mtr_before=before,mtr_after=after,final_gpu=final,
                status='O_RECEIVED_ONLY',downstream_release=False)
            need(len(set(body['exits']))==6)
            need(authenticate('WF-O',anchor,decision,records.copy()) is True)
            endorsement=dict(issuer=COORD,parent=os.getpid(),boot=m.BOOT,order=allocpin,
                body=sha(wire(body)),verified=body['verified'],status=body['status'])
            ep=m.publish('COORD_ENDORSED',endorsement)
            need(m.parse(m.exact(m.STATE/'COORD_ENDORSED',ep))==endorsement)
            signed=m.publish('COORD_SIGNED',dict(body=body,endorsement=ep))
            need(m.parse(m.exact(m.STATE/'COORD_SIGNED',signed))==dict(body=body,endorsement=ep))
            done=m.publish('COORD_SETTLED',dict(allocation=allocpin,returned=signed,body=endorsement['body']))
            reply=dict(body=endorsement['body'],signed=signed,endorsement=ep,settled=done)
            event.owned()
            check_time(d)
            record=dict(parent=leader,allocation=allocpin,result=reply,at=time.time_ns(),downstream_release=False)
            pin=m.publish('RETURN25',record)
            need(m.parse(m.exact(m.STATE/'RETURN25',pin))==record)
            check_time(d)
            return body,reply,pin
        except BaseException:
            m.publish('BRIDGE25_HOLD',dict(admission=intent,at=time.time_ns(),mode='SHARED_O'))
            raise
    finally:
        os.close(fd)
