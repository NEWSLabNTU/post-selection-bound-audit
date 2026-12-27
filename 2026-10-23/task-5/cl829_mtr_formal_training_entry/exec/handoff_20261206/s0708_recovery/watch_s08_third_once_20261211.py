"""MTR WOMD 08: one checkpoint-only automatic recovery on 241."""
import hashlib, json, os, subprocess, sys, time
from pathlib import Path
from datetime import datetime, timezone

root=Path('/home/thsxw/mtr_formal_241')
ctl=root/'nas_s08_a0003'
lib=root/'nas_s07_a0005/nightwatch_20261209/lib/s0708_recovery'
pkg=root/'evo_nas_s08_a0003'
seed=20261008
old=root/'f08a0003'
new=root/'f08a0004'
tag='s08_a0004'
baseid='cl829-mtr-womd-s20261008-a0003'
newid='cl829-mtr-womd-s20261008-a0004'
cfgsha,recsha=sys.argv[1:3]
gpu='GPU-3eb3c46a-7a0c-61c4-0e7a-ff83d439a581'
claim=ctl/'once_s08_third.claim'
py=['/usr/bin/python3','-I','-S','-B']
sh=['/usr/bin/bash','--noprofile','--norc']

def read(p):
    return json.loads(p.read_bytes()) if p.is_file() else None

def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

def report(k, **d):
    print(datetime.now(timezone.utc).isoformat(),k,json.dumps(d,sort_keys=True),flush=True)

def stepfile(rid):
    files=list((root/'runs'/rid/'runs').glob('*/step_log_rank0.jsonl'))
    return files[0] if len(files)==1 and files[0].stat().st_size else None

def last(p):
    with p.open('rb') as f:
        f.seek(max(0,p.stat().st_size-8192))
        rows=f.read().split(b'\n')[:-1]
    return json.loads(rows[-1])

def alive(receipt):
    if not receipt:return False
    try:
        f=(Path('/proc')/str(receipt['pid'])/'stat').read_text().rsplit(')',1)[1].split()
        return f[0]!='Z' and f[19]==str(receipt['start_ticks'])
    except FileNotFoundError:return False

def check_bound_start():
    rec=pkg/'TARGET_NAS_PARSE_RECEIPT.json'
    cfg=pkg/'MTR_WOMD_S20261008_NAS.json'
    assert sha(rec)==recsha and sha(cfg)==cfgsha
    job,=[j for j in read(rec) if j['seed']==seed]
    assert job['mode']=='resume' and job['scientific_binding_equal_to_parent'] is True and job['config']['sha256']==cfgsha
    a=read(old/'s20261008/launch.json')
    f=stepfile(baseid)
    if not f:
        report('S08_THIRD_NO_FIRST_STEP_YET', child_alive=alive(a))
        return
    assert a['run_identity']==baseid and a['config_sha256']==cfgsha
    q=read(f.parent/'run_record.json')
    assert q['config_file_sha256']==cfgsha
    lin=root/'runs'/baseid/'RUN_LINEAGE.jsonl'
    starts=[r for r in map(json.loads,lin.read_bytes().splitlines()) if r['kind']=='run_start' and r['run_id']==f.parent.name]
    start,=starts
    assert start['root_id']==baseid
    assert q['binding_config_sha256']==start['binding_config_sha256']
    if 'binding_config_sha256' in job:
        assert q['binding_config_sha256']==job['binding_config_sha256']
    step=last(f)
    first=read(root/'nas_s08_a0002/once_s08_extra.claim')
    assert first['seed']==seed and first['attempt']=='s08_a0003'
    origin=job['resume']
    assert origin['epoch']==first['origin_epoch'] and origin['global_step']==first['step']
    assert step['epoch']>origin['epoch'] and step['global_step']>origin['global_step']
    report('S08_THIRD_FIRST_STEP_VERIFIED', pid=a['pid'], epoch=step['epoch'], batch=step['batch_idx'], step=step['global_step'])
    return q['binding_config_sha256']

def tool(name,*args,timeout=90):
    return subprocess.check_output(py+[str(lib/name),*map(str,args)],text=True,timeout=timeout)

def arm():
    binding=check_bound_start()
    if not binding:return
    assert alive(read(old/'s20261008/launch.json')) and alive(read(old/'serial_launch.json'))
    assert not (old/'serial_exit.json').exists()
    for n in ('make_s0708_facts.py','make_s0708_recovery_r2.py','make_s0708_launch.py','probe_s0708_template.sh','prepare_template.py'):
        assert (lib/n).is_file(),n
    assert not any(p.exists() for p in (claim,new,root/'evo_nas_s08_a0004',root/'nas_s08_a0004'))
    subprocess.run(['tmux','new-session','-d','-s','mtr08_third_once_1211','-n','watch','-c',str(ctl),
        'exec /usr/bin/python3 -I -S -B watch_s08_third_once_20261211.py '+cfgsha+' '+recsha+' --watch >>s08_third_watch.log 2>&1'],check=True)

