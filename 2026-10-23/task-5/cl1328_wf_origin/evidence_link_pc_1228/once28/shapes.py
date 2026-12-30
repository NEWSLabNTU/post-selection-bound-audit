"""Source layout for two independent candidate bodies. No historical log access."""
from pathlib import Path
from hashlib import sha256
import base64,zipfile,io,re,json
root=Path.cwd()
d=Path(__file__).resolve().parent
def sha(x):return sha256(x).hexdigest()
def check(k,a,b):
    print(k,'expected',a,'observed',b,file=o,flush=True)
    if a!=b:raise SystemExit('hold')
def source(name,b,patterns):
    for i,line in enumerate(b.decode('utf8').splitlines(),1):
        if any((lo<=i<=hi) for lo,hi in patterns) and line.strip():
            line=re.sub('[0-9a-f]{32,}','<bound>',line)
            print(name,i,line[:350],file=o)
with (d/'records/shapes.txt').open('x',encoding='utf8',newline='\n') as o:
    prefix='OLD_FOUR_ONCE_AND_WAYFORMER_SUMMARY_20261228'
    loc=root/'cl_mainline_coord_resume_20261226/takeover'
    order=(loc/(prefix+'.md')).read_bytes()
    rec=(loc/('CLAIMS_'+prefix+'.txt')).read_bytes()
    check('order','31ebce6867bc4f73ef89571a3591c3727e8ed34294de83bbb947fb6f3b436dfd',sha(order))
    check('receipt','1fc6862dd1b6852c0cb9561023542144d5ceb00f218df8aa804e5e5f9c9cb5c4',sha(rec))
    lines=rec.decode('utf8').splitlines()
    check('PASS','RESULT: PASS',lines[-1])
    check('draft','draft sha256 after fill: '+sha(order),lines[1])
    rows=re.findall(r'^(C\d+) \| sha \| T5\\(.+?) \| ([0-9a-f]{64})\s*$',order.decode('utf8'),re.M)
    check('text only',32,sum(lines.count(f'{k} sha {root/p} expected {h} | observed {h} | MATCH')==1 for k,p,h in rows))
    raw=(root/'cl1328_keyan10/wf/cpu28/inactive28.sh').read_bytes()
    check('software','7d25b56ae3a0da6c6955bec523323cea5781c0bbf08525e46ffd360930d82af2',sha(raw))
    b=base64.b64decode(raw.split(b"<<'STAGE24'")[1].splitlines()[1],validate=True)
    with zipfile.ZipFile(io.BytesIO(b)) as zip1:
        m=zip1.read('MANIFEST.json')
        check('two exact installer arguments',True,raw.splitlines()[25].endswith((sha(b)+' '+sha(m)).encode()))
        code=json.loads(zip1.read('wf24/WF21.json'))['code']
        for key,ranges in {'site24':[(1,30),(96,148)],'server23':[(24,58)],'cpu23':[(1,130)],
                           'control24':[(1,145)],'issuer24':[(18,81)],'hook24':[(1,160)]}.items():
            source(key,zip1.read('wf24/'+key+'.py'),ranges)
        with zipfile.ZipFile(io.BytesIO(zip1.read('wf24/WF21_tree.zip'))) as zip2:
            for key,ranges in {'supervisor':[(1,28),(234,282)],'operator_main':[(1,29)],'receipt':[(76,120)]}.items():
                name='wf16/'+key+'.py'
                source(key,zip2.read(name),ranges)
    # Source only: existing pure administrative acknowledgment program; not the envelope.
    b=(root/'cl1328_keyan10/wf/ack28.sh').read_bytes()
    check('ack','4df1ad380b06796e44d7ed8037712026d7762034b60ff6dc0da3292ddee5bc5e',sha(b))
    source('ack',b,[(1,26)])
    print('No research input or launch record opened.',file=o)
