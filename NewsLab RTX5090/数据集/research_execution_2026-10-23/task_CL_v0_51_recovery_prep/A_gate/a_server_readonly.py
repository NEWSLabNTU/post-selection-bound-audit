"""CL v0.51 step A.2: read-only inspection of gate (unitraj_cu128) and scene-writer (convert_nuplan) envs.
No SDK import: only importlib.util.find_spec on top-level packages, importlib.metadata, and source reads."""
import json,sys
from pathlib import Path
HERE=Path(__file__).resolve().parent;sys.path.insert(0,str(HERE.parent))
from common import run_remote,PY,CONVERT_PY

INSPECT=r'''
import hashlib,importlib.metadata,importlib.util,json,os,sys
from pathlib import Path
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def st(p):
    s=Path(p).stat();return {'size':s.st_size,'mtime_ns':s.st_mtime_ns,'ctime_ns':s.st_ctime_ns,'ino':s.st_ino}
CHAIN=[('__init__.py',3,'from metadrive.envs import'),('envs/__init__.py',1,'from metadrive.envs.metadrive_env import MetaDriveEnv'),
 ('envs/metadrive_env.py',2,'from metadrive.component.navigation_module.node_network_navigation import'),
 ('component/navigation_module/node_network_navigation.py',6,'from metadrive.component.pgblock.bottleneck import'),
 ('component/pgblock/bottleneck.py',2,'from metadrive.component.pgblock.create_pg_block_utils import'),
 ('component/pgblock/create_pg_block_utils.py',12,'from metadrive.component.road_network import Road'),
 ('component/road_network/__init__.py',1,'from metadrive.component.road_network.node_road_network import'),
 ('component/road_network/node_road_network.py',11,'from metadrive.utils.pg.utils import'),
 ('utils/pg/utils.py',14,'from metadrive.engine.physics_node import'),
 ('engine/__init__.py',1,'from metadrive.engine.engine_utils import'),
 ('engine/engine_utils.py',4,'from metadrive.engine.base_engine import BaseEngine'),
 ('engine/base_engine.py',15,'from metadrive.pull_asset import pull_asset'),
 ('pull_asset.py',9,'import filelock')]
out={'sys_executable':sys.executable,'realpath':os.path.realpath(sys.executable),'version':sys.version,'prefix':sys.prefix,
     'PYTHONPATH':os.environ.get('PYTHONPATH'),'sys_path':sys.path}
spec=importlib.util.find_spec('filelock')
fl={'origin':spec.origin if spec else None}
try:
    dist=importlib.metadata.distribution('filelock');fl['version']=dist.version
    files=[str(f) for f in (dist.files or [])];fl['dist_record_has__strict']=any(f.endswith('filelock/_strict.py') for f in files)
    meta=Path(dist.locate_file(''))/next((f for f in files if f.endswith('METADATA')),'')
    fl['metadata_file']=str(meta);fl['metadata_stat']=st(meta) if meta.is_file() else None
except importlib.metadata.PackageNotFoundError:fl['version']=None
if spec:
    pkg=Path(spec.origin).parent;fl['package_dir']=str(pkg);fl['init_sha256']=sha(spec.origin)
    init=Path(spec.origin).read_text(encoding='utf-8').splitlines()
    fl['init_strict_import_lines']=[[i+1,l] for i,l in enumerate(init) if '_strict' in l]
    s=pkg/'_strict.py';fl['_strict_exists']=s.is_file()
    if s.is_file():
        lines=s.read_text(encoding='utf-8').splitlines()
        fl['_strict_sha256']=sha(s);fl['_strict_stat']=st(s);fl['_strict_lines_50_85']=[[i+1,lines[i]] for i in range(49,min(85,len(lines)))]
        fl['_strict_module_level_probe_lines']=[[i+1,l] for i,l in enumerate(lines) if '_probe_link_follow_symlinks()' in l and not l.startswith((' ','\t'))]
out['filelock']=fl
md=importlib.util.find_spec('metadrive')
m={'origin':md.origin if md else None,'search_locations':list(md.submodule_search_locations or []) if md else None}
if md:
    base=Path(md.origin).parent;m['realpath']=os.path.realpath(base);rows=[]
    for rel,line,text in CHAIN:
        p=base/rel;row={'file':rel,'expected_line':line,'expected_text':text,'exists':p.is_file()}
        if p.is_file():
            L=p.read_text(encoding='utf-8').splitlines();row['sha256']=sha(p)
            row['line_text']=L[line-1] if len(L)>=line else None
            row['matches_at_expected_line']=row['line_text'] is not None and row['line_text'].startswith(text)
            row['top_level_occurrences']=[i+1 for i,l in enumerate(L) if l.startswith(text)]
        rows.append(row)
    m['chain']=rows;m['chain_complete_top_level']=all(r.get('top_level_occurrences') for r in rows)
out['metadrive']=m
for name in ('scenarionet','nuplan','unitraj'):
    s=importlib.util.find_spec(name);out[name+'_origin']=s.origin if s else None
print(json.dumps(out))
'''

BODY=r'''
INSPECT=__INSPECT__
envs={}
for label,py in (('gate_unitraj_cu128',__PY__),('writer_convert_nuplan',__CPY__)):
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
'''
def main():
    body=BODY.replace('__INSPECT__',repr(INSPECT)).replace('__PY__',repr(PY)).replace('__CPY__',repr(CONVERT_PY))
    d=run_remote(body,HERE/'server_readonly',timeout=300)
    print(json.dumps({'production_unchanged':True,'prod_sha':d['prod_before']['business_sha256'],'counts':d['prod_before']['counts']}))
if __name__=='__main__':main()
