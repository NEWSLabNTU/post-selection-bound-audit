"""Dormant CL1330 T1 worker. Requires a new externally approved release, never an E9 grant."""
import sys,os,time,stat,hashlib,resource,signal,json,traceback
from pathlib import Path
from contextlib import contextmanager
BASE=Path(__file__).resolve().parent
ROOT=BASE.parent
sys.path.insert(0,str(BASE))
from leg24 import mark,wait,read,ident,here,link,need,sha
import activation24 as ac
ACTIVE='d8c5308d5bdbe838d547615d78c3e148864661fa21217be7cc6749453ca8bacb'
KIT='226815e53afcc73f20b171b9be0e05a497e851afe078311e4958c9bce7835e0a'
INTERPRETERS={
 '118':('/home/thsxw/cl820/cl823/venv/bin/python','badbe6a9bedb0a7c3ac0effa50119a7b55c20437fb921c67f871052f5d6467b9'),
 '241':('/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python','181f1035a41fb4dcfe6b56fd0fc7bbe3bd80eb361b55a1d54ad44bcb36c508c8')}
def interpreter(host,u):
    path,h=INTERPRETERS[host]
    need((u['python'],u['python_sha'])==(path,h))
    p=Path(path).resolve(strict=True)
    need(stat.S_ISREG(p.lstat().st_mode) and sha(p.read_bytes())==h)
def digest(path):
    st=path.lstat()
    need(path.resolve(strict=True)==path and stat.S_ISREG(st.st_mode) and st.st_uid==os.getuid() and st.st_nlink==1)
    return sha(path.read_bytes())
def verify_tree(root,pin):
    need(digest(root/'FILES.json')==pin)
    members=json.loads((root/'FILES.json').read_bytes())
    need({p.relative_to(root).as_posix() for p in root.rglob('*') if not p.is_dir()}==set(members)|{'FILES.json'})
    for n,h in members.items():
        p=root/n
        need(root in p.parents and digest(p)==h)
    return members
def restrict(deadline):
    left=deadline-time.time()
    need(left>0)
    signal.signal(signal.SIGALRM,signal.SIG_DFL)
    signal.setitimer(signal.ITIMER_REAL,left)
def fresh(p):
    os.mkdir(p,0o700)
    return os.open(p,os.O_RDONLY|os.O_DIRECTORY|os.O_NOFOLLOW)

def available():
    mem={k:int(v.split()[0])*1024 for k,v in (l.split(':',1) for l in Path('/proc/meminfo').read_text().splitlines())}
    need(mem['SwapTotal']==0 and Path('/proc/sys/vm/overcommit_memory').read_text().strip()=='0')
    free=mem['MemAvailable']
    base=Path('/sys/fs/cgroup')
    sub,=[l[3:] for l in Path('/proc/self/cgroup').read_text().splitlines() if l.startswith('0::')]
    cur=base/sub.lstrip('/')
    need(cur.resolve(strict=True)==cur and (cur==base or base in cur.parents))
    seen=False
    while True:
        for k in ('memory.high','memory.max','cpu.max'):
            p=cur/k
            try:val=p.read_text().split()[0]
            except FileNotFoundError:
                # Unified levels without the CPU controller inherit ancestor limits.
                need(cur==base or (k=='cpu.max' and 'cpu' not in (cur.parent/'cgroup.subtree_control').read_text().split()))
                continue
            if k=='cpu.max':seen=True
            if val!='max':
                need(k!='cpu.max')
                free=min(free,int(val)-int((cur/'memory.current').read_text()))
        if cur==base:break
        cur=cur.parent
    need(seen)
    return free

def room(u,after_scan=False):
    # Resource terms supplied by the approved T1 release. Never credit file-backed RSS.
    need(sorted(os.sched_getaffinity(0))==u['cpus'])
    anon=0
    if after_scan:
        anon=int(next(l.split()[1] for l in Path('/proc/self/status').read_text().splitlines()
                      if l.startswith('RssAnon:')))*1024
    need(u['peak_bytes']>=32*2**30 and u['reserve_bytes']>=0)
    need(available()>=max(0,u['peak_bytes']-anon)+u['reserve_bytes'])
    st=os.statvfs(ROOT)
    need(u['remaining_quota']>=u['disk_needed']>0 and st.f_bavail*st.f_frsize>=u['disk_needed'])
    need(st.f_favail>=u['inode_needed']>0 and time.time_ns()<u['site_until_ns'])
