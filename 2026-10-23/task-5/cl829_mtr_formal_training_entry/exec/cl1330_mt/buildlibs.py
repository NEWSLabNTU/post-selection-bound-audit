from pathlib import Path
import csv,hashlib
t=Path(__file__).resolve().parent
src=t/'review5/import06.sh'
assert hashlib.sha256(src.read_bytes()).hexdigest()=='b82ab7e1ff62e81382414bdc24a7ace6490d4365c4771e7884a0af7b65ae1394'
s=src.read_text()
add=""" assert hashlib.sha256(json.dumps(libs,sort_keys=True).encode()).hexdigest()=='ccef82fe254eb3e836e245a85642fc2fc4bc079b1d8af00aa3be3318a62bdb6b'
 for name,h in libs.items():
  assert name.startswith(('/home/thsxw/cl870_mtr_5090_short/src/','/usr/','/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/')) and ' (deleted)' not in name
  print('MAPPED',h,name)
"""
s=s.replace('except BaseException as e:',add+'except BaseException as e:').replace("(b'IMPORT ',b'HOLD_IMPORT ')","(b'IMPORT ',b'HOLD_IMPORT ',b'MAPPED ')")
f=t/'review5/code/ORIGINAL241.tsv'
assert hashlib.sha256(f.read_bytes()).hexdigest()=='97e8dd6e139f1a577563748c574a43c05e8e16981edfefaf6acd8d834151d585'
paths={r['seed']:r['sidecar'] for r in csv.DictReader(f.read_text().splitlines(),delimiter='\t')}
s=s.replace('sys.exit(p.returncode)',"""if p.returncode:sys.exit(p.returncode)
import stat
def stable_hash(f):
 a=f.lstat()
 assert f.resolve(strict=True)==f and stat.S_ISREG(a.st_mode)
 with f.open('rb') as fp:
  assert os.path.samestat(os.fstat(fp.fileno()),a)
  v=hashlib.sha256()
  for b in iter(lambda:fp.read(1024*1024),b''):v.update(b)
  z=os.fstat(fp.fileno())
  assert (z.st_size,z.st_mtime_ns,z.st_ctime_ns)==(a.st_size,a.st_mtime_ns,a.st_ctime_ns) and os.path.samestat(z,f.lstat())
 return v.hexdigest()
for seed,location in """+repr(paths)+""".items():
 f=Path(location)
 assert f.name.endswith('.ckpt.tensor_digests.json') and f.lstat().st_size<64*2**20 and f.lstat().st_nlink==1
 print('RECEIPT',seed,stable_hash(f))
drv=Path('/usr/lib/x86_64-linux-gnu')
for pattern in ('libcuda.so.610.57.04','libnvidia-*.so.610.57.04','libnuma.so.*','libnvJitLink.so.*','libgomp.so.*','libibverbs.so.*','libtinfo.so.*'):
 for f in sorted(drv.glob(pattern)):
  if not f.is_symlink():print('SYSTEM',stable_hash(f),f)
root=Path(env)/'lib/python3.10/site-packages'
for rel in ('nvidia/*/lib/*.so*','torch/lib/*.so*','h5py/*.so','h5py.libs/*.so*'):
 for f in sorted(root.glob(rel)):
  if not f.is_symlink():print('RUNTIME',stable_hash(f),f)
""")
s=s.replace("date -Is\n/usr/bin/nice","date -Is\ntest \"$(hostname)\" = newslab-server-241\ntest \"$(id -u)\" = 1000090\n/usr/bin/nice")
(t/'libs241.sh').open('xb').write(s.encode())
print(hashlib.sha256(s.encode()).hexdigest())
