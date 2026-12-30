from pathlib import Path
from hashlib import sha256
from datetime import datetime
import re
p=Path(__file__).resolve().parent
t=Path('cl_mainline_coord_resume_20261226/takeover')
d=t/'P09_LIMITS_30J.md'
r=t/'CLAIMS_P09_LIMITS_30J.txt'
def sha(f):return sha256(f.read_bytes()).hexdigest()
def check(k,a,b):
    print(k,'observed',a,'expected',b,flush=True)
    if a!=b:raise ValueError(k)
check('order',sha(d),'0a3e9bc0bdc220cc19a965b54c2efc5c4531c4f2bef20595e44930be27b1f48a')
check('receipt',sha(r),'eb816c24b841d886f1aaa978eedcd107111b731f4a7b4c99efc43a37d4fd527d')
def pair(a,b):
    rows=b.read_text(encoding='utf-8-sig').splitlines()
    check(a.name,(rows[1],rows[-1]),('draft sha256 after fill: '+sha(a),'RESULT: PASS'))
pair(d,r)
order=d.read_text(encoding='utf-8-sig')
table={}
for k,f,h in re.findall(r'^(C\d+) \| (?:sha|exec) \| T5\\(.+?) \| ([a-f0-9]{64})',order,re.M):
    if k in ('C8450','C8451'):continue
    table[k]=Path(f)
    check(k,sha(table[k]),h)
check('local claims',len(table),22)
for a,b in [(7234,7235),(8890,8891),(8850,8851),(8802,8803),(8477,8478)]:
    pair(table['C'+str(a)],table['C'+str(b)])
cmd='python -B cl131_post_seed2_tools/phase_b/ssh_log.py 10.4.42.241 --script "D:/Codex/2026-10-23/task-5/cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/step_q3/step_q4/step_q5/sw02_pc/step_q7/step_30b/step_30d/g/h/limits/i/sw30i.sh" --timeout 600'
check('exact',order.split('```powershell\n')[1].splitlines()[0],cmd)
check('correspondence',table['C8890'].read_text(encoding='utf8').splitlines().count(cmd),1)
check('payload',table['C8892'].stat().st_size,29145)
log=table['C7189'].parent/'ssh_log'
dirs=[x.name for x in log.iterdir() if x.is_dir()]
check('next',len(dirs)+1,12895)
check('occupied',[x for x in dirs if x.startswith('12895_')],[])
now=datetime.now().astimezone()
print('now',now.isoformat())
check('inside',now.isoformat()[:16]>='2026-12-30T13:20' and now.isoformat()[:16]<'2026-12-30T14:20' and now.isoformat().endswith('+08:00'),True)
