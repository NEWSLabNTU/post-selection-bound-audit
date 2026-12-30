from pathlib import Path
from datetime import datetime
import hashlib
p=Path(__file__).resolve().parent
t=Path('cl_mainline_coord_resume_20261226/takeover')
d=t/'P09_SWG_30G.md'
r=t/'CLAIMS_P09_SWG_30G.txt'
def check(k,a,b):
    print(k,'observed',a,'expected',b,flush=True)
    if a!=b: raise ValueError(k)
def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()
check('dispatch',sha(d),'fc082af09516bc41c512284912d62c1a34ce54cebf491647ead8806a60efe8ca')
check('receipt',sha(r),'6d0cad1c756b30c58233c356d81f10d1bd8999d311c3975d73c098fc822368f3')
rc=r.read_text(encoding='utf-8-sig').splitlines()
check('pin',rc[1],'draft sha256 after fill: '+sha(d))
check('receipt',rc[-1],'RESULT: PASS')
doc=d.read_text(encoding='utf-8-sig').splitlines()
check('command',[x for x in doc if x.startswith('python -B')],['python -B cl131_post_seed2_tools/phase_b/ssh_log.py 10.4.42.241 --script "D:/Codex/2026-10-23/task-5/cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/step_q3/step_q4/step_q5/sw02_pc/step_q7/step_30b/step_30d/g/swg.sh" --timeout 600'])
for line in doc:
    if not line.startswith('C') or line.count(' | ')!=3:continue
    k,mode,path,h=line.split(' | ')
    if k in ('C8450','C8451'):
        check(k+' via original PASS only',any(x.startswith(k+' ') and x.endswith('observed '+h+' | MATCH') for x in rc),True)
    else:
        check(k,sha(Path(path[3:])),h)
for n,h in (p.parent.parent/'f'/'F30.md',p.parent/'G30_r2.md'),:
    for item in (n,h):
        lines=item.with_name('CLAIMS_'+item.stem+'.txt').read_text(encoding='utf-8-sig').splitlines()
        check(item.name,(lines[1],lines[-1]),('draft sha256 after fill: '+sha(item),'RESULT: PASS'))
check('size',(p.parent/'swg.sh').stat().st_size,25451)
for s in (Path.home()/'.codex/skills/research-core/SKILL.md',Path.home()/'.codex/skills/research-analysis/SKILL.md'):
    check(s.parent.name,s.parent.name+' '+sha(s) in Path('cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv').read_text(encoding='utf-8-sig').splitlines(),True)
names=[q.name for q in Path('cl131_post_seed2_tools/phase_b/ssh_log').iterdir() if q.is_dir()]
number=len(names)+1
print(datetime.now().astimezone().isoformat(),number,flush=True)
check('unoccupied',[x for x in names if x.startswith('%04d_'%number)],[])
print(number,flush=True)
