"""CL829 tonight-only MTR WOMD 07. No invocation touches the running attempt.
--rehearse: use known stopped a0004 through stage and validation; no training.
--once: an explicitly armed caller may attempt one CUDA-timeout-only resume of
a0005 before 08:00 Taipei. It is deliberately not called by watch.sh.
"""
import hashlib,json,os,subprocess,sys
from datetime import datetime
from pathlib import Path

HOME=Path(__file__).resolve().parent
ROOT=Path('/home/thsxw/mtr_formal_241')
TOOLS=HOME/'lib/s0708_recovery'
SEED=20261007
TS_END=datetime.fromisoformat('2026-12-10T08:00:00+08:00').timestamp()
BINDING='e104b3bcb40aa26bef228fe66c9a9387c36f132ffa7e538a8317e51b7db19241'
GPU='GPU-3eb3c46a-7a0c-61c4-0e7a-ff83d439a581'
KNOWN={
  4: ('7365156ae09c2ace309ed06e3b3b6e957e6b8687c7afbc53d22a43e5b58cb622','e0387e78f740a1e0f49ca3dfe9f806b8f02be2ccee5aa5bae2fe1d10f317b551'),
  5: ('c9fc1cce95855cd56f096899c5bacff8ee2f70c08a219d375b41f7df1f1ea242','bd61e6520cc523106b72e4a0f88b0d8aed21283929fc9e07b87e51cff9d6b908'),
}
PY=['/usr/bin/python3','-I','-S','-B']
SH=['/usr/bin/bash','--noprofile','--norc']
ALLOWED=('fields.run_identity.','fields.output_dir.','fields.controlled_stop.',
         'fields.formal_run_application.','fields.parent_roots.','fields.verification_roots.',
         'fields.approved_verification_rule_version.','mtr.registration.','mtr.restart','mtr.mount_status_path')

def begin(code):
    print('NIGHT_RESUME',datetime.now().astimezone().isoformat(),code,flush=True)

def only_line(output,key):
    item,=[l[len(key):] for l in output.splitlines() if l.startswith(key)]
    return json.loads(item)

def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

def from_tool(name,*args,timeout=60):
    return subprocess.check_output(PY+[str(TOOLS/name),*map(str,args)],text=True,encoding='utf-8',timeout=timeout)

def leaves(d,pre=''):
    if isinstance(d,dict) and d:
        return {k:v for key,val in d.items() for k,v in leaves(val,pre+key+'.').items()}
    return {pre:d}

def gpu_ok():
    txt=subprocess.check_output(['nvidia-smi','--query-gpu=index,uuid,memory.free','--format=csv,noheader,nounits'],
                                text=True,timeout=20)
    return any(i=='1' and uid==GPU and int(free)>=22528
               for i,uid,free in (tuple(x.strip() for x in line.split(',')) for line in txt.splitlines()))

def exclusive(p,contents):
    with p.open('x',encoding='utf-8') as f:
        f.write(contents)

