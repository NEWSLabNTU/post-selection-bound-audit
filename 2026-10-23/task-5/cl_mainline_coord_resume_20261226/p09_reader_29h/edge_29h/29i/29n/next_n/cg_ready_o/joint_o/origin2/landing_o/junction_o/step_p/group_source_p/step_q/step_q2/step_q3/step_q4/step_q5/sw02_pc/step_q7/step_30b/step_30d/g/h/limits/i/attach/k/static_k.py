"""Static reviewer. No import, execution, binding or simulation of reviewed applications."""
import ast,hashlib,json,re
from pathlib import Path
p=Path(__file__).resolve().parent
def check(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y:raise ValueError(k)
def sha(x):return hashlib.sha256(x).hexdigest()
def pins(t):
    return {x.targets[0].id:ast.literal_eval(x.value) for x in t.body
            if isinstance(x,ast.Assign) and isinstance(x.targets[0],ast.Name)
            and isinstance(x.value,ast.Constant)}
def calls(t):return [n for n in ast.walk(t) if isinstance(n,ast.Call)]
lines=(p/'records/inputs').read_text(encoding='utf8').splitlines()
src={}
for row in lines[:43]:
    i,h,f=row.split(' ',2)
    i=int(i)
    src[i]=Path(f).read_bytes()
    check(i,sha(src[i]),h)
for i in [1,3,19,31,38,40]:
    txt=src[i+1].decode('utf-8-sig').splitlines()
    check(i,(txt[1],txt[-1]),('draft sha256 after fill: '+sha(src[i]),'RESULT: PASS'))
main=pins(ast.parse(src[7]))
manager=pins(ast.parse(src[13]))
for k,i in [('BLOCK',15),('ROUTE',16),('WORKER',6)]:
    check(k,sha(main[k]),sha(src[i]))
check('receipt identity',sha(main['RECEIPT']),sha(manager['RECEIPT']))
check('body',sha(src[7].split(b'\n',4)[4]),sha(src[14]))
node,=ast.parse(src[6]).body
check('worker signature',(node.name,[a.arg for a in node.args.args]),('child_surface',['pid','ppid','seed']))
parts={x.targets[0].id:ast.literal_eval(x.value) for x in node.body if isinstance(x,ast.Assign)
       and x.targets[0].id in ('boot','client','raw')}
for k,i in [('boot',8),('client',9)]:
    raw,pin=parts[k]
    check(k,(sha(raw),pin),(sha(src[i]),sha(src[i])))
check('edge',sha(parts['raw']),sha(src[17]))
check('attachment',sha(ast.literal_eval(node.body[-1].value.args[-1])),sha(src[12]))
build=json.loads(src[10])
for k,i in [('main_sha',7),('worker_sha',6),('events',9),('policy',8)]:
    check(k,build[k],sha(src[i]))
tree=ast.parse(src[43])
compile(tree,'pair30k.py','exec',dont_inherit=True)
refs=pins(tree)
for k,i in [('PARENT',11),('POLICY',8),('EVENTS',9),('WORKER',6),('MAIN',7),('MANAGER',13)]:
    check(k,refs[k],sha(src[i]))
observed={'packet':0}
for x in calls(ast.parse(src[9])):
    if isinstance(x.func,ast.Attribute) and x.func.attr in ('ask','yes') and isinstance(x.args[0],ast.Constant):
        observed[x.args[0].value]=len(x.args)-1
fields=next(ast.literal_eval(x.value) for x in tree.body if isinstance(x,ast.Assign) and x.targets[0].id=='PRODUCERS')
check('wire arities',observed,{k:v[1] for k,v in fields.items()})
check('packet layout',b"'software_owner independent limits runtime protected reads spools'" in src[8],True)
for k in ['WIRE_INPUTS','WIRE_TRANSFER']:
    check(k,refs[k].encode() in src[9],True)
for line in lines:
    if line.startswith('>'):check(line,re.findall(r'\b(rm|mv|del|rmdir|Remove-Item|Move-Item|Stop-Process)\b',line,re.I),[])
for k,t in [('review',tree),('static',ast.parse(Path(__file__).read_bytes()))]:
    ops=sorted(set(ast.unparse(c.func) for c in calls(t)))
    print(k,ops)
    check(k,[op for op in ops if op.split('.')[-1] in {'socket','connect','bind','listen','dispatch','launch','render','reserve','kill','unlink','remove','rmtree','rename','chmod','chown'}],[])
