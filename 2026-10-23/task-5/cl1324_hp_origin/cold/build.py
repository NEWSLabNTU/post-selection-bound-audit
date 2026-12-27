"""PC static-only. No import of the program, shell invocation, SSH or staging."""
from pathlib import Path
import ast,hashlib,io,json,zipfile,re
D=Path(__file__).resolve().parent
W=D.parent
J=Path('cl1324_keyan10')
F=Path('cl_mainline_next_after1323_20261218/NEXT_KEYAN10_AFTER_CL1323.md')
A=Path('cl131_post_seed2_tools/phase_b')
L=A/'ssh_log/9683_10.4.42.241'
def sha(b): return hashlib.sha256(b).hexdigest()
def eq(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y:raise ValueError(k)
def get(p,h):
    raw=Path(p).read_bytes()
    eq(p,sha(raw),h)
    return raw
def put(name,raw):
    with (D/name).open('xb') as f:f.write(raw)
    print(name,len(raw),sha(raw))
def parse(b):
    node=ast.parse(b.decode('utf-8-sig'),feature_version=(3,10))
    compile(node,'source','exec')
    return node
def const(t,key):
    n,=(n for n in t.body if isinstance(n,ast.Assign) and ast.unparse(n.targets[0])==key)
    return ast.literal_eval(n.value)
def params(t,key):
    n,=(n for n in ast.walk(t) if isinstance(n,ast.FunctionDef) and n.name==key)
    return [x.arg for x in n.args.args]
owner=get(J/'OWNER_HP24.txt','aaa216b6e4dc8b6c129a557554d48b14fc43b9cf1c7a064c81ac0c8992d6a11d')
draft=get(F,'d122b2bd59ac0bd005e3386bb8018a6f473dfa9786bf3196c0da6e73718230dd')
receipt=get(F.with_name('CLAIMS_'+F.stem+'.txt'),'132b0d64ef545adc769ca434572afc538ea42da6f2d61ab2c22490097ff963cc').decode('utf-8-sig')
eq('gate',receipt.strip().splitlines()[-1],'RESULT: PASS')
eq('draft',receipt.splitlines()[1].split()[-1],sha(draft))
used=[]
for n,p,h,h2 in re.findall(r'^(C\d+) sha (.*?) expected (\w+) \| observed (\w+) \| MATCH',receipt,re.M):
    if n in ('C01','C04','C24','C25','C26','C27','C28'):
        eq(n,h,h2)
        get(p,h)
        used.append(n)
eq('applicable',used,'C01 C04 C24 C25 C26 C27 C28'.split())
meta=json.loads(get(L/'meta.json','3304a20fe166575514baaf4e5f423ac4d96c50948070633d4ac1ea99d4559dfd'))
eq('single host receipt',(meta['n'],meta['host'],meta['rc']),(9683,'10.4.42.241',0))
request=get(L/'request.txt','6f9a8f925ca28620c1253faa5719bcdfb46e36adb6713a2bc53ec5cf00b874ec')
admin=get('cl1318_hp_origin/admin18.sh',meta['request_sha256'])
eq('saved Windows text versus SSH bytes',request==admin.replace(b'\n',b'\r\n'),True)
get(L/'stderr.txt',meta['stderr_sha256'])
stdout=get(L/'stdout.txt',meta['stdout_sha256']).decode('utf-8').splitlines()
eq('identity',stdout[2:4],['newslab-server-241','1000090'])
info=json.loads(stdout[stdout.index('END_COMPUTE')+1])
print('observation',meta['end'],stdout[0],stdout[5:stdout.index('END_COMPUTE')])
print('admin FD free',info['rlimits']['NOFILE'][0]-info['fd_used'],'memory',info['ram'],'home',info['filesystems']['/home'])
print('planning residual after strict partial only',info['ram']['MemAvailable']-74987715475-1,'not peak evidence or admission')
raw={'accept24_split.py':get(J/'hp/accept24_split.py','00cc7adfad332f1661d7baa968a321347900b32d3ffa59fe2e838d1ea4b5c39e'),
     'registry24.py':get(J/'hp/registry24.py','74c176a1f374d8a81100a4c7181200188acecf70e782ca3c611d8fbedea9cac3'),
     'host24_r2.py':get(W/'host24_r2.py','3b09f811103fd1231a99b3ddd2e9178075c727eff16beaaa37e50b6cd7a0c1d3'),
     'prepare24_split.py':get(W/'prepare24_split.py','b6cfad06422b48c5409f44ac9dc53d768622fcecf260944c0b5194cc7acb80ff'),
     'split24.py':get(W/'split24.py','c37edea1a79c7a92766f63961beee75d7a248f5ac1f324a6320412ecf1346ff6'),
     'bound24_r2.zip':get(W/'bound24_r2.zip','a69755258250571ad2c844eee452f323c5941d00f5e6db20eb5e6d85cc077c28')}
pins={name:sha(data) for name,data in raw.items()}
ac,reg,host,prep,split=[parse(b) for n,b in raw.items() if n.endswith('.py')]
eq('owner',const(ac,'OWNER'),sha(owner))
eq('assets',const(ac,'PINS'),{Path(n).stem:h for n,h in pins.items() if n!='accept24_split.py'})
for node,key,fields in [(ac,'receive','assets site schedule originals lease'),(reg,'__init__','self plan release_pin scheduling_pin expires_ns'),
                        (prep,'prepare','host bundle registry site schedule'),(split,'execute','host registry record assessment bundle')]:
    eq(key,params(node,key),fields.split())
for k,x in [('PC','COORD'),('ORIGIN','ORIGIN'),('COMBO','COMBO'),('PROJ','PROJECTION'),('RUN','RUN'),('REVIEW','REVIEW')]:
    eq(k,const(reg,k),const(host,x))
eq('registry records',const(reg,'ORDER'),('P','PA','CL253','origin','outer','durable','close'))
with zipfile.ZipFile(io.BytesIO(raw['bound24_r2.zip'])) as z:
    eq('code assets',len(z.namelist()),22)
    files={n:z.read(n) for n in z.namelist()}
    inp=parse(files['cl1313_hp_origin/operator_inputs.py'])
    binaries=const(inp,'BINARY')
    eq('GPU0 UUID',stdout[0].split(', ')[1],const(inp,'GPU'))
    for k in binaries:
        row,=(r for r in stdout if r.endswith('/'+k))
        eq('binary '+k,row.split()[0],binaries[k])
    for k,n in [('PLAN','PLAN.tsv'),('MANIFEST','cl1312_hp_origin/files.json')]:
        eq(k,sha(files[n]),const(reg,k))
    eq('grant',json.loads(files['projection.json'])['grant'],const(reg,'GRANT'))
    eq('outer floor',"fd_peak['outer'] >= 10" in raw['prepare24_split.py'].decode(),True)
    eq('fork',raw['split24.py'].count(b'os.fork()'),1)
    eq('operator wait',b'reaped == [(child,0)]' in raw['split24.py'],True)
    eq('missing pair root guarded',b'if os.path.lexists(original):' in raw['registry24.py'],True)
    eq('guest count',len(json.loads(files['cl1312_hp_origin/files.json'])),51)
    desk=parse(files['cl1312_keyan10/hp/desktop.py'])
    for name,argc in [('check_live_original',4),('ready_for_original',4),('commit_prefix',5),('commit_continuation',3),
                      ('capture_combo',6),('holder_pair',4),('receipts',3),('authenticate_original',3),
                      ('same_original_exchange',6),('finish',4)]:
        eq(name,len(params(reg,name))-1,argc)
    for n in ast.walk(split):
        if isinstance(n,ast.Call) and isinstance(n.func,ast.Attribute) and ast.unparse(n.func.value) in ('reg','desk'):
            target=reg if ast.unparse(n.func.value)=='reg' else desk
            eq(ast.unparse(n.func),len(n.args),len(params(target,n.func.attr))-1)
storage=get(D/'storage.src','41d16b79603852bae13d8c90c0b3e6eac1fb50f4d0e0d3a51b28feb8e313d722').replace(b'__PINS__',repr(pins).encode())
put_src=get(D/'put.src','5ae676f8e69d1275cea2b4b698acaaf63695cefd15365244a622037119c229dd')
eq('storage pins',const(parse(storage),'PINS'),pins)
table=''.join(h+'\t'+n+'\n' for n,h in pins.items()).encode()
payload=b'\ninstall_only({\n'+b''.join((repr(n)+':bytes.fromhex("'+b.hex()+'"),\n').encode() for n,b in raw.items())+b'})\n'
code=storage+b'\n\n'+put_src+payload
calls=[ast.unparse(n.func) for n in ast.walk(parse(code)) if isinstance(n,ast.Call)]
eq('active calls',set(calls)&{'exec','compile','eval','receive','os.fork','subprocess.run','os.system','__import__'},set())
eq('exclusive destination',calls.count('os.mkdir'),1)
eq('payload roundtrip',{n:sha(bytes.fromhex(s)) for n,s in re.findall(r"'([^']+)':bytes.fromhex\(\"([0-9a-f]+)\"\)",payload.decode())},pins)
script=b"""nvidia-smi -i 0 --query-gpu=index,uuid --format=csv,noheader || exit 10
set -eu
export PATH=/usr/bin:/bin LC_ALL=C
/usr/bin/python3 -IBS - <<'HP07_COLD'
"""+code+b'HP07_COLD\n'
wrapper=get(A/'ssh_log.py','a921bbcccFAA8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2'.lower())
for n in ast.walk(parse(wrapper)):
    if isinstance(n,ast.Assign) and ast.unparse(n.targets[0]) in ('DENY','RM'):
        pattern=ast.literal_eval(n.value.args[0])
        eq('channel '+ast.unparse(n.targets[0]),re.findall(pattern,script.decode()),[])
put('COLD.tsv',table)
put('load24.py',storage)
put('install24.sh',script)
print('NO SITE ACTION. Source files only. Release originals and lease excluded. No generated registration.')
