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
    with zipfile.ZipFile(io.BytesIO(data)) as archive:
        for mod in ('supervisor','readers39/dual','readers39/native','reader39','readers39/independent','readers39/main','contrast','gain20','caller','site_calls','operator_main'):
            name='wf16/'+mod+'.py'
            if name not in code:continue
            b=archive.read(name)
            eq(name,code[name],hashlib.sha256(b).hexdigest())
            lines=b.decode().splitlines()
            for i,line in enumerate(lines,1):
                if mod=='supervisor' and (90<=i<=134 or 192<=i<=212) or mod=='readers39/dual' and i<60 or mod=='readers39/native' and 71<=i<=90 or mod=='readers39/main' and 34<=i<=55 or mod=='contrast' and i<49 or re.search(r'dual|seed=int|m\.shape|reduced=|\.gate\b|\.item4\b',line):
                    line=re.sub(r'/(?:home|mnt|data|tmp|media|opt|srv|work|root|vol)[^"\'\s]*','/<loc>',line)
                    print(mod,i,re.sub(r'[a-fA-F0-9]{20,}','<pin>',line)[:210],file=out)
with (D/'records/pointer_l.txt').open('x',encoding='utf-8',newline='\n') as out:
    b=(T/P).read_bytes()
    eq('ordinary installer',SHA,hashlib.sha256(b).hexdigest())
    blob=b.split(b"<<'STAGE24'")[1].splitlines()[1]
    with zipfile.ZipFile(io.BytesIO(base64.b64decode(blob,validate=True))) as wrapper:
        code=json.loads(wrapper.read('wf24/WF21.json'))['code']
        data=wrapper.read('wf24/WF21_tree.zip')
    eq('original software members',81,len(code))
    inspect(data,code)
print('WF static software only')
