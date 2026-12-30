"""Source locations only. Read named software; do not execute the enclosed modules."""
from pathlib import Path
import ast,io,zipfile,hashlib,json,base64,re
D=Path(__file__).resolve().parent
T=D.parents[1]
files=[["cl1329_keyan11/deep_1225/deep_02.py","72d391a8c26648bb85158ccc1751d09b123055fd6637fc17a91eb476516cf5e2"],["cl1328_keyan10/wf/cpu28/inactive28.sh","7d25b56ae3a0da6c6955bec523323cea5781c0bbf08525e46ffd360930d82af2"],["cl1329_keyan11/deep_1225/sec4/deep_sec4_01.py","e441bec0d7a96128c22b547147cb01e51491ba190ac3eb5081b2a6ecaf29d5e0"]]
sha=lambda b:hashlib.sha256(b).hexdigest()
def check(k,want,got):
    print(k,'expected',want,'observed',got,'MATCH' if want==got else 'HOLD',file=o,flush=True)
    if want!=got:raise SystemExit(2)
def raw(i):
    p,h=files[i]
    b=(T/p).read_bytes()
    check(p,h,sha(b))
    return b
def literal(b,key):
    for x in ast.parse(b).body:
        if isinstance(x,ast.Assign) and getattr(x.targets[0],'id',None)==key:
            return ast.literal_eval(x.value)
def locate():
    deep,cold,s4=map(raw,range(3))
    with zipfile.ZipFile(io.BytesIO(base64.b64decode(cold.split(b"<<'STAGE24'")[1].splitlines()[1],validate=True))) as z:
        code=json.loads(z.read('wf24/WF21.json'))['code']
        tree=z.read('wf24/WF21_tree.zip')
    with zipfile.ZipFile(io.BytesIO(tree)) as z:
        for k in ('receipts','adapter','physical','readers39/features','readers39/features_v1','readers39/cache_build','readers39/cl244_core','readers39/native','readers39/independent','readers39/common'):
            f='wf16/'+k+'.py'
            b=z.read(f)
            check(k+' in original mapping',True,sha(b)==code[f])
            if k=='receipts':
                pin=literal(b,'F_PIN')
                check('original F pin is a digest',True,isinstance(pin,str) and len(pin)==64)
                print('software constants only: F pin agrees',literal(deep,'WF_F_PIN')==pin,file=o)
            if k=='physical':
                print('original action cache pin defined',isinstance(literal(b,'CI'),str),file=o)
            sections={'adapter':[(8,11)],'readers39/native':[(28,47),(70,81),(128,139)],
                      'readers39/independent':[(216,245)],'readers39/features_v1':[(1,240)]}.get(k,[])
            for fn in ast.parse(b).body:
                if isinstance(fn,ast.FunctionDef) and fn.name in ('ego_features','s0_summary','scenario_fold','finite'):
                    sections.append((fn.lineno,fn.end_lineno))
            for i,line in enumerate(b.decode().splitlines(),1):
                if not any(lo<=i<=hi for lo,hi in sections):continue
                if re.search('/home/|/mnt/|credential|password|secret|[a-f0-9]{28}',line,re.I):continue
                print(k,i,line,file=o)
    print('RESULT: PASS',file=o)
if __name__=='__main__':
    with (D/'records/feature_source.txt').open('x',encoding='utf8',newline='\n') as o:locate()