def recover(binding):
    probe=ctl/'probe_s08_timeout.sh'
    if not probe.exists():tool('make_s0708_facts.py','probe',old.name,seed,baseid,probe)
    out=subprocess.check_output(sh+[str(probe)],text=True,timeout=45)
    p,=[json.loads(l.split(' ',1)[1]) for l in out.splitlines() if l.startswith('CL829_S0708_PROBE ')]
    assert p['attempt']==baseid and p['seed']==seed and p['other_seed_dirs']==['s20261008']
    assert p['driver_alive'] is False and p['child_alive'] is False
    e,=p['run_failed']
    if e['type']!='AcceleratorError' or 'launch timed out' not in e['message'] or 'launch timed out' not in (p['stderr_tail'] or ''):
        report('S08_THIRD_STOP_OTHER_FAILURE',type=e['type'])
        return 'stop'
    lastck=e.get('last_complete_checkpoint')
    if not lastck or not p['lineage_checkpoints'] or not any(a['checkpoint']==p['lineage_checkpoints'][-1]['checkpoint_path'] for a in p['nas_archive_complete']):
        report('S08_THIRD_STOP_NO_ARCHIVED_CHECKPOINT')
        return 'stop'
    row=p['lineage_checkpoints'][-1]
    assert row['epoch']==lastck['epoch'] and row['checkpoint_sha256']==lastck['checkpoint_sha256']
    assert 1<=row['epoch']<40
    stat=subprocess.check_output(['nvidia-smi','-i',gpu,'--query-gpu=pci.bus_id,memory.free','--format=csv,noheader,nounits'],text=True).strip()
    bus,free=[x.strip() for x in stat.split(',')]
    assert bus=='00000000:04:00.0'
    if int(free)<22528:
        report('S08_THIRD_WAIT_GPU1_MEMORY',free_mib=int(free))
        return 'wait'
    assert not any(p.exists() for p in (new,root/'evo_nas_s08_a0004',root/'nas_s08_a0004'))
    with claim.open('x') as f:
        f.write(json.dumps({'seed':seed,'attempt':tag,'origin_epoch':row['epoch'],'step':row['global_step'],'at':datetime.now(timezone.utc).isoformat()})+'\n')
    raw=ctl/'resume_s08_probe.out'
    base=ctl/'resume_s08_base.json'
    facts=ctl/'resume_s08_facts.json'
    raw.write_text(out)
    base.write_text(json.dumps(dict(tag=tag,seed=seed,later_seeds=[],failed_attempt=3,new_attempt=4,
        old_config_sha256=cfgsha,old_receipt_sha256=recsha,old_receipt_local=str(pkg/'TARGET_NAS_PARSE_RECEIPT.json'),
        old_work=old.name,old_package=pkg.name,old_control=ctl.name,old_driver='run_seeds_s08_a0003.py',
        package='evo_nas_s08_a0004',control='nas_s08_a0004',work=new.name,rehearse=False,rehearse_case=None)))
    tool('make_s0708_facts.py','facts',raw,base,facts)
    x=read(facts)['expect']
    assert x['mode']=='resume' and x['origin']['sha256']==row['checkpoint_sha256']
    tool('make_s0708_recovery_r2.py',facts)
    fd=lib/tag
    stage=ctl/'resume_s08_stage.out'
    s=subprocess.check_output(sh+[str(fd/f'stage_{tag}.sh')],text=True,timeout=340)
    stage.write_text(s)
    rec=root/'evo_nas_s08_a0004/TARGET_NAS_PARSE_RECEIPT.json'
    job,=read(rec)
    assert job['seed']==seed and job['mode']=='resume' and job['resume']==x['origin']
    assert job['binding_config_sha256']==binding and job['scientific_binding_equal_to_parent'] is True
    assert all(job[k]=='PASS' for k in ('resolve','check_flow','mtr_check_options','application_loader'))
    tool('make_s0708_launch.py',facts,stage)
    launch=fd/f'launch_verify_{tag}.sh'
    subprocess.run(sh+['-n',str(launch)],check=True)
    with (ctl/'resume_s08_launch.log').open('x') as f:
        subprocess.run(sh+[str(launch)],stdout=f,stderr=subprocess.STDOUT,check=True,timeout=1260)
    report('S08_THIRD_RESUME_VERIFIED',epoch=row['epoch'],step=row['global_step'])
    return 'used'

def watch():
    binding=check_bound_start()
    assert binding
    report('S08_THIRD_WATCH_ARMED', interval_seconds=600, automatic_resumes=1, seed=seed)
    while True:
        work,rid=(new,newid) if claim.exists() and new.exists() else (old,baseid)
        sd=work/'s20261008'
        c=read(sd/'launch.json')
        d=read(work/'serial_launch.json')
        se=read(work/'serial_exit.json')
        e=read(sd/'exit.json')
        f=stepfile(rid)
        if f:
            v=last(f)
            report('S08_THIRD_PROGRESS',attempt=rid,epoch=v['epoch'],batch=v['batch_idx'],step=v['global_step'],claim_used=claim.exists())
        if se and se.get('exit_code')==0 and (sd/'seed_complete.json').is_file():
            report('S08_THIRD_FINISHED',attempt=rid)
            return
        if work==new and se and se.get('exit_code')!=0:
            report('S08_THIRD_STOP_AFTER_ONE_RESUME')
            return
        if se and se.get('exit_code')!=0 and not alive(c) and not alive(d) and work==old:
            if claim.exists() or not e or e.get('exit_code')==0:
                report('S08_THIRD_STOP_NO_ELIGIBLE_CHILD_FAILURE')
                return
            if recover(binding)=='stop':return
        time.sleep(600)

if __name__=='__main__':
    os.umask(0o077)
    (watch if sys.argv[-1]=='--watch' else arm)()
