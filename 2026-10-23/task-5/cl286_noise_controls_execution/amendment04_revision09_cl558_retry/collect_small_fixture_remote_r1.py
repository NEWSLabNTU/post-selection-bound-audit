"""Read-only post-run identity, opens/spawns/crosses and optional P3 checks."""
from pathlib import Path
import hashlib,json,os,sys
ROOT=Path(sys.argv[1])
assert ROOT.parent==Path('/home/thsxw/cl131/cl286_noise_controls_execution') and ROOT.name in ('cl540_p2_01','cl558_p2_01','cl540_p3_01')
def guard(event,args):
    if event=='open' and args and isinstance(args[0],(str,bytes)):
        p=Path(os.fsdecode(args[0]))
        if p.suffix.lower() in ('.h5','.hdf5'):raise RuntimeError('HDF5 forbidden')
        if args[2]&(os.O_WRONLY|os.O_RDWR|os.O_CREAT|os.O_TRUNC|os.O_APPEND):raise RuntimeError('remote writes forbidden')
sys.addaudithook(guard)
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def record(p):return dict(path=str(p),sha256=sha(p),value=json.loads(p.read_bytes()))
obs=[json.loads(l) for l in (ROOT/'fixture_observations.jsonl').read_text().splitlines()]
events=(ROOT/'inputs/events.txt').read_text().splitlines()
run=ROOT/'truth_run_01';names=['cl286_'+n+'.py' for n in ('analysis','runtime','truth','roles','controller','preflight')]
result=dict(root=str(ROOT),core_sha256={n:sha(ROOT/'amendment04'/n) for n in names},source_sha256={n:sha(ROOT/'source08'/n) for n in names},spawns=[r for r in obs if r['kind']=='before_spawn'],forbidden=[r for r in obs if r['kind'] in ('forbidden_open','hdf5_sentinel','truth_sentinel')],events=dict(opens=events.count('open'),closes=events.count('close'),identities=events.count('identity')),crosses=[record(p) for p in sorted(run.glob('cross_*.completed.json'))],terminal=record(run/'terminal.json'),roles=[record(p) for p in sorted(run.glob('*.actual.json'))])
if (ROOT/'P3_ACCEPTANCE.json').is_file():result['original89']=record(ROOT/'P3_ACCEPTANCE.json')
print(json.dumps(result,ensure_ascii=True))
