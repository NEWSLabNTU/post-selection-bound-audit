"""Package the sole authorized runtime change and a guarded, detached score resume."""
import ast,base64,hashlib,json
from pathlib import Path
P=Path(__file__).resolve().parent
old=json.loads((P/'RUNTIME_BINDINGS_SUPP03_GPU0.json').read_text(encoding='utf-8'))
new=dict(old);data=(P/'score_and_analyze.py').read_bytes();ast.parse(data)
new['score_and_analyze.py']=hashlib.sha256(data).hexdigest()
assert new['score_and_analyze.py']=='6ea7478d606f39a66ac384f98ca1ceef09d4385aeaf1f7af2ecbd04d65e22589'
for name in ['cl197_runtime.py','seed_worker.py','statistics_core.py']:
    assert hashlib.sha256((P/name).read_bytes()).hexdigest()==old[name]
with (P/'RUNTIME_BINDINGS_SUPP04.json').open('x',encoding='utf-8') as f:json.dump(new,f,indent=2)
script="""nvidia-smi
set -eu
export CUDA_VISIBLE_DEVICES='' PYTHONDONTWRITEBYTECODE=1
python3 -B - <<'DEPLOY'
import base64,json,pathlib,hashlib,shutil,datetime,os
p=pathlib.Path('/mnt/evo/thsxw/womd_probe/stage1').resolve()
old=json.loads(base64.b64decode('OLD_MANIFEST'))
new=json.loads(base64.b64decode('NEW_MANIFEST'))
data=base64.b64decode('NEW_SOURCE')
sha=lambda q:hashlib.sha256(q.read_bytes()).hexdigest()
assert json.loads((p/'RUNTIME_BINDINGS.json').read_text())==old
assert all(sha(p/'code'/name)==want for name,want in old.items()),'STOP: predeployment runtime hash'
assert hashlib.sha256(data).hexdigest()==new['score_and_analyze.py']
stops={'STOP_worker_20261007':'b167613ee98b68c695404e588e7eadb77bd87b1855cf9f105fd99f51d3f1bbed',
       'STOP_controller_shared':'31bbe1b61a44d19cc7365211cfa37b81ac1789d511ccebad22254975af656461'}
assert {q.name for q in p.glob('STOP_*')}==set(stops),'STOP: unexpected stop markers'
for name,want in stops.items():assert sha(p/name)==want
assert shutil.disk_usage('/mnt/evo').free>=50_000_000_000,'STOP: disk below 50GB'
prior=[int((p/'CONTROLLER_LOCK').read_text().strip())]
prior += [json.loads(q.read_text())['pid'] for q in p.glob('LAUNCH_*.json')]
assert not any(pathlib.Path('/proc/%d'%pid).exists() for pid in prior),'STOP: prior PID currently exists'
preserve=['INPUT_SUMMARY.json','cache/WINDOWS.jsonl','INCLUDED_WINDOW_INDICES.json','INPUT_PROCESS_ACCESS.jsonl',
          'WOMD_TRUTH_ACCESS_20261007.jsonl','DONE_all_gate_shared','DONE_all_ledger_shared']
for seed in [20261007,20261008]:
    assert not list((p/('scores_%d'%seed)/'w').glob('*.json')),'STOP: unexpected completed scoring'
    for stage in ['gate','ledger']:
        marker=p/('DONE_%s_%d'%(stage,seed));done=json.loads(marker.read_text());preserve.append(marker.name)
        for rel,want in done['artifacts'].items():assert sha(p/rel)==want;preserve.append(rel)
assert len((p/'WOMD_TRUTH_ACCESS_20261007.jsonl').read_text().splitlines())==1
assert not (p/'WOMD_TRUTH_ACCESS_20261008.jsonl').exists()
before={rel:sha(p/rel) for rel in preserve}
archive=p/'stop03_archive';assert not archive.exists();archive.mkdir()
for source,dest in [(p/'code/score_and_analyze.py',archive/'score_and_analyze.py'),
                    (p/'RUNTIME_BINDINGS.json',archive/'RUNTIME_BINDINGS.json')]:
    assert p in source.resolve().parents and dest.resolve().parent==archive.resolve() and not dest.exists()
    source.rename(dest)
with (p/'code/score_and_analyze.py').open('xb') as f:f.write(data);f.flush();os.fsync(f.fileno())
with (p/'RUNTIME_BINDINGS.json').open('x') as f:json.dump(new,f,indent=2);f.flush();os.fsync(f.fileno())
assert all(sha(p/'code'/name)==want for name,want in new.items()),'STOP: postdeployment runtime hash'
assert {rel:sha(p/rel) for rel in preserve}==before,'STOP: protected artifacts changed'
for name,want in stops.items():
    source=p/name;dest=archive/name
    assert source.resolve().parent==p and dest.resolve().parent==archive.resolve() and not dest.exists()
    source.rename(dest);assert sha(dest)==want
audit=dict(time=datetime.datetime.now().astimezone().isoformat(),supplement04_sha256='c313a5cf5940c89b93891632692f0a86ab90b9b2f44e1e520847460db96af390',
           before_runtime=old,after_runtime=new,protected_artifact_hashes=before,archived_stops=stops,
           prior_failed_truth_reads=1,prior_pids_absent=prior,free_bytes=shutil.disk_usage('/mnt/evo').free)
with (p/'SUPP04_DEPLOYMENT_AUDIT.json').open('x') as f:json.dump(audit,f,indent=2)
with (p/'RUN_STATE.md').open('a') as f:
    f.write('\\n'+audit['time']+' Supplement04: archived STOP_worker_20261007 and STOP_controller_shared in stop03_archive/ without deletion. Preserved old scoring source and runtime binding there. Applied only approved 30-frame mask interface patch, pre/post SHA verified. Reuse completed gates, ledgers, cache; no new model forward. Resume score seed20261007 at window0 (one prior failed truth read), then seed20261008, then statistics.\\n')
    f.flush();os.fsync(f.fileno())
print('SUPP04_DEPLOYMENT_AUDIT '+json.dumps(audit,sort_keys=True))
DEPLOY
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
export MPLCONFIGDIR=/mnt/evo/thsxw/womd_probe/stage1/mpl
setsid nohup nice -n 19 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B /mnt/evo/thsxw/womd_probe/stage1/code/cl197_runtime.py --resume-reason 'Supplement04 approved mask-interface repair; reuse all completed gates and ledgers; resume score window0' > /mnt/evo/thsxw/womd_probe/stage1/controller_supp04.log 2>&1 < /dev/null &
pid=$!
printf 'CONTROLLER_SUPP04_PID=%s\\n' "$pid"
""".replace('OLD_MANIFEST',base64.b64encode(json.dumps(old).encode()).decode()).replace('NEW_MANIFEST',base64.b64encode(json.dumps(new).encode()).decode()).replace('NEW_SOURCE',base64.b64encode(data).decode())
with (P/'deploy_supp04_241.sh').open('x',encoding='utf-8',newline='\n') as f:f.write(script)
print('Packaged supplement04; scoring source SHA-256:',new['score_and_analyze.py'])
