"""PC-only. Read named code, never decode an event, never execute an embedded program."""
from pathlib import Path
from hashlib import sha256
from base64 import b64decode
import io, zipfile, json, ast, re, traceback

D=Path(__file__).resolve().parent
T=D.parents[1]
paths={"20":["cl1328_wf_origin/evidence_link_pc_1228/once28/admin_once.sh","600d584fde48b2378b70ff16a5f892e81bebf3a963129b0ad21a7376866f3622"],"25":["cl1328_wf_origin/grant28.py","78860cbb12665c2dd04b5a98c8534b1432338d62aa5200083d927d10b957b9cb"],"26":["cl1328_keyan10/wf/cpu28/inactive28.sh","7d25b56ae3a0da6c6955bec523323cea5781c0bbf08525e46ffd360930d82af2"],"27":["cl1328_keyan10/wf/dispatch28.sh","0b60257a609730e9dde2bc145c2d800f0efe1b493349248b08a401117cd31380"]}
def digest(b):
    return sha256(b).hexdigest()

def check(k,want,seen):
    same=want==seen
    print(k,'expected',want,'observed',seen,'MATCH' if same else 'HOLD',file=o,flush=True)
    if not same:
        raise SystemExit(2)

def read(i):
    path,h=paths[str(i)]
    data=(T/path).read_bytes()
    check('C'+str(i)+' program SHA agrees',True,digest(data)==h)
    return data

def literal(raw,name):
    for stmt in ast.parse(raw).body:
        if isinstance(stmt,ast.Assign) and any(getattr(t,'id','')==name for t in stmt.targets):
            return ast.literal_eval(stmt.value)
    return None

def excerpts(label,raw,pat,lo=1,hi=None):
    for n,s in enumerate(raw.decode('utf8').splitlines(),1):
        if n<lo or (hi is not None and n>hi) or not re.search(pat,s):
            continue
        if len(s)>276 or re.search('credential|password|secret|token|/home/|/mnt/|PRIVATE KEY|[A-Za-z0-9+/]{100}',s,re.I):
            continue
        s=re.sub(r'[a-fA-F0-9-]{20,}','<pin>',s)
        print('code',label,n,s.strip(),file=o)

def run():
    adm=read(20).split(b"<<'WF28_ONLY'\n",1)[1].split(b'\nWF28_ONLY',1)[0]
    grant=read(25)
    cold=read(26)
    # Same fixed original software line numbers as locator28j. The event stays opaque.
    lines=read(27).splitlines()
    handler,recv,wait=[b64decode(lines[n-1],validate=True) for n in (12,15,27)]
    archive=b64decode(cold.split(b"<<'STAGE24'")[1].splitlines()[1],validate=True)
    installer=b64decode(cold.split(b"<<'INSTALLER24'")[1].splitlines()[1],validate=True)
    with zipfile.ZipFile(io.BytesIO(archive)) as z:
        man=z.read('MANIFEST.json')
        layout=z.read('wf24/WF21.json')
        tree=z.read('wf24/WF21_tree.zip')
        hook=z.read('wf24/hook24.py')
        cpu=z.read('wf24/cpu23.py')
    mapped=json.loads(layout)['code']
    canonical=(json.dumps(mapped,sort_keys=True,separators=(',',':'),allow_nan=False)+'\n').encode()
    check("previous installation rule vs archive",True,literal(adm,'ARCHIVE')==digest(archive))
    check("previous installation rule vs manifest",True,literal(adm,'MANIFEST')==digest(man))
    # Report the precise kind of TREE separately. The referenced installation code defines its meaning.
    print('TREE observations by representation (no value exported)',file=o)
    for kind,body in [('ordered-map',canonical),('layout',layout),('software-archive',tree)]:
        print('tree candidate',kind,'comparison only',digest(body)==literal(adm,'TREE'),file=o)
    check("program count in WF21 mapping",81,len(mapped))
    check("manifest literal at receiver vs previous installation rule",True,
          literal(recv,'MAN')==literal(adm,'MANIFEST'))
    check("private query source has no specific dispatcher handler byte pin",False,digest(handler).encode() in adm)
    check("private query source has no specific receiver byte pin",False,digest(recv).encode() in adm)
    check("same operator ID referenced in grant and original operator test",True,
          isinstance(literal(adm,'THREAD'),str) and literal(adm,'THREAD').encode() in grant)
    # Restrict source projection to the handshake and administrative writes. The records themselves are never taken.
    excerpts('installer',installer,r"manifest|archive|prepared|tree|WF21|site=")
    excerpts('hook24',hook,r'WF21|manifest|prepared|tree|register|parent|ack|claim|receiver|sha\(|accept|save\(|registration|handler|\.json|\.original|exit')
    excerpts('cpu23',cpu,r'WF21|manifest|prepared|tree|register|parent|ack|claim|receiver|sha\(|accept|save\(|registration|handler|\.json|\.original|exit')
    excerpts('handler',handler,r'handler|exec\(|registration|REC|parent|\.py|approved|return ')
    excerpts('receiver',recv,r'.',132,205)
    excerpts('wait',wait,r'closed|parent|bound|rc|wait|accept|invoke|recipient')
    with zipfile.ZipFile(io.BytesIO(tree)) as w:
        for name,pat,lo,hi in [('output',r'_member\(|stage_private|private_stage|_save\(|checked\(|restore\(|\.files|receipt',20,145),
                              ('reduced',r'.',56,75),
                              ('supervisor',r'code|plan|commit|validated\(|qualification|\.files|previous|role|prelog|member',108,281),
                              ('physical',r'open_f|projection|CACHE|history|F_bytes|source|slots|outside|prediction|stream\(',13,144)]:
            k='wf16/'+name+'.py'
            v=w.read(k)
            check("projected code "+name+" is a mapped member",True,digest(v)==mapped[k])
            excerpts(name,v,pat,lo,hi)
    print('RESULT: PASS',file=o)
if __name__=='__main__':
    with (D/'records/origin.txt').open('x',encoding='utf8',newline='\n') as o:
        try:
            run()
        except Exception:
            traceback.print_exc(file=o)
            raise
