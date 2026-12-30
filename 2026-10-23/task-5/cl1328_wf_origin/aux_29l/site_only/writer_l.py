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
    wanted=('reduced','output','intake','parent','origin','receipts','caller',
            'readers39/main','readers39/joint','readers39/native','item7','readers39/item7',
            'reader','bound','private_store','entry27')
    with zipfile.ZipFile(io.BytesIO(data)) as archive:
        for mod in wanted:
            name='wf16/'+mod+'.py'
            if name not in code:
                print('not in software manifest as',name,file=out)
                continue
            b=archive.read(name)
            eq(name,code[name],hashlib.sha256(b).hexdigest())
            for i,line in enumerate(b.decode('utf-8').splitlines(),1):
                if not line.strip():continue
                if mod in ('reduced','output','intake','item7','readers39/item7','readers39/native') or re.search(
                  r'def |duals|readback|recei|\.bin|commit|stage_|verify|b7|gates?|reduced|arms|sha\(|private|[sS]eed|nR|slots|action|outs|items\(',line):
                    line=re.sub(r'/(?:home|mnt|data|tmp|media|opt|srv|work|root|vol)[^"\'\s]*','/<loc>',line)
                    line=re.sub(r'[a-fA-F0-9]{20,}','<pin>',line)
                    if len(line)<300:print(mod,i,line,file=out)
with (D/'records/writer_l.txt').open('x',encoding='utf-8',newline='\n') as out:
    b=(T/P).read_bytes()
    eq('ordinary installer',SHA,hashlib.sha256(b).hexdigest())
    blob=b.split(b"<<'STAGE24'")[1].splitlines()[1]
    with zipfile.ZipFile(io.BytesIO(base64.b64decode(blob,validate=True))) as wrapper:
        code=json.loads(wrapper.read('wf24/WF21.json'))['code']
        data=wrapper.read('wf24/WF21_tree.zip')
    eq('original software members',81,len(code))
    inspect(data,code)
print('WF static software only')