def build(old,new,live):
    oldtag=f's07_a{old:04d}';tag=f's07_a{new:04d}'
    old_attempt=f'cl829-mtr-womd-s{SEED}-a{old:04d}'
    old_package='evo_nas_'+oldtag
    orig=ROOT/old_package
    oldwork=f'f{700+old:03d}'
    newwork='f706' if live else 'f_rehearse_night_1209'
    pkg='evo_nas_'+tag if live else str((HOME/'rehearsal_package').relative_to(ROOT))
    ctrl='nas_'+tag if live else str((HOME/'rehearsal_control').relative_to(ROOT))
    oldcfg,oldparse=KNOWN[old]
    config_name=f'MTR_WOMD_S{SEED}_NAS.json'
    oldreceipt=orig/'TARGET_NAS_PARSE_RECEIPT.json'
    assert digest(orig/config_name)==oldcfg and digest(oldreceipt)==oldparse
    probe=HOME/f'probe_{tag}.sh'
    if not probe.exists():
        from_tool('make_s0708_facts.py','probe',oldwork,SEED,old_attempt,probe)
    output=subprocess.check_output(SH+[str(probe)],text=True,encoding='utf-8',timeout=45)
    p=only_line(output,'CL829_S0708_PROBE ')
    assert p['attempt']==old_attempt and p['seed']==SEED
    if p.get('child_alive') is True or p.get('driver_alive') is True:
        begin('WATCH_ONLY_STILL_RUNNING')
        return
    if not (p.get('child_alive') is False and p.get('driver_alive') is False
            and (p.get('exit.json') or {}).get('exit_code',0)!=0 and (p.get('serial_exit') or {}).get('exit_code',0)!=0):
        begin('STOP_UNCONFIRMED_EXIT')
        return
    failure,=p['run_failed']
    if (failure['type']!='AcceleratorError' or 'launch timed out' not in failure['message']
            or 'launch timed out' not in (p.get('stderr_tail') or '')):
        begin('STOP_NOT_CUDA_LAUNCH_TIMEOUT')
        return
    assert p.get('other_seed_dirs')==[f's{SEED}']
    if live:
        assert datetime.now().timestamp()<TS_END
        if not gpu_ok():
            begin('WAIT_GPU1_MEMORY')
            return
        # Exclusive claim before any files for a real attempt are created.
        exclusive(HOME/'once.claim',datetime.now().astimezone().isoformat()+' '+tag+'\n')
    raw=HOME/f'{tag}_probe.out'
    exclusive(raw,output)
    base=HOME/f'{tag}_base.json'
    exclusive(base,json.dumps(dict(tag=tag,seed=SEED,later_seeds=[],failed_attempt=old,new_attempt=new,
                        old_config_sha256=oldcfg,old_receipt_sha256=oldparse,old_receipt_local=str(oldreceipt),
                        old_work=oldwork,old_package=old_package,old_control='nas_'+oldtag,
                        old_driver=f'run_seeds_{oldtag}.py',package=pkg,control=ctrl,work=newwork,
                        rehearse=False,rehearse_case=None)))
    facts=HOME/f'{tag}_facts.json'
    from_tool('make_s0708_facts.py','facts',raw,base,facts)
    f=json.loads(facts.read_bytes())
    expected=f['expect']
    assert expected['mode']=='resume' and expected['origin']['epoch']>=28
    from_tool('make_s0708_recovery_r2.py',facts)
    folder=TOOLS/tag
    output=subprocess.check_output(SH+[str(folder/f'stage_{tag}.sh')],text=True,encoding='utf-8',timeout=340)
    stage=HOME/f'{tag}_stage.out'
    exclusive(stage,output)
    parsed=only_line(output,'CL829_S0708_PREPARED ')
    job,=parsed
    assert job['seed']==SEED and job['mode']=='resume' and job['resume']==expected['origin']
    assert job['binding_config_sha256']==BINDING and job['scientific_binding_equal_to_parent'] is True
    assert all(job[x]=='PASS' for x in ('resolve','check_flow','mtr_check_options','application_loader'))
    candidate=ROOT/pkg/config_name
    assert digest(candidate)==job['config']['sha256']
    a,b=leaves(json.loads((orig/config_name).read_bytes())),leaves(json.loads(candidate.read_bytes()))
    bad=[k for k in set(a)|set(b) if a.get(k)!=b.get(k) and not k.startswith(ALLOWED)]
    assert not bad,bad
    from_tool('make_s0708_launch.py',facts,stage)
    launch=folder/f'launch_verify_{tag}.sh'
    subprocess.run(SH+['-n',str(launch)],check=True)
    begin(f'READY seed=07 mode=resume epoch={job["resume"]["epoch"]} step={job["resume"]["global_step"]} launch_sha256={digest(launch)} no_08')
    if live:
        assert datetime.now().timestamp()<TS_END and gpu_ok()
        subprocess.run(SH+[str(launch)],check=True,timeout=1260)
    else:
        begin('REHEARSAL_ONLY_NO_LAUNCH')

if __name__=='__main__':
    assert len(sys.argv)==2 and sys.argv[1] in ('--rehearse','--once')
    os.umask(0o077)
    build(4,9206,False) if sys.argv[1]=='--rehearse' else build(5,6,True)