def valid(u):
    for k in ('review','unspent_proof','site_proof','provenance','owner','request','accepted_K6','T1_private'):
        need(len(u[k])==64 and int(u[k],16)>0)
    need(u['scope']==u['private_scope']=='T1' and u['model']=='DenseTNT')
    need(u['activation']==ACTIVE and u['B5']==ac.RESULT and u['owner']==u['ruling']!=ac.OWNER24)
    need(u['request']!=ac.REQUEST24 and u['attempt'].startswith('DenseTNT-CL1330-T1-'))
    need(u['K6_decision']=='accepted' and u['K6_groups']==107 and u['prior']=='unspent')
    need(u['accepted_K6']!=u['T1_private'] and u['rss_gib']==32 and u['threads']==1)
    need(u['not_before_ns']<=time.time_ns()<u['issue_by']*10**9<u['handoff_by']*10**9<u['expires_ns'])
    need(u['expires_ns']<=u['site_until_ns'] and u['expires_ns']<u['terminal_by']*10**9)
    need(u['unspent']=={'118':True,'241':True} and u['exclusive']==True)
def run(host,tag):
    need(ROOT==here(host))
    u=read(ROOT/'session')
    need(ident(u)==tag and u['host']==host)
    valid(u)
    need(os.environ['TMUX'] and os.environ['TMUX_PANE'] and not os.isatty(0))
    need(resource.getrlimit(resource.RLIMIT_CORE)[0]==0 and os.environ['CUDA_VISIBLE_DEVICES']=='')
    need('SSLKEYLOGFILE' not in os.environ and all(os.environ[k]=='1' for k in
          ('OMP_NUM_THREADS','MKL_NUM_THREADS','OPENBLAS_NUM_THREADS')))
    interpreter(host,u)
    need(sys.executable==u['python'])
    by=u['handoff_by'];need(time.time()<u['issue_by']<by and type(by) is int)
    restrict(by)
    ab=ROOT.parent/'DenseTNT_CL1312_AB'
    need(digest(ROOT/'KIT24.json')==KIT)
    kit=read(ROOT/'KIT24.json')
    def checked():
        verify_tree(BASE,u['code'])
        for n,h in kit.items():need(digest(ab/n)==h)
        return True
    checked()
    import dependencies24
    dependencies24.bind()
    approval={k:u[k] for k in ('ruling','accepted_K6','T1_private')}
    if host=='241':
        room(u)
        sub=BASE/'cl436_womd_reader_implementation/k31_cl1027/cl1257_main'
        sys.path.insert(0,str(sub))
        import main_candidate_CL1318 as main,paper1309 as paper,same_pass as same
        import registrar24 as rr,provider24 as prov,entry24 as entry,tables21,gain20,t1_receiver24 as receiver
        layout=(BASE/'LAYOUT.tsv').read_bytes()
        need(sha(layout)==u['layout']==entry.LAYOUT==prov.LAYOUT)
        need(digest(Path(prov.__file__))==u['provider_code'] and digest(Path(rr.__file__))==u['registrar'])
        need(digest(Path(main.r.__file__))==u['reader_sha'])
        k6=(ROOT/'K6.accepted').read_bytes();private=(ROOT/'T1.private').read_bytes()
        need(sha(k6)==u['accepted_K6'] and sha(private)==u['T1_private'] and k6 and private)
    from bridge import parent19,site18_pc,reader
    import pair24 as pair,custody24 as custody
    from registry_ab import folder
    from profile13 import pinned
    need(pair.LINKS==u['links'])
    for mod in (parent19,site18_pc,reader):
        need(Path(mod.__file__).resolve().parent==BASE/'bridge')
    jid=os.open(ab,os.O_RDONLY|os.O_DIRECTORY|os.O_NOFOLLOW)
    need(ab.resolve(strict=True)==ab and folder(jid)==u['journal'])
    site18_pc.original(host)
    need(set(u['pairs'])==set(pair.KEYS) and len(set(u['pairs'].values()))==3)
    need(u['seconds']<=86400 and time.time()+u['seconds']>=by)
    for k in ('entry','review','host_identity','environment'):pinned(u[k])
    need(u['entry']==digest(Path(__file__)) and u['environment']==ident([u['python_sha'],u['code'],u['journal'],host]))
    need(u['host_identity']==ident([parent19.site18_pc.HOST[host],os.getuid(),u['journal']]))
    fid=fresh(ROOT/'journal')
    for n in ('incoming','outgoing'):os.mkfifo(ROOT/n,0o600)
    if host=='118':
        payload=dict(rows=pair.origin118(jid))
        records={};acks={}
    else:
        event,p,basis,z,records,acks=pair.receiver241(jid,ACTIVE)
        entry.bind241(layout,BASE,main,paper,same,parent19,tables21,gain20)
        cfg=pair.configuration(approval,p,basis,z,main)
        need(main.identity(cfg)==ident(cfg) and sorted(map(int,cfg['ledgers']))==list(pair.SEEDS))
        fd=fresh(ROOT/'reader-journal')
        out=ROOT/'restricted'
        need(not os.path.lexists(out))
        payload=dict(event=event,layout=u['layout'],provider_code=u['provider_code'],
                     configuration=ident(cfg),sources={str(s):prov.source_pin(cfg,s) for s in pair.SEEDS},
                     callbacks=rr.PINS,bridge_registry=rr.code(custody),journal=rr.directory(fd),
                     output=str(out),output_parent=[ROOT.stat().st_dev,ROOT.stat().st_ino])
    need(pair.LAYOUT_T1==u['layout'] and pair.REF==u['refs'] and reader.READER==u['reader_sha'])
    offers=parent19.offers_for_binding(host,'T1',u['pairs'],u['seconds'])
    fact=dict(payload,**{k:u[k] for k in ('attempt','host','host_identity','activation','pairs','seconds','entry','environment','code')},
              session=tag,issued_at=time.time(),pid=os.getpid(),offers={k:v.public for k,v in offers.items()})
    mark(ROOT/'facts',fact)
    packet=wait(ROOT/'bound',u['issue_by'])
    g=packet['grant'];pin=packet['pin'];facts=packet['facts']
    valid(u)
    issued_fields={k:v for k,v in u.items() if k not in ('host','journal','code','python','python_sha','environment','entry','host_identity')}
    need(g==dict(issued_fields,configuration=facts['241']['configuration'],
                 sessions={k:facts[k]['session'] for k in ('118','241')},
                 facts={k:ident(facts[k]) for k in ('118','241')}))
    need(g['pairs']==u['pairs'] and g['bundle']==u['bundle'])
    need(g['facts'][host]==ident(fact) and facts[host]==fact and pin==ident(g))
    need(g['sessions']=={k:facts[k]['session'] for k in ('118','241')})
    need(g['activation']==ACTIVE and g['handoff_by']==by and g['issue_by']==u['issue_by'])
    cfgpin=facts['241']['configuration']
    need(cfgpin==g['configuration'])
    plans=pair.plans(g,pin,facts,cfgpin)
    source,target,reading=plans
    role=source if host=='118' else target
    observed={n:role[n] for n in ('host','host_identity','scope','attempt','authority','review','entry','environment','evidence','code')}
    observed['user']='thsxw'
    v=facts['241']
    rgrant=dict(g,transport=pin,plans=list(map(ident,plans)),observed=ident(dict(
        {k:target[k] for k in observed if k!='user'},user='thsxw')),approval=ident(approval),
        seeds=list(pair.SEEDS),**{k:v[k] for k in ('journal','sources','output','output_parent','callbacks','bridge_registry')})
    rpin=ident(rgrant)
    need(pair.reconcile(g,pin,rgrant,rpin,approval,plans,dict(
        {k:target[k] for k in observed if k!='user'},user='thsxw')))
    if host=='241':
        need(rgrant['observed']==ident(observed) and rgrant['callbacks']==rr.PINS)
        need(rr.code(custody)==rgrant['bridge_registry'] and not os.listdir(fd))
        need(rgrant['output']==str(out) and rgrant['output_parent']==[ROOT.stat().st_dev,ROOT.stat().st_ino])
        provider=prov.Source(rgrant,rpin,cfg,fd)
    def verify():
        valid(u)
        need(ident(g)==pin and ident(rgrant)==rpin and checked() and not os.listdir(fid))
        need(ident(read(ROOT/'session'))==tag and ident(read(ROOT/'bound'))==ident(packet))
        if host=='241':
            need(not os.path.lexists(out));provider.check();room(u)
        return True
    reg=custody.Registry(fid,host,g,plans,observed,records,acks,verify)
    prepared=dict(reader=rpin,authorization=pin,plans=list(map(ident,plans)),configuration=cfgpin,sessions=g['sessions'])
    mark(ROOT/'prepared',prepared)
    go=wait(ROOT/'go',g['issue_by'])
    need(go['prepared']==ident(prepared) and go['grant']==pin and go['both']==['118','241'])
    need(set(go['argv'])=={'118','241'} and go['deadline']==by)
    for h in go['argv'].values():pinned(h)
    need(go['reader']==rpin)
    if host=='241':
        need(not os.listdir(fd) and rr.directory(fd)==rgrant['journal'])
    verify()
    mark(ROOT/'armed',tag)
    legs=link(ROOT,tag,by,True)
    need(wait(ROOT/'connected',g['issue_by'])==ident(go))
    need(time.time()<g['issue_by'] and verify())
    mark(ROOT/'issued',dict(approval=ident(go),pid=os.getpid(),when=time.time_ns()))
    def delivered():
        mark(ROOT/'handoff',dict(event=tag,headers=reg.received(),plans=prepared['plans'],pid=os.getpid()))
    if host=='118':
        result=parent19.provide118('T1',reg,source,target,reading,observed,offers,legs)
        delivered()
    else:
        def handoff():
            # When reserve is first entered, the last private channel has already
            # completed its authenticated EOF. The parent will also check on return.
            need(reg.i==len(reg.seq)-1 and reg.s==pair.SEEDS[-1])
            delivered()
            receipt=wait(ROOT/'relay-accepted',by)
            need(receipt['go']==ident(go) and receipt['grant']==pin and receipt['eof'] is True)
            need(receipt['argv']==go['argv'] and receipt['codes']==[0,0] and receipt['source_rc']==0)
            need(receipt['headers']==reg.received() and receipt['leg241']==ident(read(ROOT/'leg-closed')))
            need(receipt['until']==by and time.time()<by and receipt['reader']==rpin)
            provider.check();room(u,True)
            reg.continue_cpu()
            restrict(g['expires_ns']/1e9)
            mark(ROOT/'cpu-independent',dict(accept=ident(receipt),pid=os.getpid(),at=time.time_ns(),reader=rpin))
            return True
        result=rr.run241(grant=rgrant,authenticated_pin=go['reader'],approval=approval,
            k6_acceptance=k6,private_release=private,layout=layout,root=BASE,main=main,paper=paper,
            same=same,parent=parent19,tables=tables21,gain=gain20,entry=entry,receiver=receiver,
            bridge_registry=reg,plans=plans,observed=observed,offers=offers,leg_fds=legs,
            cfg=cfg,source=provider,fd=fd,out=out,handoff_before_truth=handoff)
        need(provider.phase=='complete' and provider.index==3 and provider.rows is None)
        # No reopening either table. Only the final chain record is administrative.
        need((ROOT/'reader-journal/complete.done').is_dir())
        done=read(ROOT/'reader-journal/complete')
        need(ident(done)==result and done['grant']==rpin and done['stage']=='complete')
        need(done['previous']==done['body']['supplement'] and done['attempt']==g['attempt'])
        for key in ('primary','supplement'):
            pinned(done['body'][key]);need((ROOT/'reader-journal'/(key+'.done')).is_dir())
    pinned(result)
    mark(ROOT/'returned',dict(stage=host,receipt=result,journal=reg.complete(),parent=os.getpid(),release=False))

if __name__=='__main__':
    try:run(*sys.argv[1:])
    except BaseException as e:
        mark(ROOT/'fault',dict(kind=type(e).__name__,at=time.time_ns()))
        raise SystemExit(1)
