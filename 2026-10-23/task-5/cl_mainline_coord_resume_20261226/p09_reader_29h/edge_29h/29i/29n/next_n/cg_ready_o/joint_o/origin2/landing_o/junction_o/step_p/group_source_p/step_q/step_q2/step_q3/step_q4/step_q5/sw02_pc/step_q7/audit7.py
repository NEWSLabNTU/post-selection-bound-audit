"""Evidence index only. No program import or execution."""
import ast,hashlib,re
from pathlib import Path
here=Path(__file__).resolve().parent
rows=(here/'records/inputs7.txt').read_text(encoding='utf8').splitlines()
pins={}
with (here/'records/audit7.txt').open('x',encoding='utf8') as out:
    def check(key,seen,expected):
        print(key,'observed',seen,'expected',expected,file=out,flush=True)
        if seen!=expected:
            raise ValueError(key)
    for row in rows[:35]:
        k,role,h,path=row.split(' ',3)
        k=int(k)
        data=Path(path).read_bytes()
        check(k,hashlib.sha256(data).hexdigest(),h)
        pins[k]=h
        if k in (2,7,9,11,13,15,21,25):
            lines=data.decode('utf-8-sig').splitlines()
            check(k,lines[1],'draft sha256 after fill: '+pins[k-1])
            check(k,lines[-1],'RESULT: PASS')
        if path.endswith('.py'):
            print('definitions',k,Path(path).name,file=out)
            for f in ast.walk(ast.parse(data)):
                if isinstance(f,ast.FunctionDef):
                    print(f.lineno,f.end_lineno,f.name,ast.unparse(f.args),file=out)
    for row in rows:
        if row.startswith('>'):
            check(row,re.findall(r'\b(rm|mv|del|rmdir|Remove-Item|Move-Item|Stop-Process)\b',row,re.I),[])
    calls=sorted({ast.unparse(n.func) for n in ast.walk(ast.parse(Path(__file__).read_bytes())) if isinstance(n,ast.Call)})
    print('direct',calls,file=out)
    check('direct destructive calls',[s for s in calls if re.search(r'\b(unlink|rmtree|rename|remove|replace|kill|chmod|chown|truncate)\b',s)],[])
    print('Administrative scope only, no live service identification or software test.',file=out)
