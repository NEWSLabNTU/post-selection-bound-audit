"""Private site adapter. A single exclusive journal. ADMIN inputs via authenticated pinned wrappers."""
import sys,os,json,time,hashlib,socket,traceback
from pathlib import Path
J=Path(__file__).resolve().parent
sys.path[:0]=[str(J),str(J/'code')]
import site22 as site, AB_inputs22 as inputs, binding14 as hand, parent14, vault, site_parent,dense_drive
from registry_ab import folder,write_once,prior,A,I,B,OWNER,REQUEST,DECISION,SCOPE
from profile13 import ident,pinned,need,ROUTE,FOLLOW
from bridge.controller import KEYS,ROOT,root_identity
from bridge.transfer import private_root,sha,SEEDS
from capacity_ab import current
from entry_ab import HOSTS,ROLE_HOST
COORD='e0f6627ab7cc6d68fa7c651cc45236d3224e63f7b00308769fd154cff15c3037'
ORDER='d122b2bd59ac0bd005e3386bb8018a6f473dfa9786bf3196c0da6e73718230dd'
PRIOR={A:'166922274c8c3122840244697f7c0a2b5badf3165811a5f6ea63dde1abc4af88',
       I:'9d2dd58de769d24ed1187cad89118112943eaf7f46c22acc0487bb04f44be346'}
REVIEW='404dd3b5939820852b5b757b8a531ef2c8096c1ede0be9635735e38173b9df11'
OWNER22='59f44d8f23029c5a1b7e4dc876127e7541fbab480593bdd1fedf51b8371403cf'
MAN=(J/'AB.sha256').read_bytes()
def report(**d):print('ADMIN24',json.dumps(d,sort_keys=True,separators=(',',':')),flush=True)
def stamp():return int(time.time())
def record(fd,n,obj):
    write_once(fd,n,obj)
    need(prior(fd,n)==obj)
    return ident(obj)
def unspent(fd,r):
    need(not any(n.startswith(hand.prefix(r)) or n=='DenseTNT-CL1312-'+r for n in os.listdir(fd)))
    need('DenseTNT-LAB-A-accepted' not in os.listdir(fd))
def members():
    return {n:dict(path=str(p),sha256=sha(p.read_bytes())) for n in ('json','hashlib','socket')
            for p in (Path(sys.modules[n].__file__).resolve(strict=True),)}
