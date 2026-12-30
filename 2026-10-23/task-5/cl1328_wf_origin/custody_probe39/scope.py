"""Read named PC engineering inputs only. No original output, station or original executable run."""
from pathlib import Path
import ast,re,hashlib
t=Path('D:/Codex/2026-10-23/task-5')
d=Path(__file__).resolve().parent
a=t/'cl_mainline_coord_resume_20261226/takeover'
base='WF241_LOCAL_CUSTODY_TEST_20261228'
def check(s,x,y):
    print(s,'expected',x,'observed',y,file=f,flush=True)
    if type(x)!=type(y) or x!=y:raise SystemExit(2)
def pin(p,h):
    b=p.read_bytes()
    check(p.name+' path and bytes',True,p==p.resolve(strict=True) and hashlib.sha256(b).hexdigest()==h)
    return b.decode('utf8')
with (d/'records/scope.txt').open('x',encoding='utf8',newline='\n') as f:
    z='d1374d3f0dff7b40e3a4bc658c5a25ad834a502c6ef1c46de09eb97c119fe655'
    q=pin(a/(base+'.md'),z)
    r=pin(a/('CLAIMS_'+base+'.txt'),'ec465fcf11bc5be2ebb6e693cc314d7430a0521e55830f874c44110272caac03').splitlines()
    check('order','draft sha256 after fill: '+z,r[1])
    check('receipt','RESULT: PASS',r[-1])
    rows=re.findall(r'^(C\d+) \| sha \| T5\\(.+?) \| ([a-f0-9]{64})\s*$',q,re.M)
    check('receipt scope',16,len(rows))
    docs={}
    for k,p,h in rows:
        check(k+' receipt line',1,r.count(f'{k} sha {t/p} expected {h} | observed {h} | MATCH'))
        if k in ('C1925','C3303','C3341','C3342','C3343','C3344','C3345'):
            docs[k]=pin(t/p,h)
    check('software and PC original evidence pins',7,len(docs))
    check('prior handoff gate','RESULT: PASS',docs['C3342'].splitlines()[-1])
    check('prior simulation size',True,'memory scenarios expected 30 observed 30' in docs['C3345'])
    check('unbound adapter',True,'trusted_original_context_38(LOG)' in docs['C3343'] and 'def trusted_original_context_38' not in docs['C3344'])
    check('no native adapter in earlier flow',False,'NtCreateFile' in docs['C3344'])
    w=docs['C1925']
    lines=w.splitlines()
    for n,b in [(41,'LOG.iterdir()'),(48,'capture_output=True'),(51,"'timeout'"),(52,'stdout_sha256='),(54,'json.dumps(meta, indent=1)'),(55,"'index.jsonl', 'a'"),(56,'json.dumps(meta)'),(57,'sys.stderr.write'),(59,'return 0')]:
        check('original wrapper L'+str(n),True,b in lines[n-1])
    positions=sorted(x.lineno for x in ast.walk(ast.parse(w)) if isinstance(x,ast.Constant) and x.value=='index.jsonl')
    check('index path literal occurrences in this one source',[55],positions)
    check('planned narrow row',True,"PUBLIC=('n','host','start','end','rc')" in docs['C3344'])
    print('Shared index full meta appended. No reader contract established. No other project, account, index, actual log or historical stream inspected.',file=f)
