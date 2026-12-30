from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[1]
A=T/'cl_mainline_coord_resume_20261226/takeover'
R=D/'records'
def ck(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y:raise SystemExit(1)
def read(p,h):
    ck('present '+str(p.name),p.is_file(),True)
    b=p.read_bytes()
    ck(p.name,hashlib.sha256(b).hexdigest(),h)
    return b.decode('utf-8-sig').splitlines()
def pair(p,h,c):
    r=read(p.with_name('CLAIMS_'+p.stem+'.txt'),c)
    ck('tail',r[-1],'RESULT: PASS')
    ck('binding',r[1],'draft sha256 after fill: '+h)
    return read(p,h)
import ast,sys,re
sources=[
 [
  "table2",
  "cl1329_keyan11\\four_tables_28f\\table2.py",
  "347c3d068e245d8185993f5e30c71031b01ca43843fc17608902d44adf5fef30"
 ],
 [
  "extensions",
  "cl1329_keyan11\\four_tables_28f\\extensions.py",
  "92938f040f6ca54ade1a4765a2363da469f901ec1723684c28d39e1f039a06fe"
 ],
 [
  "old_g",
  "cl1329_keyan11/four_tables_28g/old_g.py",
  "23dd39c0a8f1c9f1fa8e0c5c5e208c689691963c770135bc509a1f13ef9669ec"
 ],
 [
  "cells_g",
  "cl1329_keyan11/four_tables_28g/cells_g.py",
  "e4d8ebd57c316858b52968de4fd9bf9a4eaaba635e93252b419f673c1669b9c8"
 ],
 [
  "additions_g",
  "cl1329_keyan11/four_tables_28g/additions_g.py",
  "6aabb2055a26cb571442b541190b15464400a4ead67a6e9da3176f61b36ad609"
 ],
 [
  "job_g",
  "cl1329_keyan11/four_tables_28g/job_g.py",
  "05be78b70391f69de32b0e3f7218d4a540490dcd76048a3282d80fe0963f5625"
 ]
]
packed=[]
for key,path,pin in sources:
    data=(T/path).read_bytes()
    ck(key,hashlib.sha256(data).hexdigest(),pin)
    ast.parse(data)
    packed.append((key,data,pin))
r=read(D/'old_columns.sha','25dc198f083d37b03d7ccb59b7b911733a8fe883ebd1cab3c13b1abad08fc1ae')
ck('old anchor',len(r)==1 and re.fullmatch('[a-f0-9]{64}',r[0]) is not None,True)
job='modules='+ascii(packed)+'\nseal='+repr(r[0])+'\n'+"import hashlib,sys,types\ndef load():\n    for name,code,pin in modules:\n        if name in sys.modules or hashlib.sha256(code).hexdigest()!=pin:raise RuntimeError('code')\n        m=types.ModuleType(name)\n        m.__file__=name+'.py'\n        sys.modules[name]=m\n        exec(compile(code,m.__file__,'exec'),m.__dict__)\n    return m\nif __name__=='__main__':\n    m=load()\n    print(m.execute(seal,{k:h for k,b,h in modules}),flush=True)\n"
body=job.encode('ascii')
ast.parse(body)
digest=hashlib.sha256(body).hexdigest()
sh="set -eu\nnvidia-smi --help >/dev/null\numask 077\nulimit -c 0\nexport LC_ALL=C\nS=/home/thsxw/cl1329_b2_01/item28g01\nPY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python\ntest \"$(id -un)\" = thsxw\ntest \"$(hostname -I | tr ' ' '\\n' | grep -Fx 10.4.42.241)\" = 10.4.42.241\ntest -x \"$PY\"\ntest -d /home/thsxw/cl1329_b2_01\ntest \"$(df -Pk /home/thsxw/cl1329_b2_01 | awk 'NR==2{print $4}')\" -ge 10485760\ntest \"$(awk '/^MemAvailable:/{print $2}' /proc/meminfo)\" -ge 16777216\ntest ! -e \"$S\"\nmkdir -m 700 \"$S\"\ntest \"$(stat -c %a:%u \"$S\")\" = \"700:$(id -u)\"\ncd \"$S\"\ntest \"$(pwd -P)\" = \"$S\"\nset -C\ncat > worker.py <<'END_28G_PY'\n"+job+"END_28G_PY\ntest \"$(sha256sum worker.py | awk '{print $1}')\" = \"@SHA@\"\nset +e\ntimeout 3600s nice -n 19 ionice -c2 -n7 env -i PATH=/usr/bin:/bin HOME=/home/thsxw LANG=C.UTF-8 USER=thsxw CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 taskset -c 8,11,15,16,17,18,21,22 \"$PY\" -I -B -u \"$S/worker.py\" > worker.stdout 2> worker.stderr\nrc=$?\nset -e\nprintf '%s\\n' \"$rc\" > worker.rc\nif [ \"$rc\" != 0 ] || [ -s worker.stderr ]; then echo 'W28G-01 HOLD'; exit 3; fi\ntest -s overall.json && test -s additional.json && test -s receipt.json && test -s audit.jsonl || exit 4\nif printf 'BOTH\\n' | cmp -s - worker.stdout; then\n  echo 'W28G-01 OVERALL OK EXTRA STORED'\nelif printf 'POOL_GAP\\n' | cmp -s - worker.stdout; then\n  echo 'W28G-01 OVERALL OK EXTRA MISSING'\nelse\n  echo 'W28G-01 HOLD'\n  exit 5\nfi\n".replace('@SHA@',digest)
# Bound original wrapper's own static policy, without invoking its CLI.
wrap=read(T/'cl131_post_seed2_tools/phase_b/ssh_log.py','a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2')
policy={}
for line in wrap[9:11]:
    node=ast.parse(line).body[0]
    policy[node.targets[0].id]=re.compile(ast.literal_eval(node.value.args[0]))
for key in ('DENY','RM'):ck('wrapper '+key,bool(policy[key].search(sh)),False)
for word in ['DenseTNT','heldout','converted','/truth','/label','/stream','AB_HIST','AB_PROFILE','cl279_port']:
    ck('absent '+word,word in sh,False)
ck('shell payload marker',len(sh.splitlines())-len([l for l in sh.splitlines() if l=='END_28G_PY']),1)
file=D/'request28g.sh'
with file.open('xb') as f:f.write(sh.encode('ascii'))
ck('byte readback',file.read_bytes()==sh.encode('ascii'),True)
print('worker SHA256',digest)
print('request SHA256',hashlib.sha256(file.read_bytes()).hexdigest())
print('RESULT: PASS')
