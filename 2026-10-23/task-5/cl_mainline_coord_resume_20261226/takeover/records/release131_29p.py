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
 "rb": [
  "cl131_post_seed2_tools/REPORT_CL131_B.md",
  "6d360c30cc83ca3164f84c89330e1735f4bc5cd3f71c564a0ac4d2ef06e5986b"
 ],
 "cla": [
  "cl131_post_seed2_tools/SHA256SUMS_CL131_A.txt",
  "ec6f69150165caed2d30b78da4d294148d351ed0a305ef3af8638aff8a8a3dbd"
 ],
 "mtref": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/CLAIMS_PLAN_29P.txt",
  "00a08f9c87f4d9e63aaab42b27264cae8762bec339fd342a1782efdd00650952"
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
import io,tarfile
base=Path('cl131_post_seed2_tools')
A={l.split()[1].removeprefix('./'):l.split()[0] for l in v['cla'].splitlines() if len(l.split())==2}
B={l.split()[1].removeprefix('./'):l.split()[0] for l in v['manifestb'].splitlines() if len(l.split())==2}
target='tools/cl131/cache_build.py'
check('A pin',A[target],'fdafc9f08ac28cdb459d041a8a8957e7d470160f1f2f89702495473f49d6bea2')
for pack in ('phase_b/deploy.tar','phase_b/deploy_241.tar','phase_b/deploy_b8.tar'):
    data=(base/pack).read_bytes()
    check(pack,sha(data),B[pack])
    with tarfile.open(fileobj=io.BytesIO(data),mode='r:') as tf:
        rows=[i for i in tf if i.name.split('/')[-1]=='cache_build.py']
        print('ordinary module candidates',len(rows))
        if len(rows)!=1:continue
        ent=rows[0]
        if not ent.isfile() or ent.issym() or ent.islnk() or ent.size>100000 or '..' in ent.name or ent.name.startswith('/') or ent.name.removeprefix('./') not in (target,'cl131/cache_build.py','cache_build.py','code/cl131/cache_build.py'):
            print('member not opened, requires review')
            continue
        with tf.extractfile(ent) as f: b=f.read()
        print(pack,ent.name,ent.size,sha(b),'A exact',sha(b)==A[target])
        if sha(b)==A[target]:
            print('source location only, no extraction or installation')
    check('stable '+pack,sha((base/pack).read_bytes()),B[pack])

self_check()
print("ACCEPTED_CHECK",len(pins))
