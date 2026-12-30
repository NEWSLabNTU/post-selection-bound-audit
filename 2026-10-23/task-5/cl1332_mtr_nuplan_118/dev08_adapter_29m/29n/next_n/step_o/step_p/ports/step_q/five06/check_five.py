from pathlib import Path
import sys, hashlib, json, re, difflib, traceback
W=Path(__file__).resolve().parent
T=W.parents[8]
O=W.parents[3]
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
    import ast
    from datetime import datetime, timezone,timedelta
    p={
     "C7533": [
      "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/INSPECT_CL131_29Q.sh",
      "fc8c025f01d572e747f1f67244549d82ecb3d0ad2d85c2a600a8d83e9a3df373"
     ],
     "C7189": [
      "cl131_post_seed2_tools/phase_b/ssh_log.py",
      "a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"
     ],
     "C7534": [
      "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/HANDOFF_29Q.md",
      "4e8e474855bcb553be55e26b0d13fedbc2b1c9cd53502cee26e1fa4e58642bb4"
     ],
     "C7175": [
      "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/HANDOFF_29P.md",
      "b51dd88cf13b8db93a1cebd876cdbb9b06ac7fff028ffbb8c5a73acf375f584f"
     ],
     "C411": [
      "cl131_post_seed2_tools/tools/cl131/native_rows.py",
      "a0141efdc0fec21a4a3a21985e53b1d52af438e774cdf2974a772fe4d0f1a8aa"
     ],
     "C412": [
      "cl131_post_seed2_tools/tools/cl131/ledger.py",
      "45cecb1b2bd74d0e39a24aaf50555ab024e037bd3a7e542a0f1fb76a69df03f5"
     ],
     "C413": [
      "cl131_post_seed2_tools/tools/cl131/semantics.py",
      "ca3bd07a307617417c66ff6d2429ad6d857635db74de5358fd1eba8ea7ee6289"
     ],
     "C414": [
      "cl131_post_seed2_tools/tools/cl131/model_adapter.py",
      "24348af8c2644459982e3c190cc25e6d29945647fa66e6844fa6ebf80c461ccb"
     ],
     "C623": [
      "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/PLAN_29Q.md",
      "2d60c8eb0cb87640eda82c013f485709b193c27ffc483f6ead11fb8c19ab148f"
     ],
     "C624": [
      "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/CLAIMS_PLAN_29Q.txt",
      "2ad2e21ec27c4c00c574d8edaa78a5927918be852f61e8dd9505f79efef7c576"
     ],
     "C628": [
      "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/records/check_q.txt",
      "d8b0b3a8285fd2cabae42a034ca4f2a9d6217e15d2167c3705b021d6e18bbd63"
     ],
     "C5820": [
      "cl131_post_seed2_tools/SHA256SUMS_CL131_A.txt",
      "ec6f69150165caed2d30b78da4d294148d351ed0a305ef3af8638aff8a8a3dbd"
     ],
     "C7165": [
      "cl_mainline_coord_resume_20261226/takeover/records/release131_29p_source/cache_build.py",
      "fdafc9f08ac28cdb459d041a8a8957e7d470160f1f2f89702495473f49d6bea2"
     ]
    }
    plan=pair(T/p['C623'][0],p['C623'][1],p['C624'][1])
    for owner in ('C7534','C7175'):
        s=pin(T/p[owner][0],p[owner][1]).decode('utf-8-sig')
        for k in ('C411','C412','C413','C414','C7165','C5820'):
            eq(owner+' independent '+k,p[k][1] in s,True)
    test=pin(T/p['C628'][0],p['C628'][1]).decode('utf-8-sig')
    for i,line in enumerate(test.splitlines(),1):
        if len(line)<450:log('test',i,line)
    sums=pin(T/p['C5820'][0],p['C5820'][1]).decode('utf-8-sig').splitlines()
    req=pin(T/p['C7533'][0],p['C7533'][1])
    eq('help first',req.splitlines()[0],b'nvidia-smi --help >/dev/null || exit 69')
    rows=ast.literal_eval(req.decode().split('FILES = (',1)[1].split('\n)',1)[0].join(('(',')')))
    eq('ordered fixed names',[x[0] for x in rows],['cache_build.py','native_rows.py','ledger.py','semantics.py','model_adapter.py'])
    for (name,size,h),k in zip(rows,('C7165','C411','C412','C413','C414')):
        eq(name+' version',h,p[k][1])
        matches=[x for x in sums if 'tools/cl131/'+name in x and h in x]
        log('release',k,name,size,matches)
        eq(name+' A index',len(matches),1)
    eq('fixed five sizes',sum(x[1] for x in rows),45856)
    b=pin(T/p['C7189'][0],p['C7189'][1])
    path=T/p['C7533'][0]
    log('submit only',path,'length',len(req),'lines',len(req.splitlines()))
    base=(T/p['C7189'][0]).parent/'ssh_log'
    ids=sorted(int(x.name.split('_')[0]) for x in base.iterdir() if re.match(r'^\d+_',x.name))
    log('names for number only',ids[-5:],'next by number',max(ids)+1,'do not open other calls')
    log('Taipei clock',datetime.now(timezone(timedelta(hours=8))).isoformat(),'expected inside one hour of handover')
with (Z/(Path(__file__).stem+'.txt')).open('x',encoding='utf-8') as out:
    eq('script before',sha(Path(__file__).read_bytes()),sys.argv[1])
    try:
        run()
    except BaseException:
        traceback.print_exc(file=out)
        raise
    finally: eq('script after',sha(Path(__file__).read_bytes()),sys.argv[1])
    log('RESULT: PASS')
