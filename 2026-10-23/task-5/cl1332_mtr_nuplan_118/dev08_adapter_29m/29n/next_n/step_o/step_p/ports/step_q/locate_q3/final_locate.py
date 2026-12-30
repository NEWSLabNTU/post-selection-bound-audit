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
    from datetime import datetime, timezone, timedelta
    import ast
    p={
     "C9710": [
      "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/check_q3.py",
      "f43fceb582bb19a9eed13de010f2cf14a625b853b7914e735506c04a5a9d49e0"
     ],
     "C9711": [
      "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/PLAN_Q3.md",
      "70bb4dbf2a30b92365701cb48444fb69b7559079b67ed6f761d72dfeb2b68ae5"
     ],
     "C9712": [
      "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/CLAIMS_PLAN_Q3.txt",
      "a8392ce7a0df6549cec9bd1fb6f1c3845954c38491de00030b8a0ea6b5cb6b21"
     ],
     "C7598": [
      "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/LOCATE_CL131_29Q3.sh",
      "6e6fc98aa6c2df14aafb92b50e547db6fdcc6fc2a4bf2f757d0e9feca140916f"
     ],
     "C7189": [
      "cl131_post_seed2_tools/phase_b/ssh_log.py",
      "a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"
     ],
     "C7601": [
      "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/records/check_q3.txt",
      "13e81fea830447ff40332dc58531bd74aad917796c18cea697cbc2ffa4e75495"
     ],
     "C7533": [
      "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/INSPECT_CL131_29Q.sh",
      "fc8c025f01d572e747f1f67244549d82ecb3d0ad2d85c2a600a8d83e9a3df373"
     ],
     "C5820": [
      "cl131_post_seed2_tools/SHA256SUMS_CL131_A.txt",
      "ec6f69150165caed2d30b78da4d294148d351ed0a305ef3af8638aff8a8a3dbd"
     ]
    }
    def get(k): return pin(T/p[k][0],p[k][1])
    plan=pair(T/p['C9711'][0],p['C9711'][1],p['C9712'][1])
    for i,r in enumerate(plan.splitlines(),1):
        if ' | ' not in r and not r.startswith('SUPERSEDED'):log('plan',i,r)
    get('C9710')
    t=get('C7601').decode('utf-8-sig').splitlines()
    eq('prior last',t[-1],'RESULT: PASS')
    eq('actual original positive','POS complete frame observed= (0,' in t[59],True)
    eq('changed criterion rejected',t[54],'NEG changed threshold observed= False expected= False')
    old=get('C7533')
    sums=get('C5820').decode('utf-8-sig').splitlines()
    get('C7189')
    b=get('C7598')
    def items(b):return ast.literal_eval(b.decode().split('FILES = (',1)[1].split('\n)',1)[0].join(('(',')')))
    files=items(b)
    eq('same five',files,items(old))
    eq('first line',b.splitlines()[0],b'nvidia-smi --help >/dev/null || exit 69')
    eq('line count',len(b.splitlines()),76)
    for name,size,h in files:
        eq(name+' A',sum(h in x and 'tools/cl131/'+name in x for x in sums),1)
        for cause in ['LENGTH','EARLY_EOF','TRAILING','SHA256']:
            row=repr((73,('MT241-Q3 STOP '+name+' '+cause+'\n').encode()))
            eq(name+' '+cause,sum('observed= '+row+' expected= '+row in x for x in t),1)
    base=(T/p['C7189'][0]).parent/'ssh_log'
    ids=sorted(int(x.name.split('_')[0]) for x in base.iterdir() if re.match(r'^\d+_',x.name))
    log('log directory names only',ids[-5:],'next by number',max(ids)+1)
    log('ONE APPROVED', 'python -B cl131_post_seed2_tools/phase_b/ssh_log.py 10.4.42.241 --script',T/p['C7598'][0],'--timeout 90')
    log('Taipei clock',datetime.now(timezone(timedelta(hours=8))).isoformat(),'expected in original 60 minute handoff')
    eq('unchanged request',sha((T/p['C7598'][0]).read_bytes()),p['C7598'][1])
with (Z/(Path(__file__).stem+'.txt')).open('x',encoding='utf-8') as out:
    eq('script before',sha(Path(__file__).read_bytes()),sys.argv[1])
    try:
        run()
    except BaseException:
        traceback.print_exc(file=out)
        raise
    finally: eq('script after',sha(Path(__file__).read_bytes()),sys.argv[1])
    log('RESULT: PASS')
