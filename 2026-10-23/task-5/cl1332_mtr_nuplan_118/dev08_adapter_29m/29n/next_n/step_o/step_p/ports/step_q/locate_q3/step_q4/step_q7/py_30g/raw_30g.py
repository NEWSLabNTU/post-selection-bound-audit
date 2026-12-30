from pathlib import Path
import sys, hashlib, json, re, difflib, traceback
W=Path(__file__).resolve().parent
T=W.parents[11]
O=W.parents[6]
R=O/'ready2_link_r2'
A=O/'ready2'
H=T/'cl_mainline_coord_resume_20261226/takeover'
Z=W/'records'
Z.mkdir(exist_ok=True)
def sha(b): return hashlib.sha256(b).hexdigest()
def log(*a): print(*a,file=out,flush=True)
def eq(k,x,y):
    log(k,'observed=',x,'expected=',y)
    if x!=y: raise ValueError(k)
def pin(p,h):
    eq(str(p)+' exists',p.is_file(),True)
    b=p.read_bytes()
    eq(str(p),sha(b),h)
    return b
def pair(p,h,c):
    b=pin(p.with_name('CLAIMS_'+p.stem+'.txt'),c).decode('utf-8-sig').splitlines()
    eq(p.name+' last',b[-1],'RESULT: PASS')
    row=[x for x in b if h in x]
    log('receipt line',row)
    eq(p.name+' recorded SHA',any(h in x for x in row),True)
    return pin(p,h).decode('utf-8-sig')
def put(p,b):
    with p.open('xb') as f: f.write(b)
    eq(str(p),sha(p.read_bytes()),sha(b))
def run():
    inputs={
  "C8476": [
    "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/host_q2.py",
    "490ce7e6ba9679542de7213f4dc95694b3f414c7a2ff0d5c5a2e5ad8a14801e7"
  ],
  "C8477": [
    "cl_mainline_coord_resume_20261226/takeover/P09_CG_HOST_INSTALL_29Q_r3.md",
    "82dfbbe1b1069854883d3915cbc31174bf35b2446203c3470ceac0a17f62c7d8"
  ],
  "C8442": [
    "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/step_q4/sw01/step_q5/sw02/step_q7/connect06/step_30d/step_30f/host06.sh",
    "5074e5db5c37f6b5f37d7bc3a13bdef34fae69796692fc15212774717fb97a14"
  ],
  "C8443": [
    "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/step_q4/sw01/step_q5/sw02/step_q7/connect06/step_30d/step_30f/REQUEST_30F.txt",
    "fcd86b66c8bb67fbd16e824602364059cd1ef7843295a2463cd94abbffc1d903"
  ],
  "C7930": [
    "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q6/HANDOFF_P06_LINK_29Q6.md",
    "920703196b31b3fdbca270af817f06e065453ee87974dcef4f267a735229337a"
  ],
  "C6324": [
    "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/records/ORIGIN_REQUEST_N.json",
    "4422a5ffb94d330c87db37c6b27b754137d9d9d28e7b6f8b623cd3a6b4d430b8"
  ],
  "C610": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/review5/code/deps241.py",
    "9ea67514df1de7e1a78cb1fb770ecc7be6912567f5163dbae5ad2d474a4e3e60"
  ],
  "C4416": [
    "cl1328_wf_origin/nuplan_service241_import_pc01/short01/request_r2.sh",
    "e64a68a69e00119fca0cfe46620e0842865d651006976410e08e574fcb9678b5"
  ],
  "C8928": [
    "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2_link_r3/records/CURRENT_O_NUMPY.in.json",
    "a7769c00362de0d42d187fe7d82cf11276918a9b5eee156e34c0b1452293c9cf"
  ],
  "C4810": [
    "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/receive_id7.py",
    "55ab4c60251d022b31980b96de473054c8e594be6064c0ac90f892ee494bdca1"
  ],
  "C4811": [
    "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/build_contact7.py",
    "185f6f4e2927cd287fbc87d30f406e602e3dc3250aa5ce9bf6632d84a30610b3"
  ],
  "C9813": [
    "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/release_q4.py",
    "ff43bf2180f1e689eb9a9492c06eae867554f38f6da75c49998e8ee948c0124c"
  ],
  "C8411": [
    "cl_mainline_coord_resume_20261226/takeover/PRODUCTION_HANDOVER_30F.md",
    "6c5587aec71c126747ae70da238b77fd8ba88714fcfb02888d1cbef5d744512d"
  ]
}
    f={k:pin(T/x,h).decode('utf-8-sig') for k,(x,h) in inputs.items()}
    for k,v in f.items():
        for i,s in enumerate(v.splitlines(),1):
            if k=='C8476' and not (22<=i<=35 or 96<=i<=107 or 218<=i<=235):continue
            if k=='C8477' and (not s.startswith('C') or not re.search(r'host_q2.py|install_only_q2.sh|4fed8012',s)):continue
            if k=='C8442' and not (i in (19,20,21,22,23) or 55<=i<=92 or 119<=i<=137):continue
            if k=='C8443' and not (41<=i<=51):continue
            if k=='C7930' and not (i in (4,16) or s.startswith(('C9853 ','C9854 ','C9857 ','C9858 ','C9859 ','C9861 ','C9862 ','C9818 ','C6328 '))):continue
            if k=='C4810' and not (9<=i<=18 or 62<=i<=70):continue
            if k=='C4811' and not (i<=17 or 66<=i<=80):continue
            if k=='C9813' and not (38<=i<=44 or 106<=i<=118):continue
            if k=='C8411' and not 1<=i<=8:continue
            if k in ('C6324','C610','C4416','C8928') and (len(s)>800 or not re.search(r'python|3[.]10|PY_|[Vv]ersion|^EXE|^BINARY|^PY=|f3d75376|^HOST',s)):continue
            log('LINE',k,i,s[:560])
    for k in ('C6324','C8928'):
        body=json.loads(f[k])
        log('KEYS',k,list(body))
        for field in ('host','alias','python','install_prefix','version'):
            if field in body:log('VALUE',k,field,repr(body[field])[:340])
        if k=='C8928':log('LOCK',k,body['runtime']['python'])
    log('SCOPE raw named prior material and static host paths. Never import or execute the host code. No fresh measurements.')
with (Z/(Path(__file__).stem+'.txt')).open('x',encoding='utf-8') as out:
    eq('script before',sha(Path(__file__).read_bytes()),sys.argv[1])
    try:
        run()
    except BaseException:
        traceback.print_exc(file=out)
        raise
    finally: eq('script after',sha(Path(__file__).read_bytes()),sys.argv[1])
    log('RESULT: PASS')