def observe(fd,r,l,x):
    unspent(fd,r)
    for h in (x['review'],x['kit']):pinned(h)
    need(x['coord']==COORD and x['order']==ORDER)
    rows=current()
    need(all(v['site_criterion'] and v['block']==4096 and v['free_inodes']>10009 for v in rows))
    free=vault.domain()
    need(free>=1052420000000)
    need(not any(p.name.startswith('sealed_') for p in vault.R.iterdir()))
    now=stamp()
    hst=ident([socket.gethostname(),ROLE_HOST[r],os.getuid(),folder(fd),str(J)])
    files=members()
    python=sha(Path(sys.executable).resolve(strict=True).read_bytes())
    authority=ident([OWNER,REQUEST,DECISION,SCOPE,FOLLOW,OWNER22,ORDER,COORD])
    review=ident([REVIEW,x['review'],x['kit']])
    previous=ident([PRIOR[r],folder(fd),COORD,r,now])
    loaded=ident([python,files,l['files'],hst,now])
    reading=dict(host=ROLE_HOST[r],user='thsxw',domain_verified=True,available=free,
                 observed=now,applicable_until=now+86400,receipt=ident([free,now,hst,inputs.NAS,inputs.SCHEDULE,rows]))
    allocations={v['path']:v['available'] for v in rows}
    obs=dict(rows=rows,reading=reading,coord=COORD,unspent=previous,loaded=loaded,
             host=hst,authority=authority,review=review,runtime=files,python=python,
             identity=folder(fd),command=l['command'],parent=l['parent_command'])
    e=dict(journal=folder(fd),registry_parent_stat=folder(fd),runtime_files=files,python_sha=python,
           originals_retained=True,CL1205_retained=True,prior='unspent',no_retry=True,
           prior_receipt=previous,loaded_receipt=loaded,quota_receipt=ident(allocations))
    space=None;origin=None
    if r==A:
        from producer24 import facts
        e['source_reserve']=[dict(bytes=n*10**9,inodes=10000) for n in (30,15)]
        need(len(rows)==2 and all(v['available']>=m['bytes'] for v,m in zip(rows,e['source_reserve'])))
        origin,c=facts(authority,l['code'])
        pairs={k:os.urandom(32).hex() for k in KEYS}
        fields='family outer_rc outer_exit B1_rc B2_rc B1_readback B2_independent B1_build B2_build anchor B1_receipt B2_admin'.split()
        public={k:{n:v[n] for n in fields} for k,v in c.items()}
        relay=dict(closes=public,pairs=pairs,grant=authority,review=review)
    else:
        relay=x['relay']
        need(ident(relay)==x['origin_pin'] and relay['grant']==authority and relay['review']==review)
        c=relay['closes']; pairs=relay['pairs']
        need(not os.path.lexists(ROOT))
        Path(ROOT).mkdir(mode=0o700)
        v=rows[0]
        e.update(granule=v['block'],target_identity=root_identity(private_root(ROOT)))
        space=dict(leave=30000000000,reserved_inodes=10000,index_and_peak=5000000000,
                   remaining_extra={k:5000000000 for k in KEYS},block=v['block'],inodes=v['free_inodes'],
                   available=v['available'],commitment=allocations[v['path']])
        obs['target']=e['target_identity']
    h=record(fd,'observed24',obs)
    prior_pin=ident(relay)
    approved=dict(scope='R9',host_identity=hst,attempt='DenseTNT-CL1312-'+r,authority=authority,review=review,
                  chain=ident([authority,review,prior_pin,ROUTE]),environment=ident([files,python]),evidence=h,
                  B1_closes=c[KEYS[0]]['family'],B2_close_admin=ident([c[k]['B2_admin'] for k in KEYS]),
                  same_build=ident([c[k]['B1_build'] for k in KEYS]),original_retained=ident([COORD,ORDER,prior_pin]))
    p=inputs.plan(l,approved,c,pairs=pairs,origin=origin,space=space)
    e['closes']=c
    rec=dict(plan=p,evidence=e,reading=reading,release=dict(verified_host=hst,commitments=allocations,
         no_other_route=True,original_records={previous:ident(p),loaded:ident(files)}))
    plan_file=record(fd,'plan24',rec)
    report(role=r,plan=ident(p),plan_file=plan_file,site=h,reading=reading,origin_pin=prior_pin,
           relay=relay if r==A else None,command=l['command'],parent=l['parent_command'],host=hst,
           capacity=[(v['available'],v['free_inodes']) for v in rows],authority=authority,review=review)
def assemble(fd,r,l,x):
    z=prior(fd,'plan24')
    need(ident(z)==x['plan_file'] and ident(z['plan'])==x['plans'][r])
    need(x['readings'][r]==z['reading'] and x['commands'][r]==l['command'])
    unspent(fd,r)
    now=x['now']
    need(now<=time.time()<x['issue_by'] and x['expiry']<=now+86400)
    budget,quota=inputs.budget(x['readings'],0,10**9,x['expiry'],x['expiry'],x['issue_by'],now,inputs.SCHEDULE)
    pair=inputs.paired(x['plans'],x['commands'],z['plan']['pair'],budget)
    need(vault.domain()>=51420000000+budget['competing']+budget['overhead'])
    h=record(fd,'pair24',dict(pair=pair,drive=budget,quota=quota,issue_by=x['issue_by'],plan_file=x['plan_file']))
    report(role=r,pair=ident(pair),pair_file=h,drive=ident(budget),expiry=pair['expiry'])
def wait(fd,n,by):
    while time.time()<by:
        if n in os.listdir(fd):return
        if 'halt24' in os.listdir(fd):raise RuntimeError('hold')
        time.sleep(.25)
    raise TimeoutError()
