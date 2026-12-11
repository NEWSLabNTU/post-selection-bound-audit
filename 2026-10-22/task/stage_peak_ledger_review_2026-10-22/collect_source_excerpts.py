"""Collect exact running source excerpts into one local evidence file."""
import base64,json,shlex,subprocess,pathlib,sys
remote=r'''
import hashlib,inspect,json,pathlib
import scenarionet.converter.nuplan.utils as su
import nuplan.planning.scenario_builder.nuplan_db.nuplan_scenario_filter_utils as nf
def sha(p): return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()
sp=pathlib.Path(inspect.getsourcefile(su.get_nuplan_scenarios)).resolve()
np=pathlib.Path(inspect.getsourcefile(nf.get_scenarios_from_db)).resolve()
yp=pathlib.Path('/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/convert_nuplan/src/nuplan-devkit/nuplan/planning/script/config/common/scenario_filter/all_scenarios.yaml')
lp=pathlib.Path('/mnt/disk1/thsxw/unitraj_av2_v1/code/gate_s_full_v0_1/gate_s_full_launcher.py')
ls=lp.read_text()
start=ls.index('scenarios=get_nuplan_scenarios')
end=ls.index('event(runtime,"recording_complete"',start)
print(json.dumps({'scenario_path':str(sp),'scenario_sha':sha(sp),'scenario_source':inspect.getsource(su.get_nuplan_scenarios),'nuplan_path':str(np),'nuplan_sha':sha(np),'nuplan_source':inspect.getsource(nf.get_scenarios_from_db),'yaml_path':str(yp),'yaml_sha':sha(yp),'yaml_source':yp.read_text(),'launcher_path':str(lp),'launcher_sha':sha(lp),'launcher_excerpt':ls[start:end]}))
'''
enc=base64.urlsafe_b64encode(remote.encode()).decode();boot=f"import base64;exec(base64.urlsafe_b64decode('{enc}').decode())"
cmd=' '.join(shlex.quote(x) for x in ['/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/convert_nuplan/bin/python','-B','-c',boot])
cp=subprocess.run(['ssh.exe','-o','BatchMode=yes','-o','ConnectTimeout=15','-i',r'C:\Users\12254\.ssh\id_ed25519','thsxw@10.4.42.243',cmd],capture_output=True,text=True,timeout=60)
if cp.returncode:sys.stderr.write(cp.stderr);raise SystemExit(cp.returncode)
x=json.loads(cp.stdout)
md=f'''# Running scenario-selection source excerpts

Collected read-only from the exact server environment used by the full conversion.

## ScenarioNet `get_nuplan_scenarios`

Path: `{x['scenario_path']}`  
SHA-256: `{x['scenario_sha']}`

```python
{x['scenario_source'].rstrip()}
```

## nuPlan `all_scenarios.yaml`

Path: `{x['yaml_path']}`  
SHA-256: `{x['yaml_sha']}`

```yaml
{x['yaml_source'].rstrip()}
```

## nuPlan `get_scenarios_from_db`

Path: `{x['nuplan_path']}`  
SHA-256: `{x['nuplan_sha']}`

```python
{x['nuplan_source'].rstrip()}
```

## Actual full-run launcher call

Path: `{x['launcher_path']}`  
SHA-256: `{x['launcher_sha']}`

```python
{x['launcher_excerpt'].rstrip()}
```

The ScenarioNet function overrides the YAML defaults with `remove_invalid_goals=true` and `timestamp_threshold_s=10`; it passes `worker=sequential`, `expand_scenarios=false`, `shuffle=false`, and the registered DB stems for one recording. The SQL source retains scene rows 3 through n-2, excluding the first two and last two DB scenes. Its left join permits untagged candidates when no type filter is supplied.
'''
out=pathlib.Path(__file__).with_name('SOURCE_EXCERPTS_2026-10-23.md');out.write_text(md,encoding='utf-8');print(out)
