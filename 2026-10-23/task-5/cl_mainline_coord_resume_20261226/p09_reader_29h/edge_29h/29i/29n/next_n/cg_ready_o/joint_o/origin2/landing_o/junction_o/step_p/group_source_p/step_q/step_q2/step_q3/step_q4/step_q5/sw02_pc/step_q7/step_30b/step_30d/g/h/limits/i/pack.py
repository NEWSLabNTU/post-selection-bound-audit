"""Single static production assembly. No service or script execution."""
import ast,base64,hashlib,re,zlib
from pathlib import Path
p=Path(__file__).resolve().parent
def sha(x):return hashlib.sha256(x).hexdigest()
def check(k,seen,want):
    print(k,'observed',seen,'expected',want,flush=True)
    if seen!=want: raise ValueError(k)
def consts(t):
    return {n.targets[0].id:ast.literal_eval(n.value) for n in t.body
            if isinstance(n,ast.Assign) and isinstance(n.targets[0],ast.Name)}
def calls(t):
    return [ast.unparse(n.func) for n in ast.walk(t) if isinstance(n,ast.Call)]
def sources(t):
    return {x.value for x in ast.walk(t) if isinstance(x,ast.Constant) and type(x.value) is str}
rows=(p/'records/inputs').read_text(encoding='utf8').splitlines()
d={}
for row in rows[:35]:
    i,scope,h,f=row.split(' ',3)
    i=int(i)
    d[i]=Path(f).read_bytes()
    check(i,sha(d[i]),h)
for i in (1,3,9,12,14,16,18,20,23,33):
    lines=d[i+1].decode('utf-8-sig').splitlines()
    check(i,(lines[1],lines[-1]),('draft sha256 after fill: '+sha(d[i]),'RESULT: PASS'))
old=d[32].decode('ascii').splitlines()
base=consts(ast.parse('\n'.join(old[4:-1])))
names=('parent30h_l.py','host30h_l.py','cl812_limits30h.py')
files=dict(zip(names,(d[26],d[27],d[28])))
pins={k:(len(v),sha(v)) for k,v in files.items()}
print('pins',pins,'total',sum(len(v) for v in files.values()))
blobs={k:base64.b64encode(zlib.compress(v,9)).decode('ascii') for k,v in files.items()}
values={k:base[k] for k in ('HOST','INDEX','RECEIPT','EXTRA')}
values.update(PINS=pins,BLOBS=blobs)
body=''.join(k+'='+repr(v)+'\n' for k,v in values.items())+(p/'request_body.py').read_text(encoding='ascii').rstrip()+'\n'
request=('\n'.join(old[:4])+'\n'+body+old[-1]+'\n').encode('ascii')
check('marker',old[-1],'CL812_SOFTWARE_ONLY')
check('end count',request.splitlines().count(old[-1].encode()),1)
check('CR',request.count(b'\r'),0)
code=ast.parse(b'\n'.join(request.splitlines()[4:-1]))
compile(code,'software','exec',dont_inherit=True)
actual=consts(code)
check('constants',list(actual),list(values))
check('untouched',all(actual[x]==base[x] for x in ('HOST','INDEX','RECEIPT','EXTRA')),True)
check('only three',tuple(actual['BLOBS']),names)
check('pins',actual['PINS'],pins)
for k,packed in actual['BLOBS'].items():
    check(k,zlib.decompress(base64.b64decode(packed,validate=True))==files[k],True)
check('writes',[ast.unparse(n) for n in ast.walk(code) if isinstance(n,ast.Call) and
       ast.unparse(n.func) in ('host._at','host._create') and ast.unparse(n.args[-1])!='False'],
       ['host._at(base, target, True)','host._create(out, k, v)'])
check('no activation',any(x.endswith(('run06','boot06','activate')) for x in calls(code)),False)
activation=ast.parse((p/'activation.py').read_bytes())
compile(activation,'activation','exec',dont_inherit=True)
for i in (26,27,28,29):
    check(('paired with CALL_L',i),sha(d[i]) in sources(activation) and sha(d[i]).encode() in d[25],True)
check('original loader',sha(d[30]) in sources(activation) and sha(d[30]) in sources(code),True)
check('one invocation',calls(activation).count('limits.run06'),1)
check('no manual child',any(x.endswith('boot06') for x in calls(activation)),False)
rules={n.targets[0].id:ast.literal_eval(n.value.args[0]) for n in ast.parse(d[31]).body
       if isinstance(n,ast.Assign) and n.targets[0].id in ('DENY','RM')}
check('rules',sorted(rules),['DENY','RM'])
for k,regex in rules.items():check(k,re.findall(regex,request.decode('ascii')),[])
for row in rows:
    if row.startswith('>'):
        check(row,re.findall(r'\b(rm|mv|del|rmdir|Remove-Item|Move-Item|Stop-Process)\b',row,re.I),[])
for k,t in [('pack',ast.parse(Path(__file__).read_bytes())),('installer',code),('activation',activation)]:
    names=sorted(set(calls(t)))
    print(k,names)
    check(k,[n for n in names if n.split('.')[-1] in ('unlink','remove','rename','rmtree','kill','chmod','chown','truncate')],[])
dest=p/'sw30i.sh'
with dest.open('xb') as f:check('request size',f.write(request),len(request))
check('request bytes',sha(dest.read_bytes()),sha(request))
