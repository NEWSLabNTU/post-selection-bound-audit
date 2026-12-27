set -eu
date -Is
/usr/bin/python3 -IBS - <<'PY'
"""CL1315 A6. Three fixed existing first-call admin records only, no process, file-set scan or binary access."""
import os,pwd,socket,stat,hashlib,json
from pathlib import Path
assert socket.gethostname()=='newslab-118-server' and pwd.getpwuid(os.getuid()).pw_name=='thsxw'
E='ed24a156c39f6b7a81c09a9a74cb7a9c2a39ed6d9548b6f220484c10fb9178e3'
H='c48e97a55bb5ef21f8b43df13e3df53bc87473ce533e2ac29d1c52e3991ce8cb'
N='utils_cython.cpython-310-x86_64-linux-gnu.so'
sub='densetnt/formal/native/'+N
def sha(b):return hashlib.sha256(b).hexdigest()
def existing(p,where):
    st=p.lstat()
    assert stat.S_ISREG(st.st_mode) and st.st_nlink==1 and st.st_uid==os.getuid() and stat.S_IMODE(st.st_mode)==0o600
    assert p.resolve(strict=True)==p and 0<st.st_size<=1048576
    raw=p.read_bytes()
    r=json.loads(raw)
    h=sha(json.dumps(r['build'],sort_keys=True,allow_nan=False,separators=(',',':')).encode())
    assert r['phase']=='actual' and h==H
    lib=set(r['loaded'])
    file,digest=r['origins']['utils_cython']
    assert len(lib)==99 and file==where+'/'+sub and r['build']['modules']['utils_cython']==digest==E
    return lib,file,sha(raw)
def family(p):
    n=Path(p).name
    if n==N:return N
    return next((k for k in ('libcudnn','libcuda','libcublas','libtorch','libmkl','libopenblas','libgomp','libpython','libnvrtc','libc.so','libstdc++','libm.so','libblas','liblapack') if n.startswith(k)),'unclassified')
z,f,h=existing(Path('/mnt/renegade/thsxw/cl1148_ctrain/dense_B2_cl1306_a02/all/20261006.0/actual'),'/home/thsxw/ndpnet_densetnt_dense_linux_20261202/run03')
print('B2 a02 06 phase_record',h,'build',H)
for j in (0,1):
    a,g,k=existing(Path('/home/thsxw/dense_B1_cl1306/all')/('20261006.'+str(j))/'actual','/home/thsxw/dense_n1zero118_20261213/sources')
    l,r=a-z,z-a
    print('B1 06 lane',j,'phase_record',k,'same_build',True,'common_paths',len(a&z),'raw_equal',a==z)
    print('exclusive_families',sorted(map(family,l)),sorted(map(family,r)),'only_recorded_native_origins',l=={g} and r=={f},'other_paths_equal',a-{g}==z-{f},'same_native_pin',E)
PY
date -Is
