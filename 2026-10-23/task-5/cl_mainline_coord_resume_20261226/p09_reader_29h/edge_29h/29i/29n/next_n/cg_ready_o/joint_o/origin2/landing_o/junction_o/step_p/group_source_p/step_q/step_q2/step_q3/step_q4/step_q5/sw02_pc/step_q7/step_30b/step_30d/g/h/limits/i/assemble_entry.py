"""Static production assembly only. Do not load the protected manager or any provider."""
import ast,hashlib,re
from pathlib import Path
p=Path(__file__).resolve().parent
def sha(raw):return hashlib.sha256(raw).hexdigest()
def check(k,a,b):
    print(k,'observed',a,'expected',b,flush=True)
    if a!=b:raise ValueError(k)
def calls(tree):return [ast.unparse(x.func) for x in ast.walk(tree) if isinstance(x,ast.Call)]
def strings(tree):return {x.value for x in ast.walk(tree) if isinstance(x,ast.Constant) and type(x.value) is str}
def named(tree,key):return next(n for n in ast.walk(tree) if isinstance(n,ast.FunctionDef) and n.name==key)
def rules(tree):return {n.targets[0].id:ast.literal_eval(n.value) for n in tree.body if isinstance(n,ast.Assign) and isinstance(n.targets[0],ast.Name) and isinstance(n.value,ast.Constant)}
lines=(p/'records/entry_inputs').read_text(encoding='utf8').splitlines()
s={}
for line in lines[:35]:
    k,h,f=line.split(' ',2)
    k=int(k)
    s[k]=Path(f).read_bytes()
    check(k,sha(s[k]),h)
for k in (1,3,7,10,12,27,29):
    text=s[k+1].decode('utf-8-sig').splitlines()
    check(('pair',k),(text[1],text[-1]),('draft sha256 after fill: '+sha(s[k]),'RESULT: PASS'))
body=ast.parse(s[34])
app=ast.parse(s[35])
for i in [18,20,21,22,31]:
    check(('origin',i),sha(s[i]) in strings(body),True)
for i in [21,22]:
    check(('C8725/6',i),sha(s[i]).encode() in s[10],True)
check('body pin',rules(app)['_BODY'],sha(s[34]))
for i in (34,35):
    compile(s[i],'unit','exec',dont_inherit=True)
check('entry',calls(app).count('runpy.run_path'),1)
check('child factory',calls(body).count("space['child_surface']"),1)
check('one review',calls(body).count("sys.modules['cl812_host30h_l'].review06"),1)
check('no hand boot',[x for x in calls(body)+calls(app) if x.endswith(('boot06','supervisor06','once06','start_process'))],[])
for role,fun in [('parent','_parent'),('child','boot06')]:
    admitted=next(x for x in strings(named(ast.parse(s[16]),fun)) if 'lifetime' in x)
    mine=next(x for x in strings(named(body,role+'_inputs')) if x.startswith('plan '))
    check(role,mine,'plan '+admitted+(' review_delivery' if role=='parent' else ''))
for role,key,i in [('provider','admit acquire groups',21),('witness','reserved delivered paired',21),
                   ('journal','admission same_store whole_file mapping same_reader key begin same_pair complete closed end journal',22),
                   ('authority','confirm projection',22)]:
    prefix={'provider':'self.provider.','witness':'self.witness.','journal':'self.proof.','authority':'self.auth.'}[role]
    observed={x[len(prefix):] for x in calls(ast.parse(s[i])) if x.startswith(prefix)}
    check(('contract',role),key in strings(body) and set(key.split())<=observed,True)
for line in lines:
    if line.startswith('>'):
        check(line,re.findall(r'\b(rm|mv|del|rmdir|Remove-Item|Move-Item|Stop-Process)\b',line,re.I),[])
for name,tree in [('manager',app),('body',body),('assembly',ast.parse(Path(__file__).read_bytes()))]:
    seen=sorted(set(calls(tree)))
    print(name,seen)
    check(name,[x for x in seen if x.split('.')[-1] in ('unlink','remove','rename','rmtree','kill','chmod','chown','truncate')],[])
values={'BLOCK':s[20],'ROUTE':s[18],'RECEIPT':s[31],'BODY':s[34]}
raw=b''.join(k.encode('ascii')+b' = '+repr(v).encode('ascii')+b'\n' for k,v in values.items())+s[35]
compile(raw,'manager30i.py','exec',dont_inherit=True)
bound=rules(ast.parse(raw))
for key,val in values.items():check(key,sha(bound[key]),sha(val))
out=p/'manager30i.py'
with out.open('xb') as fp:check('length',fp.write(raw),len(raw))
check('candidate',sha(out.read_bytes()),sha(raw))
