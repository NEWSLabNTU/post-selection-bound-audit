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
    bindings={
  "C7012": [
    "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md",
    "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
  ],
  "C7013": [
    "cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv",
    "36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"
  ],
  "C7014": [
    "cl_mainline_coord_resume_20261226/takeover/OWNER_1308_20261226.txt",
    "e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c"
  ],
  "C7015": [
    "cl_mainline_coord_resume_20261226/takeover/records/owner_primary29h.json",
    "e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2"
  ],
  "C8310": [
    "cl_mainline_coord_resume_20261226/takeover/P06_CLOSURE_29Q7.md",
    "889e2c960834cd95bb0f383e08ab9b23cc0d1e27f14bc1367b07a571e8fa8abf"
  ],
  "C8311": [
    "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_CLOSURE_29Q7.txt",
    "3051fcae3fe53e1f4c8bb995310487a88debe97505f87c093aef0f2be7b3df9d"
  ],
  "C8474": [
    "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30e/STOP_PYTHON_30E.md",
    "504e6d651c3152daf41e22a34c95dd7a1a8f8953cd8ae644b4e180a7a08615f7"
  ],
  "C8475": [
    "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30e/CLAIMS_STOP_PYTHON_30E.txt",
    "aff06d4262c1681f3702e5437fdd8e4b54302b05554f61109c823ae2a836cad1"
  ],
  "C8477": [
    "cl_mainline_coord_resume_20261226/takeover/P09_CG_HOST_INSTALL_29Q_r3.md",
    "82dfbbe1b1069854883d3915cbc31174bf35b2446203c3470ceac0a17f62c7d8"
  ],
  "C8478": [
    "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P09_CG_HOST_INSTALL_29Q_r3.txt",
    "074234119aa11995d220aaf06d162430c565545962967b3083eae181b97ea085"
  ],
  "C8476": [
    "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/host_q2.py",
    "490ce7e6ba9679542de7213f4dc95694b3f414c7a2ff0d5c5a2e5ad8a14801e7"
  ],
  "C8450": [
    "cl131_post_seed2_tools/phase_b/ssh_log/12863_10.4.42.241/stdout.txt",
    "077ce03045789ee410caed0ce90b1de54cb0240061635dc0822acdb314573a38"
  ],
  "C8451": [
    "cl131_post_seed2_tools/phase_b/ssh_log/12863_10.4.42.241/meta.json",
    "48ed97e81f6f5aacc22dd668ec5fcb5c44b0d8313de4144c6c8d2a0acd8a839e"
  ],
  "C8452": [
    "cl131_post_seed2_tools/phase_b/ssh_log/12863_10.4.42.241/stderr.txt",
    "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
  ],
  "C8223": [
    "cl131_post_seed2_tools/phase_b/ssh_log/12875_10.4.42.241/stdout.txt",
    "f31eed2f374de2b444ee1cb38eebba91124f2827a05862fbfc83031d412fd65e"
  ],
  "C8224": [
    "cl131_post_seed2_tools/phase_b/ssh_log/12875_10.4.42.241/meta.json",
    "0d110cf698b69dade61cc1084e63124988b8a01ac09c333aabf4a12467fb3fe0"
  ],
  "C8470": [
    "cl131_post_seed2_tools/phase_b/ssh_log/12885_10.4.42.241/stdout.txt",
    "42ab40ad5a00d88eac49f682297251324b98e747d2dfb8b60c4160af82879e66"
  ],
  "C8471": [
    "cl131_post_seed2_tools/phase_b/ssh_log/12885_10.4.42.241/meta.json",
    "3befcfcbf0002ff361a7458787e57a6e0c1bfa9b038c6d70582b0fbf9bee3bc0"
  ],
  "C8472": [
    "cl131_post_seed2_tools/phase_b/ssh_log/12885_10.4.42.241/stderr.txt",
    "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
  ],
  "C8442": [
    "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/step_q4/sw01/step_q5/sw02/step_q7/connect06/step_30d/step_30f/host06.sh",
    "5074e5db5c37f6b5f37d7bc3a13bdef34fae69796692fc15212774717fb97a14"
  ],
  "C8443": [
    "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/step_q4/sw01/step_q5/sw02/step_q7/connect06/step_30d/step_30f/REQUEST_30F.txt",
    "fcd86b66c8bb67fbd16e824602364059cd1ef7843295a2463cd94abbffc1d903"
  ],
  "C8300": [
    "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/HANDOFF_ID7.md",
    "ddb43e1388aec08082a1bf4af3e59b2a6ea5b9ed4e22d030ec8475219cb42c65"
  ],
  "C8301": [
    "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/CLAIMS_HANDOFF_ID7.txt",
    "989a87b4623fccab58cda961b991425864336170a7cb5295c9f44f7b084f2d8d"
  ],
  "C8411": [
    "cl_mainline_coord_resume_20261226/takeover/PRODUCTION_HANDOVER_30F.md",
    "6c5587aec71c126747ae70da238b77fd8ba88714fcfb02888d1cbef5d744512d"
  ],
  "C8412": [
    "cl_mainline_coord_resume_20261226/takeover/CLAIMS_PRODUCTION_HANDOVER_30F.txt",
    "3b9e4cef5cd1480a808925b67fc1dead4689946103950dcd498e64025caa6826"
  ]
}
    prior={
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
  "C8928": [
    "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2_link_r3/records/CURRENT_O_NUMPY.in.json",
    "a7769c00362de0d42d187fe7d82cf11276918a9b5eee156e34c0b1452293c9cf"
  ],
  "C610": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/review5/code/deps241.py",
    "9ea67514df1de7e1a78cb1fb770ecc7be6912567f5163dbae5ad2d474a4e3e60"
  ],
  "C4416": [
    "cl1328_wf_origin/nuplan_service241_import_pc01/short01/request_r2.sh",
    "e64a68a69e00119fca0cfe46620e0842865d651006976410e08e574fcb9678b5"
  ]
}
    order=pair(H/'P06_P09_SOFTWARE_30G.md','d6cd1cd4cd10039b32c92e86746c0728280ef9183c5a45af555eb582f398ca16','dba921a302bcca24c3f8da2cbb1d982d3ea7f5a3b8e970664085bc59acc5bb5e')
    f={}
    for k,(path,h) in bindings.items():
        eq('dispatch '+k,k+' | sha | T5\\'+path.replace('/','\\')+' | '+h in order,True)
        f[k]=pin(T/path,h)
    eq('role and common',len(f),25)
    for k,c in [('C8310','C8311'),('C8474','C8475'),('C8477','C8478'),('C8300','C8301'),('C8411','C8412')]:
        pair(T/bindings[k][0],bindings[k][1],bindings[c][1])
    for k,(path,h) in prior.items():
        f[k]=pin(T/path,h)
    eq('original local interface',len(prior),6)
    def show(k,cond):
        for i,s in enumerate(f[k].decode('utf-8-sig').splitlines(),1):
            if s.startswith('```claims'):break
            if cond(i,s):log(k,i,s[:480])
    for k in ('C8476','C8442','C8443','C8477'):
        show(k,lambda i,s:i<=18 or re.search('python|HOST|[Vv]ersion|EXE|BIN|PREFIX|[Pp]atch|[Ll]ock|[Aa]lias|verify|sha256|解释器|安装锁|强校验',s,re.I) is not None)
    show('C8411',lambda i,s:'P06' in s or '解释器' in s)
    show('C8310',lambda i,s:i==5)
    show('C8474',lambda i,s:8<=i<=15)
    show('C8300',lambda i,s:i in (12,13,14,18,20))
    show('C4810',lambda i,s:12<=i<=18)
    show('C4811',lambda i,s: i<=66)
    show('C9813',lambda i,s:i<=16 or 86<=i<=107)
    for key,number,met,err in [('C8450',12863,'C8451','C8452'),('C8223',12875,'C8224',None),('C8470',12885,'C8471','C8472')]:
        meta=json.loads(f[met])
        log('RAW META',met,len(f[met].splitlines()),{k:meta.get(k) for k in ('n','host','start','end','rc','request_sha256','stdout_sha256','stderr_sha256')})
        eq('issue',meta['n'],number)
        eq('site',meta['host'],'10.4.42.241')
        eq('return',meta['rc'],0)
        eq('saved stream',sha(f[key]),meta['stdout_sha256'])
        if err:
            eq('error length',len(f[err]),0)
            eq('error digest',sha(f[err]),meta['stderr_sha256'])
        log('RAW STREAM SHAPE',key,len(f[key]),len(f[key].splitlines()))
        if number==12875:
            x=json.loads(f[key])
            log('python fields', {k:x[k] for k in ('kind','host','reported','python','exe_sha256','loaded','release','authorization')})
        else:
            for i,line in enumerate(f[key].decode('utf-8-sig').splitlines(),1):
                log('SOFTWARE',key,i,line[:600])
    log('SCOPE named administrative inputs only. No outside source, invocation, activation, loading or scoring.')

with (Z/(Path(__file__).stem+'.txt')).open('x',encoding='utf-8') as out:
    eq('script before',sha(Path(__file__).read_bytes()),sys.argv[1])
    try:
        run()
    except BaseException:
        traceback.print_exc(file=out)
        raise
    finally: eq('script after',sha(Path(__file__).read_bytes()),sys.argv[1])
    log('RESULT: PASS')
