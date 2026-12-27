"""Document gate receipts only. No scientific implementation or data operations."""
import hashlib,os,re,subprocess,sys
from pathlib import Path
D=Path(__file__).resolve().parent
T=D.parents[2]
tools=[["cl958_reviewer_tools_v6/r3/commit_gate.py","784c7b284d939d2d28f229facfa4ef73380ae7f1ba7b102e7cb6089dbc89f7bb"],["cl958_reviewer_tools_v6/r3/review_rules.py","1a5619430481ab2c33276627fd92fc6fc59783b99a152a14a775e8ce61afa505"]]
drafts=[["STEP1_WOMD_R5_20261226.md","ec87f7ca30353ac57e4e168922694e7312d3892ccd23a53150124ecd7b8f4e8f"],["ACCEPTANCE_PLAN_WOMD_R5_20261226.md","aafa7ec94126fe6ad1a51b7ee8d7db04ca481bb5032b3c4b143ea51c058a3436"],["B3_CROSSWALK_20261226.md","e5f9c68d0d85828d6aea0ae58a901362e712ba4895733a45105fcd1cb3d960e0"]]
def verify(label,observed,expected):
    print(label,'observed',observed,'expected',expected,flush=True)
    if observed!=expected: raise SystemExit(1)
def h(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()
def source_check():
    for p,x in tools:verify(p,h(T/p),x)
source_check()
for name,digest in drafts:
    p=D/name
    out=p.with_name('CLAIMS_'+p.stem+'.txt')
    verify('file before '+name,h(p),digest)
    verify('new receipt '+out.name,out.exists(),False)
    if name.startswith('ACCEPTANCE_PLAN_'):
        ids=re.findall(r'^\| (\d+) \| p\d\d\.py 未写，待定 \|',p.read_text(encoding='utf8'),flags=re.M)
        verify('paper properties in order',ids,list(map(str,range(1,16))))
    env=dict(os.environ,T5_ROOT=str(T),PYTHONDONTWRITEBYTECODE='1',PYTHONIOENCODING='utf-8')
    result=subprocess.run([sys.executable,'-B','-X','utf8',str(T/tools[0][0]),str(p),'--expect-sha',digest],
                          cwd=T,env=env,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
    print(result.stdout.decode('utf-8','replace'),end='',flush=True)
    verify('original v6 rc '+name,result.returncode,0)
    verify('file after '+name,h(p),digest)
    lines=out.read_text(encoding='utf8').splitlines()
    verify('after fill '+name,lines[1],'draft sha256 after fill: '+digest)
    verify('flags '+name,lines[-2],'flags: 0')
    verify('last '+name,lines[-1],'RESULT: PASS')
    print('EVIDENCE',name,h(p),out.name,h(out),lines[2],flush=True)
source_check()
print('Paper-only review of three documents finished. No research execution.')
