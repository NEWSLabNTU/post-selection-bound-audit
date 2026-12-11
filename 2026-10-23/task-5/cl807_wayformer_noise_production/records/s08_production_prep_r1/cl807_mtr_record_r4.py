"""Preserve MTR comparison and timing; excess alone is record-only for CL807 seed 06."""
# r2 for seed 07 (supplement 03 041beb1f section 0 decision 1, signed by the owner): once the bound MTR run's own
# <output>/runs/<run_id>/run_end_record.json exists, no production operation ends or refuses because the MTR process
# has exited or its timing stream has stopped; the end record's path and SHA-256 are recorded instead. Until it exists,
# every r1 check runs unchanged (capture_live and validate_live are r1's capture and validate_sample, renamed).
import ast
from contextlib import contextmanager
from datetime import datetime
from hashlib import sha256
import json
import math
import os
from pathlib import Path
import statistics
import subprocess
import threading
import time

SOURCE=Path('/tmp3/thsxw_wf/cl807/s08_gates_r1')
GUARD=SOURCE/'bundle/cl788_wayformer_ledger_stage_b/code/gpu_rehearsal_r4.py'
GUARD_SHA='dcb15f83fa1cf35bbef9a5e664104765625b990e588fde975dbfe38d62b42f9a'
END_SCHEMA='cl99-run-end-record-v1'
END_STATES=('finished','controlled_stopped')

def kernels():
    raw=GUARD.read_bytes()
    if sha256(raw).hexdigest()!=GUARD_SHA:raise ValueError('registered guard source differs')
    constants={'MIG_UUID','MIG_PARENT','TRAIN_UUID','WINDOW_ROWS','POLL_SECONDS','EXCESS_RATIO'}
    functions={'timing_window','guard_decision','gpu0_admission'}
    selected=[]
    for node in ast.parse(raw).body:
        if isinstance(node,ast.FunctionDef) and node.name in functions:selected.append(node)
        elif isinstance(node,ast.Assign) and len(node.targets)==1 and isinstance(node.targets[0],ast.Name) and node.targets[0].id in constants:selected.append(node)
    if len(selected)!=len(constants)+len(functions):raise ValueError('registered guard definitions missing')
    env=dict(Path=Path,os=os,json=json,math=math,statistics=statistics,re=__import__('re'))
    exec(compile(ast.Module(body=selected,type_ignores=[]),str(GUARD),'exec'),env)
    return env

def load_control(spec):
    path=Path(spec['binding_path'])
    if path.parent!=SOURCE.parent/'s08_production_prep_r1':raise ValueError('MTR binding path outside preparation')
    raw=path.read_bytes()
    if sha256(raw).hexdigest()!=spec['binding_sha256']:raise ValueError('MTR control binding SHA differs')
    doc=json.loads(raw)
    if (doc['schema']!='cl807-mtr-training-watch-v1' or doc.get('cl807_seed')!=20261008
        or doc.get('excess_action')!='record_only'):raise ValueError('MTR binding schema differs')
    return doc

def identity(doc,full=True):
    pid=str(doc['pid'])
    command=(Path('/proc')/pid/'cmdline').read_bytes().split(b'\0')[:-1]
    ticks=(Path('/proc')/pid/'stat').read_text().split(') ',1)[1].split()[19]
    if command!=[s.encode() for s in doc['command']] or ticks!=doc['pid_start_ticks']:
        raise ValueError('protected MTR process identity changed')
    if full:
        for path,key in ((doc['config_path'],'config_sha256'),(doc['producer'],'producer_sha256')):
            if sha256(Path(path).read_bytes()).hexdigest()!=doc[key]:raise ValueError('protected MTR producer/config identity changed')
        rows=[json.loads(r) for r in Path(doc['lineage_path']).read_bytes().splitlines()]
        starts=[r for r in rows if r.get('kind')=='run_start']
        if not starts or starts[-1]['run_id']!=doc['run_id']:raise ValueError('protected MTR run identity changed')
    apps=subprocess.check_output(['nvidia-smi','--query-compute-apps=gpu_uuid,pid','--format=csv,noheader'],text=True)
    expected=(doc['gpu_uuid'],pid)
    actual={tuple(s.strip() for s in row.split(',')) for row in apps.splitlines() if row.strip()}
    if expected not in actual:raise ValueError('protected MTR process is not on its bound GPU')

