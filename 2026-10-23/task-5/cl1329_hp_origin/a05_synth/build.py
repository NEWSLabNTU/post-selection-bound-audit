import base64,hashlib,io,zipfile,sys,ast
from pathlib import Path
D=Path(__file__).resolve().parent
H=lambda x:hashlib.sha256(x).hexdigest()
b=(D.parent/'a04/bound24_r2.zip').read_bytes()
assert H(b)=='0db9c5d4a9bbe1036b69fa68deb4f8874784cb4394b4110b9bd2e70c49ddf280'
z=zipfile.ZipFile(io.BytesIO(b))
v=zipfile.ZipFile(io.BytesIO(z.read('cl1312_hp_origin/code_only.zip')))
o=z.read('cl1312_hp_origin/origin_outer.py').decode()
env=eval(o[o.index('ENV={')+4:o.index('def need(')],{'str':str,'Path':Path,'PY':'/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python','__builtins__':{}})
if sys.argv[1]!='repro':env['TORCHINDUCTOR_CACHE_DIR']='/tmp/torchinductor'
out=io.BytesIO()
with zipfile.ZipFile(out,'w',zipfile.ZIP_DEFLATED) as q:
 for k in v.namelist():
  if k.startswith(('cl1306_keyan10/auto/core/','cl1307_hp_heldout/','cl1307_hp_combo/','cl131/','cl162/')) or '/' not in k and k not in ('entry.py','hp07_fd.py','files.json'):
   q.writestr(k,v.read(k))
name=sys.argv[1]
s=(D/'guest.src').read_text().replace('@ZIP@',base64.b64encode(out.getvalue()).decode()).replace('@BODY@',(D/(name+'.py')).read_text())
ast.parse(s)
b=s.encode()
h=(D/'host.src').read_text().replace('@ENV@',repr(env)).replace('@CODE@',base64.b64encode(b).decode()).replace('@HASH@',H(b))
ast.parse(h.split("<<'HOST'\n")[1].rsplit('\nHOST',1)[0])
with (D/(name+'.sh')).open('xb') as f:f.write(h.encode())
print(name,H(h.encode()),len(h))
