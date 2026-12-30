"""Read-only check of the preassigned second-slot names. No private contents."""
import contextlib,datetime,sys,hashlib,io,json,re
from pathlib import Path
D=Path(__file__).resolve().parent
T=D.parents[9]
W=D.parent/'work'
A=T/'cl_mainline_coord_resume_20261226/takeover'
def sha(b):return hashlib.sha256(b).hexdigest()
def ok(k,a,b):
    print(k,'observed',a,'expected',b,flush=True)
    if type(a)!=type(b) or a!=b:raise ValueError(k)
def original(path,h,kind):
    data=path.read_bytes()
    ok(kind,path.resolve()==path and sha(data)==h,True)
    return data
def unused(f):
    try:f.lstat()
    except FileNotFoundError:return True
    return False
def verify():
    ok('PC',Path.cwd()==T and __debug__ and sys.flags.isolated and sys.dont_write_bytecode and sys.flags.utf8_mode==1,True)
    original(Path(__file__),sys.argv[1],'tool')
    original(D/'PLAN_Q05_NAMES.txt','a366376219124cf4e5b3e9fc211b49da312171a3892e9ded92b1d6aac4d2f191','task')
    grant='8330c8c471c491f534a82668ddd8be5f09d29cb1df6f0707738d2902973dcd84'
    receipt=original(A/'CLAIMS_DT_BUSINESS_29Q05_r2.txt','11b44f15a8c2d54076a27e3ba9a55c198107f981627350367be6e225a53872a6','previous receipt').decode('utf-8-sig').splitlines()
    ok('source context valid',receipt[-1]=='RESULT: PASS' and receipt[1]=='draft sha256 after fill: '+grant,True)
    original(A/'DT_BUSINESS_29Q05_r2.md',grant,'prior binding for context')
    for tag,(f,digest) in {"C7012":["cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md","32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"],"C7013":["cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv","36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"],"C7790":["cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/landing_o/step_p/step_q/step_q5/records/control.json","fa40f1ab8277d154a8173ab45e3271b8c8d9058848ed353009a38a408ad737b7"],"C7842":["cl_mainline_coord_resume_20261226/takeover/records/dt_book_29q5.py","24d17f3e2024e1573f0744f1abea7fbd53fbb1526dfa3c049363b31fd127a15f"],"C7870":["cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/landing_o/step_p/step_q/step_q5/work/landing_o/step_p/software_p.json","2d8c65aafe3c7b35d3d0ecbaa40ecb2c70942ce3fdaf9c8280e2898bbf2b8866"],"C7845":["cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/landing_o/step_p/step_q/step_q5/work/landing_o/step_p/port_p.py","8619f7897a7c689d65cafbf06b0ea9f378b0ef076f89820217a95e4837745467"],"C7844":["cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/landing_o/step_p/step_q/step_q5/work/landing_o/step_p/step_q/binding_q.py","dc9799f0a2b6d5b350bf62e56d5a61a43572b564d5c3fb08c67f4dadd7c0dd56"],"C7848":["cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/landing_o/step_p/step_q/step_q5/work/landing_o/step_p/step_q/dt_terms_q.py","73db8b7bd869b134a05dca426caac2bb1d0b66d917d8942370367842e5afc2f2"],"C7865":["cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/landing_o/step_p/step_q/step_q5/work/private_o.py","5480049a80040ffd4ac63eb949f7df22c735a55db87ff2945c9653cc7bcd39a5"],"C7867":["cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/landing_o/step_p/step_q/step_q5/work/seal_o.py","9e6d534492aeab70fac854333e3e9a9f8e730ae0f329571e62719c35c0a1fe88"],"observer":["cl_mainline_coord_resume_20261226/takeover/records/dt_obs_q5/pid_start_q.py","1fd51b1c0e42d4ada9907bb1edb6c6e4a2c2d8eb8ee41d54d609be5d66b8f602"]}.items():
        original(T/f,digest,tag)
    old='DT_CONTROL_ACCESS_Q5.md'
    old_ack='CLAIMS_DT_CONTROL_ACCESS_Q5.txt'
    page,ack='DT_CONTROL_ACCESS_Q5_r3.md','CLAIMS_DT_CONTROL_ACCESS_Q5_r3.txt'
    ok('paired naming',ack,'CLAIMS_'+Path(page).stem+'.txt')
    with contextlib.redirect_stdout(io.StringIO()),contextlib.redirect_stderr(io.StringIO()):
        sys.path.insert(0,str(W))
        import private_o as p
        if p.D!=W or p.T!=T or p.PORT!='P12_DT_29Q_AUDIT05':raise ValueError('protected instance')
        user=p.s.owner()
        with p.chain(user) as (root,_):
            section=root.with_name(root.name+'_support')
            with p.held(section,user):
                name_ok=section.is_absolute() and section.resolve(strict=True)==section and section.parent==W
                names=[unused(section/f) for f in (page,ack,'d3')]
                no_slot=all(unused(root/f) for f in ('issued2.json','registration2.json','CONTROL_AND_RUN.sh','wait2.json','retained2.json','unresolved2.json','outer2.out','outer2.err'))
        stamp=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).isoformat(timespec='seconds')
    print(stamp,flush=True)
    ok('protected same domain',name_ok,True)
    ok('proposed names absent',names,[True,True,True])
    ok('second slot markers absent',no_slot,True)
    graph=json.loads((D.parent/'records'/'control.json').read_bytes())['files']
    keys={'port_p.py':'entry','binding_q.py':'binding','dt_terms_q.py':'terms','software_p.json':'software','held_exit.py':'return','journal_o.py':'journal','handoff_control_o.py':'bridge'}
    sources={}
    for k,tag in keys.items():
        f,h=graph[k]
        sources[tag]=original(W/f,h,tag).decode('utf-8-sig')
    sources['booking']=(A/'records'/'dt_book_29q5.py').read_text('utf-8-sig')
    sources['observer']=(T/'cl_mainline_coord_resume_20261226/takeover/records/dt_obs_q5/pid_start_q.py').read_text('utf-8-sig')
    for role,code in sources.items():
        hits={}
        for i,line in enumerate(code.splitlines(),1):
            for k,tok in [('page-name',old),('ack-name',old_ack),('entry-name','port_p.py'),('binding-name','binding_q.py'),
                           ('page-token','PAGE'),('ack-token','/ACK'),('entry-pin',graph['port_p.py'][1]),
                           ('binding-pin',graph['binding_q.py'][1]),('index-pin','fa40f1ab8277d154a8173ab45e3271b8c8d9058848ed353009a38a408ad737b7'),('index','control.json'),
                           ('files-pin',graph['software_p.json'][1])]:
                if tok in line:hits.setdefault(k,[]).append(i)
        print(role,json.dumps(hits,sort_keys=True))
    ok('original pair',sources['entry'].count(old)==sources['entry'].count(old_ack)==1,True)
if __name__=='__main__':
    try:verify()
    except BaseException as exc:print('STOP',type(exc).__name__);sys.exit(1)