def end_record_path(doc):
    path=Path(doc['output'])/'runs'/doc['run_id']/'run_end_record.json'
    if path.parent!=Path(doc['timing_path']).parent:raise ValueError('MTR end record path differs from the bound timing run directory')
    return path

def ended(doc):
    """The bound run's own end record, or None while it does not exist. The trainer creates the file and then writes
    it (no rename), so an empty or partial file is read again, five times at most, before it is refused."""
    path=end_record_path(doc)
    for attempt in range(6):
        try:raw=path.read_bytes()
        except FileNotFoundError:return None
        try:
            rec=json.loads(raw)
            break
        except ValueError:
            if attempt==5:raise ValueError('MTR end record is not readable JSON')
            time.sleep(0.2)
    if (rec.get('schema')!=END_SCHEMA or rec.get('run_id')!=doc['run_id'] or rec.get('terminal_state') not in END_STATES
        or rec.get('run_identity')!=doc['run_start_identity']['root_id']):raise ValueError('MTR end record does not name the bound run')
    return dict(path=str(path),sha256=sha256(raw).hexdigest(),terminal_state=rec['terminal_state'],
        completed_epochs=rec.get('completed_epochs'),seen_at=datetime.now().astimezone().isoformat(timespec='milliseconds'))

def unless_ended(doc,check):
    """r1's check while the bound run has no end record, else (None, end record). A failing check is set against the end
    record once more, because the trainer writes the record before its process exits; with no record it raises as in r1."""
    end=ended(doc)
    if end is not None:return None,end
    try:return check(),None
    except Exception:
        end=ended(doc)
        if end is None:raise
        return None,end

def capture_live(doc):
    k=kernels()
    identity(doc)
    path=Path(doc['timing_path'])
    if path.resolve()!=path:raise ValueError('MTR timing path changed resolution')
    sample=k['timing_window'](path,(doc['timing_device'],doc['timing_inode']))
    if sample['rows']!=k['WINDOW_ROWS'] or time.time()-sample['source_mtime']>60:
        raise ValueError('MTR baseline is not a fresh registered 60-step window')
    return dict(schema='cl807-mtr-parent-baseline-v1',captured_at=datetime.now().astimezone().isoformat(timespec='milliseconds'),
        pid=doc['pid'],pid_start_ticks=doc['pid_start_ticks'],run_id=doc['run_id'],baseline=sample)

def capture(doc):
    value,end=unless_ended(doc,lambda:capture_live(doc))
    if end is None:return value
    return dict(schema='cl807-mtr-parent-baseline-v1',captured_at=datetime.now().astimezone().isoformat(timespec='milliseconds'),
        pid=doc['pid'],pid_start_ticks=doc['pid_start_ticks'],run_id=doc['run_id'],baseline=None,mtr_end=end)

def validate_live(doc,base,floor=None):
    k=kernels();identity(doc,False)
    if (base['pid'],base['pid_start_ticks'],base['run_id'])!=(doc['pid'],doc['pid_start_ticks'],doc['run_id']):raise ValueError('MTR parent baseline identity differs')
    sample=k['timing_window'](Path(doc['timing_path']),(doc['timing_device'],doc['timing_inode']),
        base['baseline']['end_offset'] if floor is None else floor)
    if time.time()-sample['source_mtime']>60:raise ValueError('MTR timing stream stale')
    ratio,exceeded=k['guard_decision'](base['baseline'],sample)
    return sample,ratio,exceeded

def validate_sample(doc,base,floor=None):
    value,end=unless_ended(doc,lambda:validate_live(doc,base,floor))
    return value if end is None else (dict(mtr_end=end),None,False)

