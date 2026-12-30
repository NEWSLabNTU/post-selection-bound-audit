"""Read only the already pinned 81-member software package. Print referenced source
definitions and their static call graph. Never import, compile or execute those files."""
from pathlib import Path
import ast,base64,hashlib,io,json,re,zipfile
D=Path(__file__).resolve().parent
T=D.parents[2]
def compare(key,want,got):
    print(key,'expected',want,'observed',got,'MATCH' if want==got else 'HOLD',file=o,flush=True)
    if want!=got:raise SystemExit(2)
def allowed(s):
    return len(s)<340 and not re.search('/home/|/mnt/|credential|password|secret|private key|[a-z0-9+/]{90}|[0-9a-f]{27}',s,re.I)
def run():
    cold=(T/'cl1328_keyan10/wf/cpu28/inactive28.sh').read_bytes()
    compare('original software','7d25b56ae3a0da6c6955bec523323cea5781c0bbf08525e46ffd360930d82af2',hashlib.sha256(cold).hexdigest())
    with zipfile.ZipFile(io.BytesIO(base64.b64decode(cold.split(b"<<'STAGE24'")[1].splitlines()[1],validate=True))) as z:
        code=json.loads(z.read('wf24/WF21.json'))['code']
        tree=z.read('wf24/WF21_tree.zip')
    compare('members in software mapping',81,len(code))
    with zipfile.ZipFile(io.BytesIO(tree)) as z:
        chosen={'cl240_core':('ade_mm','gains','donor_pools'),'cl243_core':('three_level_mean','build_prior')}
        for mod,names in chosen.items():
            path='wf16/readers39/'+mod+'.py'
            b=z.read(path)
            compare(mod,code[path],hashlib.sha256(b).hexdigest())
            rows=b.decode().splitlines()
            for item in ast.parse(b).body:
                if isinstance(item,ast.FunctionDef) and item.name in names:
                    for i in range(item.lineno,item.end_lineno+1):
                        if allowed(rows[i-1]):print(mod,i,rows[i-1],file=o)
    print('RESULT: PASS',file=o)
if __name__=='__main__':
    with (D/'records/deps.txt').open('x',encoding='utf8',newline='\n') as o:run()
