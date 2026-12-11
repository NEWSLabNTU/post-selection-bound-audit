"""Release metadata authoring; remote mode reads only explicitly named metadata/scalar file hashes."""
import argparse
from datetime import datetime
import hashlib
import json
from pathlib import Path
import shlex
import shutil
import subprocess
import sys

TASK=Path(__file__).resolve().parents[2]
WS=TASK.parent
PKG=TASK/'amendment03'
REMOTE='/home/thsxw/cl131/cl286_noise_controls_execution'
PY='/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'
SSH=r'C:\Windows\System32\OpenSSH\ssh.exe'
DESKPY=r'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe'
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def put(p,o):p.write_text(json.dumps(o,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')


def prepare():
    cfg=json.loads((TASK/'amendment01/config.json').read_text())
    cfg.update(desktop=dict(python=DESKPY,ssh=SSH,target='thsxw@10.4.42.241'),
               launch=dict(work=REMOTE,python=PY))
    root='/home/thsxw/womd_training/cl213/restart_v2/womd-s20261008-v2/runtime/womd-s20261008-v2/runs/84282ba2af3d479da07b27cf86a78bc9'
    cfg['training_watch']=dict(path=root+'/timing_rank0.jsonl',end_record=root+'/run_end_record.json',
                              format='train_entry.py on_train_batch_end monotonic timing, batch_idx 0 establishes epoch start',
                              interval_seconds=5,max_epoch_seconds=1800)
    authority=[
      ('冻结登记','cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md','2026-11-18T13:54:00+08:00'),
      ('补充说明 01','cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md','2026-11-18T15:43:00+08:00'),
      ('补充说明 02','cl275_noise_controls_v0_2/NOISE_CONTROLS_REGISTRATION_ADDENDUM_02_ERRATUM.md','2026-11-18T16:38:00+08:00'),
      ('补充说明 03','cl337_noise_addendum03/NOISE_CONTROLS_REGISTRATION_ADDENDUM_03_FROZEN.md','2026-11-19T16:59:00+08:00'),
      ('规格 v0.3','cl286_noise_controls_execution/SPEC_CL286_v0_3.md','源文件无独立签署时刻；2026-11-18 执行派发引用'),
      ('修订规格 v1.0','cl337_noise_addendum03/SPEC_CL286_AMENDMENT_01_v1_0.md','2026-11-19T16:59:00+08:00'),
      ('修订 03 派发','cl351_cl286_amendment03/PROMPT_CL286_AMENDMENT_03_DISPATCH.md','2026-11-19，UTC+08:00；源文件未给时分'),
      ('修订 01 冻结','cl286_noise_controls_execution/CODE_FREEZE_CL286_AMENDMENT_01.md','2026-11-19T17:52:27.5256781+08:00'),
      ('原执行派发 A','cl286_noise_controls_execution/PROMPT_CL286_DISPATCH_STAGE_A.md','2026-11-18，UTC+08:00；源文件未给时分'),
      ('原执行派发 B','cl286_noise_controls_execution/PROMPT_CL286_DISPATCH_STAGE_B.md','2026-11-18，UTC+08:00；源文件未给时分'),
      ('原始规格派发','cl286_noise_controls_execution/DISPATCH_CODEX_WRITE_SPEC_CL286.md','源文件所记时间；不补造签署时刻'),
      ('19:16 等待裁定','cl351_cl286_amendment03/RULINGS_2026-11-19_1916_cl168_permits_to_round28.md','2026-11-19T19:16:00+08:00')]
    dest=TASK/'amendment03_authority';dest.mkdir(exist_ok=True)
    cfg['access_authorities']=[]
    for name,source,stamp in authority:
        p=WS/source;target=dest/p.name
        if target.exists():assert sha(target)==sha(p)
        else:shutil.copyfile(p,target)
        cfg['access_authorities'].append(dict(name=name,path=REMOTE+'/amendment03_authority/'+p.name,sha256=sha(p),signed_at=stamp))
    source_records={
      '20261006':('cl182_seed1_scoring_store_b6/REPORT_CL182.md','13,27,30,33-35'),
      '20261007':('cl151_seed2_dev_scoring/REPORT_CL151.md','4,44,48-55'),
      '20261008':('cl167_seed3_scoring_and_descriptives/REPORT_CL167.md','25-27')}
    cfg['historical_scoring']={s:dict(entry='cl131.scoring.score_window',
        ego_scorer_sha256='2c422b8302c84369941da6d15eb42ccc5c90c3ce3c6a28035719e65a931c7bb5',
        reference_predictors_sha256='c742eae5f289b9b1df5e3c86caf8b3394b40837e5aae932980cc60ef7dc6d9bb',
        source=src,source_lines=lines,source_sha256=sha(WS/src),
        distinction='Historical provenance from execution record, not a fresh J_S0 reproduction. Exact historical per-file scoring.py attestation: 查不到; recorded CL131 tools identity is in the cited record.')
        for s,(src,lines) in source_records.items()}
    old=json.loads((TASK/'amendment01/config.json').read_text())
    assert all(cfg[k]==v for k,v in old.items())
    put(PKG/'config.json',cfg)
    return cfg


def binding_skeleton(cfg):
    P='/home/thsxw/cl131'
    b=dict(freeze_sha256=None,files={},seeds={},cross_permitted=None)
    score=[P+'/formal_s20261006/cl182/scoring/out',P+'/cl151_scoring/out',P+'/formal_s20261008/cl167/scoring/out']
    desc=[P+'/formal_s20261006/cl182/desc/out',P+'/cl152_desc/out',P+'/formal_s20261008/cl167/desc/out']
    unlock=[P+'/formal_s20261006/cl182/unlock_scoring.json',P+'/cl151_scoring/unlock_scoring.json',P+'/formal_s20261008/cl167/unlock_scoring.json']
    u32=[P+'/formal_s20261006/cl182/posthoc/s1/cl155_A/out/T2_A2_candidate_count.csv',P+'/cl155_posthoc/out/T2_A2_candidate_count.csv',P+'/cl169_posthoc_s3/s3/cl155_A/out/T2_A2_candidate_count.csv']
    def add(key,path,want=None):b['files'][key]=dict(path=path,sha256=want)
    for i,s in enumerate(('20261006','20261007','20261008')):
        src=dict(ledger=P+'/formal_s'+s+'/ledger',actions=score[i]+'/actions.csv',windows=score[i]+'/windows.csv',
                 t1=desc[i]+'/T1_B1.csv',unlock=unlock[i],u32=u32[i],support_windows=score[i]+'/windows.csv')
        for field in ('actions','windows'):
            src[field+'_spec']='list::'+REMOTE+'/amendment03_inputs/ORIGINAL_SCALARS.sha256::'+src[field]
        for field in ('actions','windows','t1','unlock','u32'):
            add(s+'_'+field,src[field],cfg['input_sha256'][s][field])
        add(s+'_support_windows',src['support_windows'],cfg['input_sha256'][s]['windows'])
        add(s+'_ledger_header',src['ledger']+'/HEADER.json',cfg['ledger_headers'][s])
        add(s+'_ledger_index',src['ledger']+'/LEDGER.jsonl')
        b['seeds'][s]=src
    for key,path in dict(p12=P+'/cl183_seed1/cl168/out/p12/window_cross.csv',p13=P+'/cl183_seed1/cl168/out/p13/window_cross.csv',
                         p23=P+'/cl168_cross_seed/out/window_cross.csv',seal=REMOTE+'/stageB/gates/PREDICTION_SHA256_CL286.txt').items():
        b[key]=path;add(key,path,cfg['input_sha256'][key])
    add('cache_header',cfg['paths']['cache']+'/HEADER.json',cfg['cache_header_sha256'])
    add('cache_index',cfg['paths']['cache']+'/WINDOWS.jsonl')
    return b


def inventory(cfg,b):
    argv=[SSH,'-T','-o','BatchMode=yes','-o','StrictHostKeyChecking=yes','-o','PreferredAuthentications=publickey',
          '-o','ConnectTimeout=30','-o','ServerAliveInterval=30','-o','ServerAliveCountMax=6','thsxw@10.4.42.241',shlex.quote(PY)+' -B -']
    script='''import hashlib,json,pathlib,sys,datetime
files=INPUT
out={"at":datetime.datetime.now().astimezone().isoformat(),"python":sys.version,"executable":sys.executable,"files":{},"registration":{}}
def digest(path):
 h=hashlib.sha256()
 with path.open('rb') as f:
  for block in iter(lambda:f.read(1048576),b''):h.update(block)
 return h.hexdigest()
for key,item in files.items():
 p=pathlib.Path(item['path'])
 assert p.suffix.lower() not in ('.h5','.hdf5','.npz','.ckpt')
 got=digest(p)
 if item['sha256'] is not None and got!=item['sha256']:raise ValueError('metadata hash mismatch: '+key)
 out['files'][key]=dict(path=str(p),sha256=got,bytes=p.stat().st_size)
 if key.endswith('_unlock'):
  u=json.loads(p.read_text());reg=pathlib.Path(u['registration_path'])
  assert reg.suffix=='.md'
  got=digest(reg)
  if got!=u['registration_sha256']:raise ValueError('unlock registration mismatch')
  out['registration'][key]=dict(path=str(reg),sha256=got)
import numpy,h5py
out['numpy']=numpy.__version__;out['h5py']=h5py.__version__
print(json.dumps(out,ensure_ascii=True,indent=2))
'''.replace('INPUT',repr(b['files']))
    done=subprocess.run(argv,input=script.encode(),capture_output=True)
    (TASK/'amendment03_checks/METADATA_INVENTORY.stderr.txt').write_bytes(done.stderr)
    if done.returncode:raise RuntimeError(done.stderr.decode('utf-8','replace'))
    result=json.loads(done.stdout)
    put(TASK/'amendment03_checks/METADATA_INVENTORY_241.json',result)
    for key,item in result['files'].items():b['files'][key]=dict(path=item['path'],sha256=item['sha256'])
    for key,item in result['registration'].items():b['files'][key+'_registration']=item
    inputs=TASK/'amendment03_inputs';inputs.mkdir(exist_ok=True)
    listing=inputs/'ORIGINAL_SCALARS.sha256'
    listing.write_text(''.join(f"{cfg['input_sha256'][s][field]}  {src[field]}\n" for s,src in b['seeds'].items() for field in ('actions','windows')),encoding='utf-8')
    b['files']['original_scalar_sha_list']=dict(path=REMOTE+'/amendment03_inputs/'+listing.name,sha256=sha(listing))
    for item in cfg['access_authorities']:
        b['files']['authority_'+Path(item['path']).stem]=dict(path=item['path'],sha256=item['sha256'])
    put(TASK/'BINDINGS_CL286_TRUTH.json',b)
    print('metadata inventory verified:',len(result['files']),'files; HDF5 opens/gets=0; cross_permitted=null')

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--inventory',action='store_true');a=p.parse_args()
    cfg=prepare()
    if a.inventory:inventory(cfg,binding_skeleton(cfg))
    else:print('config prepared; old fields unchanged')
