"""Reconstruct the proposed passive installation, never execute its payload."""
import json,hashlib,zlib,base64,re,sys
from pathlib import Path
H=lambda b:hashlib.sha256(b).hexdigest()
T=Path.cwd()
D=T/'cl1330_keyan10/q6'
Q=T/'cl1330_hp_origin'
R=Q/'pc30_r2'
S=Q/'site30'
def review(x,pin):
 p=S/x
 b=(p/'install.sh').read_bytes()
 assert H(b)==pin
 index=(p/'pins.json').read_bytes()
 template=(S/'install.src').read_text()
 payload,=re.findall("b64decode\\('([A-Za-z0-9+/=]+)'\\)",b.decode())
 assert b==template.replace('__PACKAGE__',payload).replace('__INDEX__',H(index)).encode()
 files={n:bytes.fromhex(v) for n,v in json.loads(zlib.decompress(base64.b64decode(payload,validate=True))).items()}
 assert files.pop('pins.json')==index and {k:H(v) for k,v in files.items()}==json.loads(index)
 print('install/source',pin,H(template.encode()),'index',H(index))
 manifest={p:h for h,p in (line.split('\t') for line in (Q/'ac2.tsv').read_text().splitlines())}
 for n,b in files.items():
  assert not Path(n).is_absolute() and '..' not in Path(n).parts and Path(n).as_posix()==n
  if n=='reader_env/pyvenv.cfg':
   assert b==b'home = /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin\ninclude-system-site-packages = true\n'
   continue
  if n.startswith('ac2/'):
   assert H(b)==manifest[n[4:]]
   k=Q/n
  elif n in ('OWNER.txt','REQUEST.txt'):k=D/n
  elif n=='ac2.tsv': k=Q/n
  elif 'custody30/' in n:k=R/'site/custody30'/Path(n).name
  elif n=='outer/mount30.json':k=p/'mount30.json'
  elif n=='outer/authority30.py':k=D/'authority30.py'
  elif n in ('outer/dispatch30.py','outer/observer30.py','outer/ordinary_site.py'):k=S/Path(n).name
  else:k=R/Path(n).name
  assert b==k.read_bytes(),n
 m=json.loads(files['outer/mount30.json'])
 for n,h in m['desktop'].items():assert H((D/n).read_bytes())==h
 for n,h in m['programs'].items():assert H(files[n])==h
 assert len(files)==51 and len(manifest)==27
 z=(T/'cl131_post_seed2_tools/phase_b/ssh_log/10119_10.4.42.241/stdout.txt').read_bytes()
 assert H(z)=='8ccf946fa1bfe09f50b5947ec5a04f28c1bc03545939a1bc57d240d42e8d752f'
 for branch,item in m['offers'].items():
  assert ('branch/config/release '+branch+' '+item['config_sha']+' '+item['release_sha']).encode() in z
 assert m['origins'].encode() in z
 print('PASS member count',len(files),'ac2',len(manifest),'policy',H(files['outer/mount30.json']),m['tools'])
if __name__=='__main__':review(*sys.argv[1:])