def seat(fd,r,l,x):
    unspent(fd,r)
    z=prior(fd,'plan24');u=prior(fd,'pair24')
    need(ident(u)==x['pair_file'] and ident(z)==u['plan_file'])
    need(os.environ['TMUX'] and time.time()<u['issue_by'])
    st=dict(session=os.environ['TMUX_PANE'],detached=True,original_register=True,site_pass=True,
            hold=False,valid_through=u['drive']['through'])
    t=dict(z['release'],expiry=u['pair']['expiry'])
    e=dict(z['evidence'],issue_by=u['issue_by'])
    d=inputs.draft(l,z['plan'],st,e,t,pair=u['pair'],drive=u['drive'],pair_pins=x['pair_pins'])
    dense_drive.bind(d['plan'],d['release'])
    parent14.requirements(d,r)
    parent14.admit(fd,r,d)
    pin=record(fd,'draft24',d)
    receipt=dict(dossier=pin,release=d['release_pin'],role=r,plan=ident(d['plan']),pair=ident(d['pair']),
                 parent=l['parent_command'],command=l['command'],pane=st['session'],pid=os.getpid())
    record(fd,'summary24',receipt)
    os.mkdir('prepared24',0o700,dir_fd=fd)
    wait(fd,'authorized24',u['issue_by'])
    need(prior(fd,'go24')==receipt)
    result=site.run_once(MAN,str(J),d,pin,d['release_pin'])
    record(fd,'closed24',result)
def main(fd,r,l,op,x):
    if op=='observe':return observe(fd,r,l,x)
    if op=='pair':return assemble(fd,r,l,x)
    if op=='seat':return seat(fd,r,l,x)
    if op=='prepared':
        wait(fd,'prepared24',time.time()+30)
        return report(**prior(fd,'summary24'))
    u=prior(fd,'pair24');pair=u['pair']
    need(time.time()<pair['expiry'] and x['pair']==ident(pair))
    if op=='issue':
        unspent(fd,r)
        need(prior(fd,'summary24')==x and ident(prior(fd,'draft24'))==x['dossier'])
        record(fd,'go24',x)
        os.mkdir('authorized24',0o700,dir_fd=fd)
        os.fsync(fd)
        wait(fd,hand.prefix(r)+'ready',time.time()+45)
        v=hand.snapshot(fd,r,pair)
        return report(role=r,receipt=v,pin=ident(v))
    if op=='publish':
        doc=hand.join(pair,x['records'],x['pins'])
        hand.publish(fd,r,pair,doc,x['binding'])
        return report(role=r,binding=ident(doc),at=stamp())
    if op=='close':
        v=prior(fd,'closed24')
        need(v==hand.closed(fd,r,pair,prior(fd,hand.prefix(r)+'outer20')))
        return report(role=r,receipt=v,pin=ident(v))
    if op=='accept':
        need(r==I)
        h=site.accept241(str(J),folder(fd),pair,x['records'],x['pins'])
        return report(role=r,accepted=h)
    raise ValueError()
if __name__=='__main__':
    os.umask(0o077)
    op=sys.argv[1]
    fd=os.open(J,os.O_DIRECTORY|os.O_RDONLY|os.O_NOFOLLOW)
    try:
        r=sys.argv[2]
        need(r in (A,I))
        site.local_role(r)
        l=site.materialize(MAN,r,str(J/'code'),str(J))
        main(fd,r,l,op,json.loads(sys.argv[3]))
    except BaseException as exc:
        frames=[(Path(t.filename).name,t.name,t.lineno) for t in traceback.extract_tb(exc.__traceback__)]
        fault=dict(kind=type(exc).__name__,frames=frames,op=op,time=stamp())
        print('HOLD24',json.dumps(fault),flush=True)
        write_once(fd,'hold24-'+op,fault)
        if op=='seat':os.mkdir('halt24',0o700,dir_fd=fd)
        raise SystemExit(1)
    finally:os.close(fd)
