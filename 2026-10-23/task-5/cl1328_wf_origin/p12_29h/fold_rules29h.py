"""Read only the already pinned 81-member software package. Print referenced source
definitions and their static call graph. Never import, compile or execute those files."""
from pathlib import Path
import ast,base64,hashlib,io,json,re,zipfile
D=Path(__file__).resolve().parent
T=D.parents[1]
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
        focus={'analysis_core':[(21,66)],'cl243_core':[(15,61)],'cl245_core':[(17,28),(42,62)],
               'cl253_core':[(108,124)],'cl259_core':[(44,51),(265,284)],
               'native':[(115,117)],'cl244_core':[(14,20)],'cl248_core':[(14,46)],
               'items18_k31':[(1,4)]}
        for key,spans in focus.items():
            name='wf16/readers39/'+key+'.py'
            b=z.read(name)
            compare(name,code[name],hashlib.sha256(b).hexdigest())
            if key=='items18_k31':
                for fn in ast.parse(b).body:
                    if isinstance(fn,ast.FunctionDef) and fn.name in ('usability_gate','cl197_bootstrap'):
                        spans.append((fn.lineno,fn.end_lineno))
            for n,s in enumerate(b.decode().splitlines(),1):
                if s.strip() and allowed(s) and any(a<=n<=b for a,b in spans):
                    print(key,n,s,file=o)
    print('RESULT: PASS',file=o)
if __name__=='__main__':
    with (D/'records/fold_rules.txt').open('x',encoding='utf8',newline='\n') as o:run()