def admission_probe(doc):
    k=kernels()
    listing=subprocess.check_output(['nvidia-smi','-L'],text=True)
    apps=subprocess.check_output(['nvidia-smi','--query-compute-apps=gpu_uuid,pid','--format=csv,noheader'],text=True)
    k['gpu0_admission'](listing,apps,k['MIG_UUID'])
    base=capture(doc)
    time.sleep(k['POLL_SECONDS'])
    sample,ratio,exceeded=validate_sample(doc,base)
    return dict(baseline=base,interval=sample,ratio=ratio,exceeded=exceeded,threshold=k['EXCESS_RATIO'],excess_action='record_only',GPU_forward_calls=0)

def record_only_observer(original_observed,verify_identity):
    def observed():
        verify_identity()
        original_observed() # keeps original ratio and guard_exceeded in samples
        return False # threshold excess is not an abort decision for this 06 run
    return observed

def end_aware_observer(observed,doc,receipt,json_new):
    """The in-flight share: once the bound run's end record appears, record it once and stop watching MTR."""
    state={}
    def watch():
        if 'end' in state:return False
        value,end=unless_ended(doc,observed)
        if end is None:return value
        state['end']=end
        json_new(receipt.with_suffix('.mtr_end.json'),dict(mtr_end=end,run_id=doc['run_id'],protected_pid=doc['pid'],
            action='the bound MTR run ended during this share; MTR process and timing checks stop for the rest of the share'))
        return False
    return watch

@contextmanager
def gpu_context(run,purpose):
    # The original context still enforces MIG identity, occupancy, certificates,
    # task-volume floor and the completed registered Wayformer state.
    from cl807_gpu_admission import guarded
    from model import production_adapter
    from run_cl807_s08 import BINDINGS_SHA,SEED,local_path
    from wfledger.storage import json_new,json_verified
    from cl807_gates import need
    doc=run.training_control
    base=json.loads((run.root/'records/MTR_BASELINE.json').read_bytes())
    _,end=unless_ended(doc,lambda:identity(doc))
    with guarded(purpose,run.root) as monitor:
        if end is None:
            live,end=unless_ended(doc,lambda:validate_live(doc,base))
        if end is None:
            interval,ratio,exceeded=live
            monitor.path=Path(doc['timing_path'])
            monitor.identity=(doc['timing_device'],doc['timing_inode'])
            monitor.baseline=base['baseline']
            original_observed=monitor.observed
            monitor.observed=end_aware_observer(record_only_observer(original_observed,lambda:identity(doc,False)),doc,monitor.receipt,json_new)
            json_new(monitor.receipt.with_suffix('.mtr_admission.json'),dict(
                control_binding_sha256=run.control_identity['protected_training_binding_sha256'],
                baseline=base,interval=interval,ratio=ratio,guard_exceeded=exceeded,
                threshold=kernels()['EXCESS_RATIO'],excess_action='record_only',
                ruling_source_sha256=doc['ruling_source_sha256'],protected_pid=doc['pid'],run_id=doc['run_id']))
            monitor.thread=threading.Thread(target=monitor.monitor,daemon=True)
            monitor.thread.start()
        else:
            json_new(monitor.receipt.with_suffix('.mtr_admission.json'),dict(
                control_binding_sha256=run.control_identity['protected_training_binding_sha256'],
                baseline=base,mtr_end=end,mtr_checks='skipped: the bound MTR run has its end record',
                excess_action='record_only',ruling_source_sha256=doc['ruling_source_sha256'],protected_pid=doc['pid'],run_id=doc['run_id']))
        source=local_path('cl788_wayformer_ledger_stage_b/PRODUCTION_BINDINGS_CL788.json')
        adapter,loaded=production_adapter(json_verified(source,BINDINGS_SHA),SEED,'cuda:0')
        need(adapter.identity==run.ledger.header['model'],'actual loaded model differs from formal header')
        need(loaded['checkpoint']['sha256']==run.binding['checkpoint_sha256'],'actual checkpoint differs')
        yield adapter,monitor.measure
