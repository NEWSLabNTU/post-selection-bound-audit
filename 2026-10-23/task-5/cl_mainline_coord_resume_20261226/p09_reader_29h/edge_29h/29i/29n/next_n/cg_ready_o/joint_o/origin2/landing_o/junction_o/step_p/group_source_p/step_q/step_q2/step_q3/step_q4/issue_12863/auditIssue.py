"""Administrative comparison only. Never import or execute payload code."""
import ast, hashlib, re
from pathlib import Path
here=Path(__file__).resolve().parent
root=here.parents[17]
rows=(here/'records/ledgerIssue.txt').read_text(encoding='utf8').splitlines()
raw={}
pins={}
with (here/'records/auditIssue.txt').open('x',encoding='utf8') as out:
    def compare(label,observed,expected):
        print(label,'observed',observed,'expected',expected,file=out,flush=True)
        if observed!=expected:
            raise ValueError(label)
    for row in rows[:33]:
        n,role,h,path=row.split(' ',3)
        n=int(n)
        pins[n]=(path,h)
        raw[n]=(root/path).read_bytes()
        compare(n,hashlib.sha256(raw[n]).hexdigest(),h)
    for n in (1,7,9,12,24,28):
        lines=raw[n+1].decode('utf-8-sig').splitlines()
        compare(('receipt',n),lines[1],'draft sha256 after fill: '+pins[n][1])
        compare(('result',n),lines[-1],'RESULT: REFUSE' if n==7 else 'RESULT: PASS')
    old=raw[7].splitlines(keepends=True)
    new=raw[9].splitlines(keepends=True)
    compare('same lines',len(new),len(old))
    compare('changed lines',[n for n,(a,b) in enumerate(zip(old,new),1) if a!=b],[35])
    compare('only citations',new[34]==old[34].replace(b'[C2831][C2832]',b'[C2829][C2830][C2831][C2832]',1),True)
    for n,i in ((32,2829),(33,2830)):
        print('claim',i,'bound lines',[r for r in raw[9].decode().splitlines() if r.startswith('C'+str(i)+' |')],file=out)
    tree=ast.parse(raw[31])
    literals={s.targets[0].id:ast.literal_eval(s.value) for s in tree.body
              if isinstance(s,ast.Assign) and isinstance(s.targets[0],ast.Name)
              and s.targets[0].id in ('FILES','BODY_PIN')}
    compare('body pin',literals['BODY_PIN'],pins[30][1])
    compare('software pins',literals['FILES']=={Path(pins[i][0]).name:pins[i] for i in range(15,24)},True)
    danger=re.compile(r'\b(rm|mv|rmdir|del|Remove-Item|Move-Item|unlink|rmtree|remove|replace|rename|kill|truncate|chmod|chown)\b',re.I)
    for row in rows:
        if row.startswith('>'):
            compare(row,danger.findall(row),[])
    for name,source in [('body',raw[30]),('packer',raw[31]),('audit',Path(__file__).read_bytes())]:
        calls=sorted({ast.unparse(c.func) for c in ast.walk(ast.parse(source)) if isinstance(c,ast.Call)})
        print(name,'direct calls',calls,file=out)
        compare(name,[c for c in calls if danger.search(c) and c!='old[34].replace'],[])
    print('No station observations. No installer, tests, receipt synthesis or payload execution.',file=out)
