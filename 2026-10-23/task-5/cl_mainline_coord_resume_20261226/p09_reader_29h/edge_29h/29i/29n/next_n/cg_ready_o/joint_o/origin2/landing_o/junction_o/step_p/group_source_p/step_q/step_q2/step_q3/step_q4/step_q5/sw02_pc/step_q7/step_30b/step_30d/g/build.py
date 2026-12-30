"""PC assembly and static review only. No wrapper invocation or installer execution."""
import ast,base64,hashlib,json,re,zlib
from pathlib import Path
root=Path(__file__).resolve().parent
rec=root/'records'
def sha(x):
    return hashlib.sha256(x).hexdigest()
def check(name,observed,expected):
    print(name,'observed',observed,'expected',expected,flush=True)
    if observed!=expected:
        raise ValueError(name)
def fields(tree):
    return {n.targets[0].id:ast.literal_eval(n.value) for n in tree.body
            if isinstance(n,ast.Assign) and isinstance(n.targets[0],ast.Name)}
def calls(tree):
    return sorted({ast.unparse(n.func) for n in ast.walk(tree) if isinstance(n,ast.Call)})
rows=(rec/'i').read_text(encoding='utf8').splitlines()
data={}
for row in rows[:33]:
    i,role,h,path=row.split(' ',3)
    i=int(i)
    data[i]=Path(path).read_bytes()
    check(i,sha(data[i]),h)
for i in (1,7,9,11,13,16,18,21):
    lines=data[i+1].decode('utf-8-sig').splitlines()
    check(i,lines[1],'draft sha256 after fill: '+sha(data[i]))
    check(i,lines[-1],'RESULT: PASS')
old=data[20].decode('ascii').splitlines()
src=fields(ast.parse('\n'.join(old[4:9])))
packed=json.loads(zlib.decompress(base64.b64decode(src['PACK'],validate=True)))
parts={n:base64.b64decode(v,validate=True) for n,v in packed.items()}
check('original sources',{n:sha(v) for n,v in parts.items()},src['PINS'])
check('original loader',sha(parts['host_q2.py']),sha(data[23]))
extra={n:(len(parts[n]),src['PINS'][n]) for n in ('MODULES_Q2.sha256','local29p.py','bounded_q.py','linux_q.py','live_q2.py')}
def encode(x):
    return base64.b64encode(x).decode('ascii')
def pack(x):
    return encode(zlib.compress(x,9))
values=dict(ZIP=encode(data[15]),HOST=pack(data[23]),INDEX=pack(parts['MANIFEST_Q2.json']),
            RECEIPT=src['RECEIPT'],EXTRA=extra)
fragment=(root/'fragment.py').read_text(encoding='ascii')
marker='CL812_SOFTWARE_ONLY'
head='\n'.join(old[:4])
check('heredoc',head.endswith("<<'"+marker+"'"),True)
body=''.join(n+'='+repr(v)+'\n' for n,v in values.items())+fragment.rstrip()+'\n'
request=(head+'\n'+body+marker+'\n').encode('ascii')
check('single terminator',request.splitlines().count(marker.encode()),1)
check('CR bytes',request.count(b'\r'),0)
tree=ast.parse(body)
compile(tree,'swg','exec',dont_inherit=True)
cmd=fields(tree)
check('directory lock',cmd['ROOT'],(2065,36447877))
check('changed root',(2065,36447876)==cmd['ROOT'],False)
check('software and oversight',(cmd['CODE'],cmd['SUP']),((2065,36447878),(2065,36447904)))
check('target',cmd['TARGET'],'P09F.zip')
check('changed target',cmd['TARGET']=='oversight',False)
check('loader',sha(zlib.decompress(base64.b64decode(cmd['HOST']))),cmd['LOADER'])
check('catalog',sha(zlib.decompress(base64.b64decode(cmd['INDEX']))),cmd['HOST_INDEX'])
check('SW01',sha(cmd['RECEIPT']),cmd['ORIGINAL'])
check('SW02 cited',cmd['SW02'].encode() in data[21],True)
check('extra',cmd['EXTRA'],extra)
payload=base64.b64decode(cmd['ZIP'],validate=True)
check('archive',(len(payload),sha(payload),payload==data[15]),(10715,cmd['BUNDLE'],True))
check('write sites',[ast.unparse(n) for n in ast.walk(tree) if isinstance(n,ast.Call)
      and ast.unparse(n.func)=='host._create'],['host._create(base, TARGET, raw)'])
check('write-mode open',[ast.unparse(n) for n in ast.walk(tree) if isinstance(n,ast.Call)
      and ast.unparse(n.func)=='os.open' and 'O_RDONLY' not in ast.unparse(n)],[])
check('host calls',[x for x in calls(tree) if x.startswith('host.')],
      sorted(['host._at','host._create','host._directory','host._read','host.ROOT.as_posix','host.ROOT.lstat','host.ROOT.resolve','host.read_image','host.wire']))
policy={n.targets[0].id:ast.literal_eval(n.value.args[0]) for n in ast.parse(data[24]).body
        if isinstance(n,ast.Assign) and n.targets[0].id in ('DENY','RM')}
check('wrapper rules',sorted(policy),['DENY','RM'])
for name,pattern in policy.items():
    check(name,re.findall(pattern,request.decode('ascii')),[])
for row in rows:
    if row.startswith('>'):
        check(row,re.findall(r'\b(rm|mv|del|rmdir|Remove-Item|Move-Item|Stop-Process)\b',row,re.I),[])
for label,unit in [('builder',ast.parse(Path(__file__).read_bytes())),('request',tree)]:
    names=calls(unit)
    print(label,'calls',names,flush=True)
    check(label,[n for n in names if n.split('.')[-1] in
          ('remove','rename','replace','unlink','kill','rmtree','chmod','chown','truncate','activate','service06','dispatch06')],[])
dest=root/'swg.sh'
with dest.open('xb') as out:
    check('length',out.write(request),len(request))
check('written request',sha(dest.read_bytes()),sha(request))
print('PC assembly only. No installation or launch.',flush=True)
