"""Inspect named members of the bound original software package; never run it."""
import base64,hashlib,io,json,re,zipfile
from pathlib import Path
D=Path(__file__).resolve().parent
T=D.parents[2]
P='cl1328_keyan10/wf/cpu28/inactive28.sh'
SHA='7d25b56ae3a0da6c6955bec523323cea5781c0bbf08525e46ffd360930d82af2'
def eq(label,expected,got):
    print(label,'expected',expected,'observed',got,'MATCH' if expected==got else 'HOLD',file=out,flush=True)
    if expected!=got: raise SystemExit(2)

def inspect(data,code):
    pattern=re.compile(r'\bitem4\b|\.duals\b|def (verified_stage_exit|bind_private_exit_member|private_stage)|[Cc][Oo][Mm][Mm][Ii][Tt].*\[.files|\.files\[|files=.?.*files|REDUCED[.]bin|X\.frames|def .*frames|s\.frames')
    with zipfile.ZipFile(io.BytesIO(data)) as archive:
        for name in code:
            if not name.startswith('wf16/') or not name.endswith('.py'):continue
            if name in {'wf16/reduced.py','wf16/output.py','wf16/intake.py'}:continue
            b=archive.read(name)
            hits=[]
            body=b.decode('utf-8').splitlines()
            for i,line in enumerate(body,1):
                if pattern.search(line) or name=='wf16/parent.py' and 92<=i<=141:
                    hits.extend(range(i,min(len(body)+1,i+(18 if 'def verified_stage_exit' in line else 2))))
            if hits:
                eq(name,code[name],hashlib.sha256(b).hexdigest())
                for i in sorted(set(hits)):
                    line=re.sub(r'/(?:home|mnt|data|tmp|media|opt|srv|work|root|vol)[^"\'\s]*','/<loc>',body[i-1])
                    print(name[5:],i,re.sub(r'[a-fA-F0-9]{20,}','<pin>',line)[:220],file=out)
with (D/'records/trace_l.txt').open('x',encoding='utf-8',newline='\n') as out:
    b=(T/P).read_bytes()
    eq('ordinary installer',SHA,hashlib.sha256(b).hexdigest())
    blob=b.split(b"<<'STAGE24'")[1].splitlines()[1]
    with zipfile.ZipFile(io.BytesIO(base64.b64decode(blob,validate=True))) as wrapper:
        code=json.loads(wrapper.read('wf24/WF21.json'))['code']
        data=wrapper.read('wf24/WF21_tree.zip')
    eq('original software members',81,len(code))
    inspect(data,code)
print('WF static software only')
