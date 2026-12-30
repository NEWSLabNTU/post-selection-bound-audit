"""One local software cross-review. Parse inert software bytes, never run the installer."""
import ast,base64,hashlib,json,sys,zlib
from pathlib import Path
here=Path(__file__).resolve().parent
root=here.parents[15]
out=here/'records'
sys.path[:0]=[str(here),str(here.parent),str(here.parents[1]),str(here.parents[3]),str(here.parents[8])]
import roles_q3 as role
import spawn_clean
sha=lambda b:hashlib.sha256(b).hexdigest()
software={"9":["cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/PORT_LIVE_Q2.md","e76e36c4f77d0cf640b9c2f0ec7b2b41cb50b779c76c8eae09748d81c388d56c"],"22":["cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/live_q2.py","b26dab15e2cc654bdeb76ad4a94efc7a0305986f1851701e10388ed0e9810632"],"24":["cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/MODULES_Q2.sha256","09029e5bd3db09021c4eb28934028338aa25dcf428f426a09b8e693b175d514f"],"35":["cl_mainline_coord_resume_20261226/takeover/records/check_env_12849.txt","7b0bee5861fe50e06c6e1daa572f68e4fbe9b03863c803cce2281b4585fd7461"],"36":["cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/live_q2.py","1f45e916bf3445d1eb1a6bfd776498ee64736e3321c6838f0f25871b428c6a00"],"39":["cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/REASON_Q3.md","76a6fe5f6117c625152a99d68fb03763b00aa35fd599ff9cb9f96295dd220698"],"40":["cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/live_q2_r2.py","590fe712bab04ffe286d1e7136f2e7b91a952747e7d649a561bc69fc2a57391d"],"41":["cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/host_q2.py","490ce7e6ba9679542de7213f4dc95694b3f414c7a2ff0d5c5a2e5ad8a14801e7"],"42":["cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/compose_q2_r2.py","e7cc3e1ce9531bb9494f742a2b0d9ca141344db4e5ce90385c1faa4541405ed5"],"43":["cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/install_only_q2.sh","4fed8012d7a9539705d4df8e7f13b22a35b2506f299b9bd2954b06991ea86565"],"44":["cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/MANIFEST_Q2.json","47a7afc66bf2afe395daf1ffb5a329af1ef67935aa87270e68341a0e13cee542"],"45":["cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/bounded_q.py","12f18c50a9a8dca632df81871c0f8e2ff21fb8e0557b1f26dd41b6091716d2b3"],"46":["cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/step_q3/roles_q3.py","6aa31cd186e28e89b767c08a755f9fb182d19afc2558f559e5bdb2124242a037"],"47":["cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/step_q3/spawn_clean.py","ab1562b3f9ad974ebb7d4d4a343f0c552bb25e492ee0e432ceb52a6da31ba556"]}


def check(key,got,want):
    print(key,'observed',got,'expected',want,flush=True)
    if got!=want:raise AssertionError(key)


def collision(names):
    return sorted(set(names).intersection(sys.modules))


def boot(names):
    found=collision(names)
    with (out/'boot.txt').open('x',encoding='utf8') as f:
        print(json.dumps(found),file=f)
    if found:raise SystemExit(31)


def assignments(data):
    return {n.targets[0].id:ast.literal_eval(n.value) for n in ast.parse(data).body
            if isinstance(n,ast.Assign) and isinstance(n.targets[0],ast.Name)
            and isinstance(n.value,(ast.Constant,ast.Tuple))}


