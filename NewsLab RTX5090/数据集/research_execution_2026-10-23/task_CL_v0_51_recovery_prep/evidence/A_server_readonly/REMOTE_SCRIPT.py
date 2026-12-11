
import hashlib,json,os,shutil,sqlite3,subprocess,sys,time
from pathlib import Path
P=Path('/mnt/disk1/thsxw/unitraj_av2_v1')
PROD_CFG=P/'configs/task_C_cross_stage_ledger_v1_0/production.json'
PROD_CFG_SHA='1fea061fd6537ea27f01a47fafac49291ede93b0faae82860f2a567474e7d7a3'
def sha(p):
    h=hashlib.sha256()
    with Path(p).open('rb') as f:
        for b in iter(lambda:f.read(1<<20),b''):h.update(b)
    return h.hexdigest()
def ticks(pid):
    p=Path('/proc',str(pid),'stat')
    try:raw=p.read_text()
    except FileNotFoundError:return None
    return int(raw.rsplit(')',1)[1].split()[19])
def prod_summary():
    assert sha(PROD_CFG)==PROD_CFG_SHA
    cfg=json.loads(PROD_CFG.read_text());db=Path(cfg['ledger_path'])
    c=sqlite3.connect(db.as_uri()+'?mode=ro',uri=True);c.row_factory=sqlite3.Row;c.execute('BEGIN')
    try:data={t:[dict(r) for r in c.execute('SELECT * FROM '+t+' ORDER BY rowid')] for t in ('reservations','artifacts','events','budgets','metadata')}
    finally:c.close()
    openers={}
    for p in (db,Path(str(db)+'-wal'),Path(str(db)+'-shm'),Path(cfg['endpoint']['path'])):
        r=subprocess.run(['fuser',str(p)],stdin=subprocess.DEVNULL,capture_output=True,text=True,timeout=30)
        openers[str(p)]={'exit_code':r.returncode,'pids':r.stdout.split()}
    return {'business_sha256':hashlib.sha256(json.dumps(data,sort_keys=True,separators=(',',':')).encode()).hexdigest(),
        'counts':{t:len(v) for t,v in data.items()},
        'unsettled':[{k:r[k] for k in ('token','task_id','state','reserved_bytes','actual_written_bytes','output_root')} for r in data['reservations'] if r['state'] in ('ACTIVE','HELD')],
        'openers':openers,'scheduler_893054_ticks':ticks(893054),'server_ns':time.time_ns(),'free_bytes':shutil.disk_usage(P).free}
GPU=subprocess.run(['nvidia-smi'],stdin=subprocess.DEVNULL,capture_output=True,text=True,timeout=30,check=True).stdout
PROD_BEFORE=prod_summary()

INSPECT="\nimport hashlib,importlib.metadata,importlib.util,json,os,sys\nfrom pathlib import Path\ndef sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()\ndef st(p):\n    s=Path(p).stat();return {'size':s.st_size,'mtime_ns':s.st_mtime_ns,'ctime_ns':s.st_ctime_ns,'ino':s.st_ino}\nCHAIN=[('__init__.py',3,'from metadrive.envs import'),('envs/__init__.py',1,'from metadrive.envs.metadrive_env import MetaDriveEnv'),\n ('envs/metadrive_env.py',2,'from metadrive.component.navigation_module.node_network_navigation import'),\n ('component/navigation_module/node_network_navigation.py',6,'from metadrive.component.pgblock.bottleneck import'),\n ('component/pgblock/bottleneck.py',2,'from metadrive.component.pgblock.create_pg_block_utils import'),\n ('component/pgblock/create_pg_block_utils.py',12,'from metadrive.component.road_network import Road'),\n ('component/road_network/__init__.py',1,'from metadrive.component.road_network.node_road_network import'),\n ('component/road_network/node_road_network.py',11,'from metadrive.utils.pg.utils import'),\n ('utils/pg/utils.py',14,'from metadrive.engine.physics_node import'),\n ('engine/__init__.py',1,'from metadrive.engine.engine_utils import'),\n ('engine/engine_utils.py',4,'from metadrive.engine.base_engine import BaseEngine'),\n ('engine/base_engine.py',15,'from metadrive.pull_asset import pull_asset'),\n ('pull_asset.py',9,'import filelock')]\nout={'sys_executable':sys.executable,'realpath':os.path.realpath(sys.executable),'version':sys.version,'prefix':sys.prefix,\n     'PYTHONPATH':os.environ.get('PYTHONPATH'),'sys_path':sys.path}\nspec=importlib.util.find_spec('filelock')\nfl={'origin':spec.origin if spec else None}\ntry:\n    dist=importlib.metadata.distribution('filelock');fl['version']=dist.version\n    files=[str(f) for f in (dist.files or [])];fl['dist_record_has__strict']=any(f.endswith('filelock/_strict.py') for f in files)\n    meta=Path(dist.locate_file(''))/next((f for f in files if f.endswith('METADATA')),'')\n    fl['metadata_file']=str(meta);fl['metadata_stat']=st(meta) if meta.is_file() else None\nexcept importlib.metadata.PackageNotFoundError:fl['version']=None\nif spec:\n    pkg=Path(spec.origin).parent;fl['package_dir']=str(pkg);fl['init_sha256']=sha(spec.origin)\n    init=Path(spec.origin).read_text(encoding='utf-8').splitlines()\n    fl['init_strict_import_lines']=[[i+1,l] for i,l in enumerate(init) if '_strict' in l]\n    s=pkg/'_strict.py';fl['_strict_exists']=s.is_file()\n    if s.is_file():\n        lines=s.read_text(encoding='utf-8').splitlines()\n        fl['_strict_sha256']=sha(s);fl['_strict_stat']=st(s);fl['_strict_lines_50_85']=[[i+1,lines[i]] for i in range(49,min(85,len(lines)))]\n        fl['_strict_module_level_probe_lines']=[[i+1,l] for i,l in enumerate(lines) if '_probe_link_follow_symlinks()' in l and not l.startswith((' ','\\t'))]\nout['filelock']=fl\nmd=importlib.util.find_spec('metadrive')\nm={'origin':md.origin if md else None,'search_locations':list(md.submodule_search_locations or []) if md else None}\nif md:\n    base=Path(md.origin).parent;m['realpath']=os.path.realpath(base);rows=[]\n    for rel,line,text in CHAIN:\n        p=base/rel;row={'file':rel,'expected_line':line,'expected_text':text,'exists':p.is_file()}\n        if p.is_file():\n            L=p.read_text(encoding='utf-8').splitlines();row['sha256']=sha(p)\n            row['line_text']=L[line-1] if len(L)>=line else None\n            row['matches_at_expected_line']=row['line_text'] is not None and row['line_text'].startswith(text)\n            row['top_level_occurrences']=[i+1 for i,l in enumerate(L) if l.startswith(text)]\n        rows.append(row)\n    m['chain']=rows;m['chain_complete_top_level']=all(r.get('top_level_occurrences') for r in rows)\nout['metadrive']=m\nfor name in ('scenarionet','nuplan','unitraj'):\n    s=importlib.util.find_spec(name);out[name+'_origin']=s.origin if s else None\nprint(json.dumps(out))\n"
envs={}
for label,py in (('gate_unitraj_cu128','/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'),('writer_convert_nuplan','/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/convert_nuplan/bin/python')):
    r=subprocess.run([py,'-B','-c',INSPECT],stdin=subprocess.DEVNULL,capture_output=True,text=True,timeout=120,cwd='/tmp')
    envs[label]={'python':py,'returncode':r.returncode,'stderr':r.stderr[-4000:],'data':json.loads(r.stdout) if r.returncode==0 else None}
