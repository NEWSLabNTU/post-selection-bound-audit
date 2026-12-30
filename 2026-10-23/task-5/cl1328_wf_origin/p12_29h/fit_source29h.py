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
        for f in sorted(code):
            if not (f.startswith('wf16/readers39/') or f in
                    {'wf16/'+s+'.py' for s in ('caller','site_calls','ingress','output','site','parent','bridge','bound','operator_main','origin','inputs','cursor','contrast')}):continue
            b=z.read(f)
            compare(f,code[f],hashlib.sha256(b).hexdigest())
            name=f.split('/')[-1][:-3]
            rows=b.decode().splitlines()
            nodes=list(ast.walk(ast.parse(b)))
            for fn in nodes:
                if not isinstance(fn,ast.FunctionDef):continue
                print('function',name,fn.name,fn.lineno,fn.end_lineno,file=o)
            complete=name in ('cl298_core','independent','main','native','dual','features','cl244_core','common')
            chosen=set()
            for fn in nodes:
                if isinstance(fn,ast.FunctionDef) and re.search(r'fit|inner|model|ridge|calib|choose|select|estimate|tune|normali|standard|n6|predict|outer|grid|registr|solve|primary|argmax|score|utilit|fold|hyper|main|bind_reader',fn.name,re.I):
                    chosen.update(range(fn.lineno,fn.end_lineno+1))
            for i,s in enumerate(rows,1):
                if not s.strip() or not allowed(s):continue
                if complete or i in chosen or re.search(r'\b(?:F0|X|fit|fold|calibration|main|ridge|independent|repl|simulate|registry)\b|^from |^import |\.cl2[0-9][0-9]|^[A-Z][A-Za-z0-9_, ]+\s*=',s):
                    print(name,i,s,file=o)
    print('RESULT: PASS',file=o)
if __name__=='__main__':
    with (D/'records/fit_source.txt').open('x',encoding='utf8',newline='\n') as o:run()
