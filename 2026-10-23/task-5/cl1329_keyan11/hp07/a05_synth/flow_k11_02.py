from pathlib import Path, PurePosixPath
import ast,io,zipfile,base64,hashlib,sys,difflib
D=Path(sys.argv[2]).resolve()
OUT=Path(__file__).resolve().parent
OLD_TMP="with tempfile.TemporaryDirectory(dir='/home/thsxw',prefix='HP_SYNTH_ONLY_') as td:\n path=Path(td)\n"
NEW_TMP="for td in [tempfile.mkdtemp(dir='/home/thsxw',prefix='HP_SYNTH_ONLY_')]:\n path=Path(td);print('kept folder',td,flush=True)\n"
def bridge_text():
 t=(D/'bridge.src').read_text()
 assert t.count(OLD_TMP)==1
 return t.replace(OLD_TMP,NEW_TMP)
H=lambda x:hashlib.sha256(x).hexdigest()
b=(D.parent/'a04/bound24_r2.zip').read_bytes()
assert H(b)=='0db9c5d4a9bbe1036b69fa68deb4f8874784cb4394b4110b9bd2e70c49ddf280'
z=zipfile.ZipFile(io.BytesIO(b))
v=zipfile.ZipFile(io.BytesIO(z.read('cl1312_hp_origin/code_only.zip')))
o=z.read('cl1312_hp_origin/origin_outer.py').decode()
env=eval(o[o.index('ENV={')+4:o.index('def need(')],{'str':str,'Path':PurePosixPath,'PY':'/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python','__builtins__':{}})
env['TORCHINDUCTOR_CACHE_DIR']='/tmp/torchinductor'
name=sys.argv[1]
combo=(D.parents[1]/'cl1329_hp_combo/a05_synth/combo05.zip').read_bytes()
assert H(combo)=='86ba79dea63bee8d1f939f40f146b7974e257d404541c506dcc3ea653b7b4326'
out=io.BytesIO()
grant=H(b'SYNTHETIC ONLY')
delta=[]
with zipfile.ZipFile(out,'w') as q:
 for k in v.namelist():
  if not k.endswith('.py') and k!='bound_seed2.json' or k=='entry.py':continue
  orig=v.read(k)
  s=orig.decode().replace('HP07-a04','SYNTHETIC_ONLY').replace('694e88974a714099b6ee21c33d5b35c02273dbaeb25a4b229f271fab0ef949f6',grant)
  if k=='hp07_fd.py':
   s+="""
def bind_synthetic(r):
    global CODE,BASE,RUNTIME,OBJECTS
    assert r['run']=='SYNTHETIC_ONLY' and r['entry'].startswith('/home/thsxw/HP_SYNTH_ONLY_')
    CODE=r['entry']
    BASE=str(Path(CODE).parent/'output')
    RUNTIME=RUNTIME[:-1]+(CODE,)
    assert all(Path(CODE).parent in Path(x[2]).parents for x in r['objects'])
    OBJECTS=h(wire(r['objects'])).hex()
"""
  if k.endswith('/workers.py'):
   s=s.replace('4817','2').replace('except BaseException as exc:\n                try:self.fault','except BaseException as exc:\n                import traceback;traceback.print_exc()\n                try:self.fault')
  if k.endswith('/sources.py'):
   s=s[:s.index("ROOT = ")]+"from pathlib import Path\nROOT=str(Path(__file__).resolve().parents[2])\n"+s[s.index('PRIVATE = '):]
   s=s[:s.index('def weight_path')]+"""def weight_path(seed):
    return ROOT+'/random/'+str(seed)
"""+s[s.index('class Once:'):]
  if k.endswith('/ledger.py') and 'keyan10' in k:
   s=s[:s.index('def plan():')]+"""def plan():
    import json
    from pathlib import Path
    yield from json.loads((Path(__file__).resolve().parents[2]/'synthetic.json').read_bytes())['objects']
"""+s[s.index('class Ticket:'):]
   s=s.replace('i={3:9637}.get(self.seq,self.seq-1 if 4<=self.seq<=9637 else self.seq) if self.seed is None else self.seq','i=self.seq')
  if orig!=s.encode():
   delta.extend(difflib.unified_diff(orig.decode().splitlines(True),s.splitlines(True),'a/'+k,'b/'+k))
  if k.endswith('.py'):ast.parse(s)
  q.writestr(zipfile.ZipInfo(k),s.encode(),zipfile.ZIP_DEFLATED)
 for k in ['fixture.py','trio.py']:
  raw=(D/k).read_bytes()
  ast.parse(raw)
  q.writestr(zipfile.ZipInfo(k),raw,zipfile.ZIP_DEFLATED)
 q.writestr(zipfile.ZipInfo('combo05.zip'),combo)
data=out.getvalue()
s=(D/'host.src').read_text().split('proc=subprocess.run(')[0]+bridge_text()+'\nHOST\n'
s=s.replace('/usr/bin/python3 -IBS',env['PATH'].split(':')[0]+'/python -IBS').replace('@ENV@',repr(env)).replace('@CODE@',base64.b64encode(data).decode()).replace('@HASH@',H(data))
ast.parse(s.split("<<'HOST'\n")[1].rsplit('\nHOST',1)[0])
for n,raw in [(name+'.diff',''.join(delta).encode()),(name+'.sh',s.encode())]:
 with (OUT/n).open('xb') as f:f.write(raw)
 print(n,H(raw),len(raw))
