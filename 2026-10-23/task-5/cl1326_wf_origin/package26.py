"""Static assembly only. Preserve the reviewed registrar and earlier PC receipts."""
import ast,hashlib,json,zipfile,io
from pathlib import Path
D=Path(__file__).resolve().parent
T=D.parent
Y=T/'cl1326_keyan10'/'coord'
def need(x):
    if not x:raise ValueError('hold')
def sha(b):return hashlib.sha256(b).hexdigest()
def wire(x):return (json.dumps(x,sort_keys=True,separators=(',',':'))+'\n').encode()
def put(n,b):
    with (D/n).open('xb') as f:f.write(b)
    print(n,sha(b),len(b))
files={p.name:p.read_bytes() for p in (D/'stage').iterdir() if p.is_file()}
for p in [D/'contract26.py',D/'bridge26.py',Y/'registrar.py']:files[p.name]=p.read_bytes()
pins={k:sha(b) for k,b in files.items()}
need(len(files)==10)
need(pins['registrar.py']=='c4c9edb7b1e5e145d9391636031d5d634e29355f3be7edfab469da7319fc7bc4')
need(pins['contract26.py']=='d1695885e979b8b357967c54382e61224e0a809c3e08cd8ea421a16bbde83381')
for k,b in files.items():
    if k.endswith('.py'):ast.parse(b,k)
files['LAYOUT.json']=wire(pins)
inst=(T/'cl1325_keyan10/coord/wf25.sh').read_text()
prefix=inst.split('RAW = {')[0].replace("NAME = 'WF_COORD25'","NAME = 'WF_COORD26'")
tail=inst[inst.index('DIR = os.O_DIRECTORY'):]
tail=tail[:tail.index('    need(set(RAW)')]+'    need(set(RAW)==set('+repr(sorted(files))+'))\n'+tail[tail.index("    need(Path('/proc/sys/kernel/random/boot_id')"):]
tail=tail.replace('WF COLD_CODE_ONLY','WF26 COLD_CODE_ONLY')
raw={k:(sha(v),v.hex()) for k,v in sorted(files.items())}
script=prefix+'RAW = '+repr(raw)+'\n'+tail
ast.parse(script.split("<<'COORD_ONLY'\n")[1].split('\nCOORD_ONLY')[0])
z=io.BytesIO()
with zipfile.ZipFile(z,'w') as out:
    for k,v in sorted(files.items()):out.writestr(zipfile.ZipInfo(k),v)
put('LAYOUT.json',files['LAYOUT.json'])
put('WF26.zip',z.getvalue())
put('COLD26.sh',script.encode())
items=[D/n for n in ('contract26.py','bridge26.py','build26.py','package26.py','entry.diff','LAYOUT.json','WF26.zip','COLD26.sh','admin26.sh')]
items+=[Y/'registrar.py',T/'cl1324_wf_origin/MANIFEST.json',T/'cl1325_keyan10/coord/wf25.sh']
items+=sorted((D/'stage').glob('*'))+sorted((D/'changed').glob('*'))
items+=sorted((T/'cl_mainline_next_after1325_20261218').glob('*'))
items+=[T/'cl131_post_seed2_tools/phase_b/ssh_log/9736_10.4.42.241'/k for k in ('stdout.txt','meta.json')]
put('REVIEW.sha256',''.join(sha(p.read_bytes())+'  '+p.relative_to(T).as_posix()+'\n' for p in items).encode())
