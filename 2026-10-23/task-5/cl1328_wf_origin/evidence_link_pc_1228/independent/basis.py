"""New static field review only. No old session, stream or runtime import."""
import base64, io, hashlib, json, re, zipfile
from pathlib import Path
T = Path.cwd()
D = Path(__file__).resolve().parent
A = T/'cl_mainline_coord_resume_20261226/takeover'
ORDER = 'WF_WOMD_INDEPENDENT_PART_PC_20261228'
def sha(x):
    return hashlib.sha256(x).hexdigest()
def log(*x):
    print(*x,file=fp,flush=True)
def require(name, expected, got):
    log(name,'expected',expected,'observed',got)
    if expected != got:
        raise SystemExit('HOLD '+name)
def check():
    ob=(A/(ORDER+'.md')).read_bytes()
    rc=(A/('CLAIMS_'+ORDER+'.txt')).read_bytes()
    require('order','f1d8125a1b5f67359e20bb43762bce9e37b7de3b4b0f0958c486292c2d48107b',sha(ob))
    require('companion','9226d9b84601e03a2d7b8ff3a66d90d3b6056f44d953fb71890e67615506fe10',sha(rc))
    rows=rc.decode('utf8').splitlines()
    require('last','RESULT: PASS',rows[-1])
    require('draft','draft sha256 after fill: '+sha(ob),rows[1])
    refs={n:(p,h) for n,p,h in re.findall(r'^C(\d+) \| sha \| T5\\(.+?) \| ([a-f0-9]{64})\s*$',ob.decode('utf8'),re.M)}
    require('receipt text only',14,sum(rows.count(f'C{n} sha {T/p} expected {h} | observed {h} | MATCH')==1 for n,(p,h) in refs.items()))
    p,h=refs['2912']
    require('C2912 path',r'cl1328_keyan10\wf\cpu28\inactive28.sh',p)
    raw=(T/p).read_bytes()
    require('C2912 source',h,sha(raw))
    # Exact code-only paths established in preceding origin report. No other members expanded.
    blob=base64.b64decode(raw.split(b"<<'STAGE24'")[1].splitlines()[1],validate=True)
    names=('output','item7','readers39/native','readers39/joint','readers39/common','supervisor',
           'operator_main','parent','intake','readers39/main','reduced','readers39/analysis_core')
    with zipfile.ZipFile(io.BytesIO(blob)) as big:
        layout=json.loads(big.read('wf24/WF21.json'))['code']
        with zipfile.ZipFile(io.BytesIO(big.read('wf24/WF21_tree.zip'))) as z:
            for name in names:
                path='wf16/'+name+'.py'
                if path not in layout or path not in z.namelist():
                    log(name,'not named in both sources, unresolved');continue
                code=z.read(path)
                require(name+' local program vs map',True,sha(code)==layout[path])
                for i,t in enumerate(code.decode('utf8').splitlines(),1):
                    if not t.strip():continue
                    if name in ('readers39/analysis_core','readers39/common','readers39/main','operator_main','intake','parent','reduced','supervisor') and not re.search(r'commit|def |files|previous|seed|exit|member|plan|pack|claim|verified|\.T[1-4]|frozen|gate|core|SUPPLEMENT|reserved|code_sha|sha\(',t,re.I):continue
                    t=re.sub(r'\b[a-f0-9]{20,}\b','<fixed>',t)
                    t=re.sub(r'/(?:home|mnt|root|data|media|opt|srv)/[^ \t\'"]+','<path>',t)
                    log(name,i,t.rstrip()[:320])
    log('END public code only, no deployment claim.')
if __name__=='__main__':
    with (D/'records/producer.txt').open('x',encoding='utf8',newline='\n') as fp:
        check()
