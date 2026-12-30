from pathlib import Path
from hashlib import sha256
import sys,json,re
def sha(x):return sha256(x).hexdigest()
def check(key,value,ref):
    print(key,'observed',value,'expected',ref,flush=True)
    if type(value)!=type(ref) or value!=ref:raise SystemExit(1)
def self_check():check('self',sha(Path(__file__).read_bytes()),sys.argv[1])
self_check()
pins={
 "manifestb": [
  "cl131_post_seed2_tools/SHA256SUMS_CL131_B.txt",
  "4a24c4bf8e427a78bc1ea89b47e1873968ffbc0637176d2f4e41b189ecda3007"
 ],
 "cla": [
  "cl131_post_seed2_tools/SHA256SUMS_CL131_A.txt",
  "ec6f69150165caed2d30b78da4d294148d351ed0a305ef3af8638aff8a8a3dbd"
 ],
 "r131": [
  "cl_mainline_coord_resume_20261226/takeover/records/release131_29p.txt",
  "7f91af0fa0974e7ff6a85d8bbf82b2604a2ca3433ce6878882814e6207b45c0e"
 ]
}
v={}
for k,(file,h) in pins.items():
    data=Path(file).read_bytes()
    check(k,sha(data),h)
    v[k]=data.decode('utf-8-sig').replace('\r\n','\n')
    if k.endswith('_r'):
        lines=v[k].strip().splitlines()
        check('filled '+k,lines[1],'draft sha256 after fill: '+pins[k[:-2]][1])
        check('pass '+k,lines[-1],'RESULT: PASS')
import tarfile,io
p=Path('cl131_post_seed2_tools/phase_b/deploy_241.tar')
h='f42ff5f8d4e609285b7e945d077277bb8c990c3488f0c3dd4ba56f0e0e3dbdb5'
u='fdafc9f08ac28cdb459d041a8a8957e7d470160f1f2f89702495473f49d6bea2'
check('B',v['manifestb'].splitlines()[16],h+'  phase_b/deploy_241.tar')
check('A',v['cla'].splitlines()[24],u+'  ./tools/cl131/cache_build.py')
data=p.read_bytes()
check('archive',sha(data),h)
with tarfile.open(fileobj=io.BytesIO(data),mode='r:') as tf:
    m=[i for i in tf if i.name.split('/')[-1]=='cache_build.py']
    check('one member',len(m),1)
    e=m[0]
    check('ordinary',[e.name,e.size,e.isfile(),e.issym(),e.islnk()],['./cl131/cache_build.py',15357,True,False,False])
    with tf.extractfile(e) as f:b=f.read()
check('member',sha(b),u)
output=Path('cl_mainline_coord_resume_20261226/takeover/records/release131_29p_source/cache_build.py')
output.parent.mkdir(exist_ok=False)
with output.open('xb') as f:f.write(b)
check('readback',sha(output.read_bytes()),u)
check('archive after',sha(p.read_bytes()),h)
print('REFERENCE COPY ONLY, NO IMPORT OR INSTALL')

self_check()
print("ACCEPTED_CHECK",len(pins))
