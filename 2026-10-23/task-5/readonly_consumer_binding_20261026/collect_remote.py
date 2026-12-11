"""Standard-library-only, stdin executed, bounded read-only source collection."""
import ast
import base64
import hashlib
import json
import os
from pathlib import Path
import signal
import stat
import subprocess
import sys
import sysconfig
import time

SOURCE = Path('/mnt/disk1/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch')
EXPECTED = json.loads(EXPECTED_JSON)
MAX_BYTES = 2 * 1024**2
MAX_SOURCES = 40
result = {'schema':'readonly-consumer-source-binding-v1', 'started_ns':time.time_ns(),
          'files':[], 'missing':[], 'commands':[], 'metadata':{}, 'inventory':{},
          'project_configuration_status':'repository files only; no frozen training plan supplied',
          'scientific_imports_requested':False, 'server_writes_requested':False}
total = 0
sources = 0
saved = {}

def deadline(sig, frame): raise TimeoutError('bounded source read deadline')

def command(argv):
    row = subprocess.run(argv, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                         stderr=subprocess.PIPE, timeout=5, check=False)
    out = {'argv':argv, 'exit_code':row.returncode,
           'stdout':row.stdout.decode(errors='replace'), 'stderr':row.stderr.decode(errors='replace')}
    if len(row.stdout)+len(row.stderr)>128*1024: raise RuntimeError('command output bound')
    result['commands'].append(out)
    return out

def snapshot(s):
    return {k:getattr(s,k) for k in ('st_dev','st_ino','st_mode','st_size','st_mtime_ns','st_ctime_ns')}

def take(path, name, reason, is_source=False, expected=None):
    global total, sources
    path = Path(path)
    if str(path) in saved: return saved[str(path)]
    if not path.exists():
        result['missing'].append({'path':str(path),'reason':reason,'status':'ABSENT'})
        return None
    if path.is_symlink(): raise RuntimeError('symlink file requires separate binding: '+str(path))
    before = path.stat()
    if not stat.S_ISREG(before.st_mode): raise RuntimeError('not regular: '+str(path))
    if is_source and sources>=MAX_SOURCES: raise RuntimeError('40 source file limit before '+str(path))
    if total+before.st_size>MAX_BYTES: raise RuntimeError('2 MiB total limit before '+str(path))
    raw = path.read_bytes()
    after = path.stat()
    if snapshot(before)!=snapshot(after): raise RuntimeError('source changed during read: '+str(path))
    text = raw.decode('utf-8')
    digest = hashlib.sha256(raw).hexdigest()
    record = {'path':str(path),'resolved_path':str(path.resolve()),'local_name':name,
              'bytes':len(raw),'sha256':digest,'before':snapshot(before),'after':snapshot(after),
              'stable':True,'reason':reason,'is_source':is_source,
              'expected_sha256':expected,'matches_expected':None if expected is None else digest==expected,
              'data_b64':base64.b64encode(raw).decode('ascii')}
    result['files'].append(record); saved[str(path)] = text
    total += len(raw); sources += int(is_source)
    if expected is not None and digest != expected: raise RuntimeError('bound source hash mismatch: '+str(path))
    return text

def dist(name, site):
    paths = sorted(site.glob(name.replace('-','_')+'-*.dist-info'))
    if len(paths)>1: raise RuntimeError('ambiguous installed distribution '+name)
    if not paths:
        result['metadata'][name] = {'status':'ABSENT_IN_EXACT_SITE_PACKAGES','site':str(site)}
        return None
    d = paths[0]
    metadata = take(d/'METADATA','metadata/'+d.name+'/METADATA','installed distribution metadata')
    summary = {'dist_info':str(d),'installation_root':str(site),
               'fields':[line for line in metadata.splitlines() if line.startswith(('Name:','Version:','Requires-Python:'))]}
    for n in ('WHEEL','INSTALLER'):
        take(d/n,'metadata/'+d.name+'/'+n,'installed distribution metadata')
    # direct_url can include private repository credentials; deliberately not read.
    summary['direct_url_not_read'] = True
    result['metadata'][name] = summary
    return d

def project_file(relative, reason, expected=None):
    return take(SOURCE/relative,'project/'+relative,reason,relative.endswith('.py'),expected)