# The gate's actual UniTraj source root (plan native_E.unitraj.root) and its base_dataset import line.
U=P/'isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch'
bd=U/'unitraj/datasets/base_dataset.py';L=bd.read_text(encoding='utf-8').splitlines()
unitraj={'root':str(U),'base_dataset_sha256':sha(bd),'base_dataset_lines_1_15':[[i+1,L[i]] for i in range(min(15,len(L)))],
  'metadrive_import_lines':[[i+1,l] for i,l in enumerate(L) if 'metadrive' in l and not l.startswith((' ','\t'))]}
E=P/'code/task_D_continuation_v0_27/E/code'
e={n:sha(E/n) for n in sorted(x.name for x in E.glob('*.py'))}
esrc=(E/'run_dynamic_autobot_sample.py').read_text(encoding='utf-8')
e_guard={k:(k in esrc) for k in ('addaudithook','RuntimeGuard','install_no_detach_boundary','runtime_contract','sync_font_discovery')}
# Historic production gate runs for batches 2-5 (read-only stat/small JSON fields only).
R=P/'runtime/task_D_train_s02_continuation_v0_27'
hist={}
for n in range(2,7):
    w=R/('train-s02-batch-%04d'%n);row={'exists':w.is_dir()}
    if w.is_dir():
        row['children']=sorted(x.name for x in w.iterdir())
        for f in ('ACCEPTED_BATCH.json','autobot.result.json','e_runtime_plan.json','admission.json'):
            p=w/f
            if p.is_file():row[f]={'stat':{'mtime_ns':p.stat().st_mtime_ns},'sha256':sha(p)}
        p=w/'e_runtime_plan.json'
        if p.is_file():
            ep=json.loads(p.read_text());row['e_runtime_plan_python']=ep.get('python');row['e_code_sha256']=ep.get('code_sha256')
        nl=w/'autobot_sample/native.log'
        if nl.is_file():
            t=nl.read_text(encoding='utf-8',errors='replace');row['native_log']={'bytes':len(t),'mtime_ns':nl.stat().st_mtime_ns,'sha256':sha(nl),
              'mentions':{k:t.count(k) for k in ('filelock','probe-link','os.link','Traceback','Warning')}}
        wid=w/'autobot_sample/writer_identity.json'
        if wid.is_file():row['writer_identity']=json.loads(wid.read_text());row['writer_identity_mtime_ns']=wid.stat().st_mtime_ns
    hist['batch_%d'%n]=row
RESULT={'envs':envs,'gate_unitraj':unitraj,'E_deployed_code_sha256':e,'E_entry_guard_tokens_present':e_guard,'production_gate_history':hist}

PROD_AFTER=prod_summary()

print('__RESULT__'+json.dumps({'gpu':GPU,'prod_before':PROD_BEFORE,'prod_after':PROD_AFTER,'result':RESULT},default=str),flush=True)
