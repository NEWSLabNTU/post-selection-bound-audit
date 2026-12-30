from pathlib import Path
from hashlib import sha256
import sys,os,subprocess
d=Path(__file__).resolve().parent
root=d.parents[2]
def ck(label,got,want):
    print(label,'observed',got,'expected',want,flush=True)
    if got!=want:raise ValueError(label)
def h(p):return sha256(p.read_bytes()).hexdigest()
def pair(p,a,b):
    r=p.with_name('CLAIMS_'+p.stem+'.txt')
    ck(p.name,h(p),a)
    ck(r.name,h(r),b)
    lines=r.read_text(encoding='utf-8-sig').splitlines()
    ck('binding',lines[1],'draft sha256 after fill: '+a)
    ck('tail',lines[-1],'RESULT: PASS')
def inputs():
    pair(d.parent/'P12_NDP_DENSE_ADAPTERS_29M.md','dd9375130665e3c858ac7893c4f5f24e55c783c069008f5be079e30ced99457a','d88804eb81760a6c0829665c67e1bbefa63b0ae0d20d2fbf51fe8dd30c0ea3cb')
    pair(root/'cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/HANDOFF_NDP_P12_29M.md','99aac36bb0cdda158c9417a7cfb7370dde9159b729ce1037f6b0a26726ca2498','ad3eff1faa6b59c363361512c77392790bcbb11d11deed8ad89486b470ad15c9')
def review(stem,digest):
    gate=root/'cl958_reviewer_tools_v6/r3/commit_gate.py'
    rules=gate.with_name('review_rules.py')
    p=d/(stem+'.md')
    r=d/('CLAIMS_'+stem+'.txt')
    ck('new receipt',r.exists(),False)
    def seal():
        ck('gate',h(gate),'784c7b284d939d2d28f229facfa4ef73380ae7f1ba7b102e7cb6089dbc89f7bb')
        ck('rules',h(rules),'1a5619430481ab2c33276627fd92fc6fc59783b99a152a14a775e8ce61afa505')
        ck('draft',h(p),digest)
    seal()
    env=dict(os.environ,T5_ROOT=str(root),PYTHONDONTWRITEBYTECODE='1',PYTHONUTF8='1')
    cmd=[sys.executable,'-B','-X','utf8',str(gate),str(p),'--expect-sha',digest]
    print('command',cmd,flush=True)
    run=subprocess.run(cmd,cwd=gate.parent,env=env)
    seal()
    ck('v6',run.returncode,0)
    lines=r.read_text(encoding='utf-8-sig').splitlines()
    ck('binding',lines[1],'draft sha256 after fill: '+digest)
    ck('tail',lines[-1],'RESULT: PASS')
    print('receipt',h(r))
if sys.argv[1:]==['inputs']:inputs()
elif len(sys.argv)==3 and sys.argv[1]=='HANDOFF_F029_STAGE_29M':review(*sys.argv[1:])
else:raise ValueError('mode')