def main():
    raw={}
    for k,(p,h) in software.items():
        data=(root/p).read_bytes()
        check(p,sha(data),h)
        raw[int(k)]=data
    lines=raw[43].decode('ascii').splitlines()
    vals=assignments(chr(10).join(lines[4:9]))
    dec=lambda x:base64.b64decode(x,validate=True)
    pkg=json.loads(zlib.decompress(dec(vals['PAYLOAD'])))
    data={k:dec(v) for k,v in pkg['files'].items()}
    check('boot binding',dec(vals['CODE'])==data['host_q2.py']==raw[41] and
          sha(raw[41])==vals['BOOT'],True)
    check('index bytes',dec(pkg['manifest'])==raw[44] and
          sha(raw[44])==vals['EXPECTED']==role.HOST_INDEX,True)
    manifest=json.loads(raw[44])
    check('POSIX root',manifest['root'],role.HOST_ROOT)
    items=manifest['modules']
    hp={n:h for n,l,h in items}
    check('host payload',len(items)==len(data)==len(hp)==20 and
          all(len(data[n])==l and sha(data[n])==h for n,l,h in items),True)
    local={name:h for h,name in (row.split() for row in raw[24].decode().splitlines())}
    common=sorted(k for k in hp if hp[k]==local.get(k))
    conflicts=sorted(k for k in hp if k in local and hp[k]!=local[k])
    print('identical',common,flush=True)
    check('shared modules',len(common),16)
    check('same name different content',conflicts,['live_q2.py'])
    check('independent extras',sorted(local.keys()-hp.keys()),['bounded_q.py','linux_q.py','local29p.py'])
    check('host extras',sorted(hp.keys()-local.keys()),['cg_single.py','guard131_q2.py','host_q2.py'])
    check('host entry',hp['live_q2.py']==role.HOST_ENTRY==sha(raw[40]) and
          raw[40]==data['live_q2.py'],True)
    check('independent entry',local['live_q2.py']==role.INDEPENDENT_ENTRY==sha(raw[22]),True)
    check('original historical spelling active',sha(raw[36])==hp['live_q2.py'],False)
    check('misplaced host entry',hp['live_q2.py']==role.INDEPENDENT_ENTRY,False)
    check('three extras',all(local[k+'.py']==v for k,v in role.EXTRA.items()),True)
    m=assignments(raw[41])
    check('interpreter',lines[3].split()[1],role.EXE)
    check('same path evidence',all(role.EXE.encode() in raw[i] for i in (9,35,41)),True)
    check('host Python pin',m['PYTHON'],role.PYTHON)
    check('host version pin',m['VERSION'],role.VERSION)
    print('package catalog pin',m['TABLE'],flush=True)
    check('module graph',tuple(n+'.py' for n in ('host_q2',)+m['NAMES'])==tuple(n for n,l,h in items),True)
    for k in (45,47):
        print('startup imports',k,[ast.unparse(n) for n in ast.parse(raw[k]).body
              if isinstance(n,(ast.Import,ast.ImportFrom))],flush=True)
    import cg_supervisor_o as s
    import live_q2 as prior
    check('preload counterexample',collision(m['NAMES'])==['cg_supervisor_o','live_q2'],True)
    watch=out/'cold'
    watch.mkdir()
    st=watch.stat()
    member=spawn_clean.Member(target=boot,args=(m['NAMES']+('numpy','h5py','local29p','bounded_q','linux_q'),))
    try:
        member.begin(root=s.Root(str(watch),st.st_dev,st.st_ino),seed=s.SEEDS[0],
                     entry=sha(b'cold-start-only'),lifetime=20,grace=3)
        member.join()
        check('cold exit',member.exitcode,0)
    finally:
        member.finish()
    check('cold imports',json.loads((out/'boot.txt').read_bytes()),[])
    h=lambda x:sha(s.wire(x))
    proof=dict(basis=h(1),generation=h(2),pins=dict(columns=h(3),roster=h(4),projection=h(5)),
               keys=h(6),receipt=h(7))
    address=s.wire(dict(seed=s.SEEDS[0],batch='sample',issue='new',pid=11,
                        plan_sha256=h(8),binding_sha256=h(9)))
    summary=s.wire(dict(seed=s.SEEDS[0],source=h(1),generation=h(2),pins=proof['pins'],
                        keys_sha256=h(6),windows=2915,manifest=h(10)))
    expected=prior.message(address,h(11),summary,proof,12)
    check('same ready bytes',role._ready(s,address,h(11),summary,proof,12)==expected,True)
    check('different source',role._ready(s,address,h(11),summary,proof,13)==expected,False)
    print('CROSS-REVIEW ONLY',flush=True)


if __name__=='__main__':
    main()
