"""Source-to-source bindings. Only preapproved public software is parsed."""
from pathlib import Path
from hashlib import sha256
from base64 import b64decode
import ast, json, re, zipfile, io

d=Path(__file__).resolve().parent
t=d.parents[1]
def digest(b):
    return sha256(b).hexdigest()
def eq(label,want,seen):
    print(label,"expected",want,"observed",seen,file=out,flush=True)
    if want != seen:
        raise SystemExit(2)
def literal(b,key):
    for node in ast.parse(b).body:
        if isinstance(node,ast.Assign) and any(getattr(x,'id','')==key for x in node.targets):
            return ast.literal_eval(node.value)
    return None

with (d/'records/trace.txt').open('x',encoding='utf8',newline='\n') as out:
    paths=[["cl1328_wf_origin/grant28.py","78860cbb12665c2dd04b5a98c8534b1432338d62aa5200083d927d10b957b9cb"],["cl1328_keyan10/wf/cpu28/inactive28.sh","7d25b56ae3a0da6c6955bec523323cea5781c0bbf08525e46ffd360930d82af2"],["cl1328_keyan10/wf/dispatch28.sh","0b60257a609730e9dde2bc145c2d800f0efe1b493349248b08a401117cd31380"],["cl1328_keyan10/wf/ack28.sh","4df1ad380b06796e44d7ed8037712026d7762034b60ff6dc0da3292ddee5bc5e"]]
    def read(k):
        nm,h=paths[k]
        b=(t/nm).read_bytes()
        eq('public '+Path(nm).name,h,digest(b))
        return b
    grant,cold,dispatch,ack=map(read,range(4))
    lines=dispatch.splitlines()
    def body(n):
        return b64decode(lines[n-1],validate=True)
    # Dispatch contains a separate event. Never decode its body or any live record.
    table={x.split()[-1].lstrip('*').removeprefix('./'):x.split()[0] for x in body(30).decode().splitlines() if x.strip()}
    eq("dispatch 29-33 checked code list pin",True,digest(body(30)).encode() in lines[31])
    for n,key in [(12,'handler27.py'),(15,'receive27.py'),(18,'grant28.py'),(24,'invoke.py'),(27,'wait.sh')]:
        eq('dispatch name '+str(n),True,b'> '+key.encode()+b' ' in lines[n-2])
        eq('listed '+key,True,table.get(key)==digest(body(n)))
    eq('embedded grant vs own program',True,body(18)==grant)
    eq('parent REC vs embedded receiver',True,literal(body(12),'REC')==digest(body(15)))
    eq('receiver checks handler/receiver',True,b"use['receiver']==receiver and use['handler']==handler" in body(15))
    eq('ack 20-24 stage gives step positions',True,b"out['steps']" in ack)
    data=b64decode(cold.split(b"<<'STAGE24'")[1].splitlines()[1],validate=True)
    with zipfile.ZipFile(io.BytesIO(data)) as z:
        man=z.read('MANIFEST.json')
        descriptor=z.read('wf24/WF21.json')
        code=json.loads(descriptor)['code']
        tree=digest((json.dumps(code,sort_keys=True,separators=(',',':'),allow_nan=False)+'\n').encode())
        eq("dispatch receiver MAN vs cold MANIFEST",True,literal(body(15),'MAN')==digest(man))
        eq("dispatch grant MAP vs cold descriptor",True,literal(body(18),'MAP')==digest(descriptor))
        eq("dispatch grant TREE vs sanctioned code mapping",True,literal(body(18),'TREE')==tree)
        with zipfile.ZipFile(io.BytesIO(z.read('wf24/WF21_tree.zip'))) as w:
            for f in ('physical','same_pass','paired_r3','reduced','output','supervisor','operator_main','parent'):
                name='wf16/'+f+'.py'
                eq('linked ordinary member '+f,True,digest(w.read(name))==code[name])
    print("Mapping only. No event, no receiver invocation, no proof of historical execution.",file=out)
    print("RESULT: PASS",file=out)