try:
    signal.signal(signal.SIGALRM,deadline); signal.alarm(100)
    gpu = command(['nvidia-smi'])
    if gpu['exit_code'] != 0: raise RuntimeError('nvidia-smi failed; stop')
    result['interpreter'] = {'sys_version':sys.version,'executable':sys.executable,
                              'realpath':os.path.realpath(sys.executable),'prefix':sys.prefix,
                              'flags':str(sys.flags),'sys_path':sys.path}
    site = Path(sysconfig.get_path('purelib'))
    result['interpreter']['purelib'] = str(site)
    if not str(site).startswith('/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/'):
        raise RuntimeError('unexpected installation root')
    for n in ('pytorch-lightning','lightning','lightning-fabric','torch'): dist(n,site)
    for relative, sha in EXPECTED.items(): project_file(relative,'comparison plan bound source',sha)
    # Only the registered repository entry locations; absent candidates are retained.
    entries=[]
    for relative in ('train.py','eval.py','test.py','validate.py','unitraj/train.py','unitraj/eval.py','unitraj/test.py','unitraj/validate.py'):
        content=project_file(relative,'registered repository train/evaluation entry candidate')
        if content is not None: entries.append({'path':relative,'text':content})
    result['inventory']['project_entry_candidates']=[x['path'] for x in entries]
    config_roots=[SOURCE/'configs',SOURCE/'unitraj/configs']
    configs=[]
    for cr in config_roots:
        if cr.is_dir():
            for p in sorted(cr.rglob('*')):
                if p.is_file() and p.suffix in ('.yaml','.yml'):
                    configs.append(str(p.relative_to(SOURCE)))
                    if len(configs)>200: raise RuntimeError('config inventory count limit')
    result['inventory']['project_yaml_paths_only']=configs
    # Hydra entry literals and the two requested model defaults, never credentials/env.
    selected=set()
    for entry in entries:
        tree=ast.parse(entry['text'])
        for node in ast.walk(tree):
            if isinstance(node,ast.Call) and isinstance(node.func,ast.Attribute) and node.func.attr=='main':
                kw={k.arg:k.value.value for k in node.keywords if isinstance(k.value,ast.Constant)}
                if 'config_path' in kw and 'config_name' in kw:
                    base=SOURCE/Path(entry['path']).parent/kw['config_path']
                    p=base/(kw['config_name']+'.yaml')
                    if not p.resolve().is_relative_to(SOURCE.resolve()): raise RuntimeError('Hydra config outside approved root')
                    selected.add(str(p.relative_to(SOURCE)))
    selected.update(x for x in configs if Path(x).stem in ('autobot','wayformer') or Path(x).name=='config.yaml')
    if len(selected)>8: raise RuntimeError('configuration selection exceeds narrow requested inputs')
    for relative in sorted(selected): project_file(relative,'repository Hydra/model template; not frozen training configuration')
    # Bound project factory files select concrete dataset/model classes.
    for relative in ('unitraj/datasets/__init__.py','unitraj/models/__init__.py'):
        project_file(relative,'project factories referenced by entry')
    pl = site/'pytorch_lightning'
    if not pl.is_dir():
        result['missing'].append({'path':str(pl),'status':'NO_BOUND_PROJECT_LIGHTNING_PACKAGE'})
    else:
        # Actual installed source paths for the explicit batch -> step chain.
        relatives=[
          'loops/training_epoch_loop.py','loops/evaluation_loop.py','loops/optimization/automatic.py',
          'loops/optimization/manual.py','loops/fetchers.py','loops/fit_loop.py',
          'trainer/call.py','trainer/trainer.py','strategies/strategy.py','strategies/single_device.py',
          'strategies/ddp.py','plugins/precision/precision.py','plugins/precision/amp.py',
          'plugins/precision/double.py','plugins/precision/half.py',
          'core/module.py','core/hooks.py','utilities/apply_func.py']
        for rel in relatives: take(pl/rel,'installed/pytorch_lightning/'+rel,'installed batch/precision/transfer/step chain',True)
        # Follow the installed implementation's direct helper dependency, only when cited.
        if any('lightning_fabric.utilities.apply_func' in t for p,t in saved.items() if str(pl) in p):
            take(site/'lightning_fabric/utilities/apply_func.py','installed/lightning_fabric/utilities/apply_func.py',
                 'direct installed Lightning move_data_to_device dependency',True)
    result['unshare_version']=command(['unshare','--version'])
    result['unshare_package']=command(['dpkg-query','-W','-f=${binary:Package}\t${Version}\t${source:Package}\t${source:Version}\n','util-linux'])
    doc=Path('/usr/share/doc/util-linux')
    result['unshare_package_doc_entries'] = sorted(p.name for p in doc.iterdir()) if doc.is_dir() else None
    result['unshare_source_availability']='version/package metadata only; no installed upstream C source registered or fetched'
    result['scientific_modules_loaded']=[n for n in sys.modules if n.split('.')[0] in ('torch','lightning','pytorch_lightning','unitraj','numpy')]
    if result['scientific_modules_loaded']: raise RuntimeError('scientific import unexpectedly present')
    result['status']='READ_COMPLETE'
except BaseException as exc:
    result['status']='STOPPED'
    result['error']=type(exc).__name__+': '+str(exc)
finally:
    result['source_file_count']=sources; result['total_file_bytes']=total
    result['finished_ns']=time.time_ns(); signal.alarm(0)
    print(json.dumps(result,separators=(',',':')),flush=True)
raise SystemExit(0 if result['status']=='READ_COMPLETE' else 1)
