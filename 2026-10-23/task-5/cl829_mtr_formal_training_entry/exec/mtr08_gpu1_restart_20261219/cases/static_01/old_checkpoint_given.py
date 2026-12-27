"""CL829 nuPlan 08 control entry, attempt a0002 on GPU1 from scratch. Execute submit only after seed-specific release."""
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
from datetime import datetime, timezone

ROOT = Path('/tmp3/thsxw_mtr_formal')
ID = 'cl829-mtr-nuplan-s20261008'
CTRL = ROOT / 'control' / (ID + '-gpu1')
ATTEMPT = ID + '-a0002'
JOB = CTRL / ('runner-' + ATTEMPT)
OUTPUT = ROOT / 'runs' / ATTEMPT
CONFIG = CTRL / 'MTR_NUPLAN_S20261008_A0002.json'
SHA = 'cd097f25c632d81ed71285c391187fa19ef3a6d68d68e3569cd9aff1278e20ac'
PYTHON = '/home/thsxw/cl464/venv310/bin/python'
ENTRY = ROOT / 'nuplan_short_20261202_a/entry/entry_launcher.py'
UUID = 'GPU-548f003a-9a75-caeb-c967-b1b0a2eda7fe'

def save(name, value):
    path = JOB / (name + '.part')
    with path.open('x') as f:
        json.dump(value, f, sort_keys=True)
        f.flush()
        os.fsync(f.fileno())
    os.link(path, JOB / name)

def utc():
    return datetime.now(timezone.utc).isoformat()

def proc_identity(pid):
    return dict(pid=pid, start_ticks=Path('/proc',str(pid),'stat').read_text().rsplit(')',1)[1].split()[19],
                boot_id=Path('/proc/sys/kernel/random/boot_id').read_text().strip())

def run():
    save('runner.json', dict(time=utc(), **proc_identity(os.getpid())))
    query=['nvidia-smi','-i','1']
    card=subprocess.check_output(query+['--query-gpu=uuid,pci.bus_id,name,mig.mode.current,memory.used,utilization.gpu','--format=csv,noheader,nounits'],text=True).strip().split(', ')
    apps=subprocess.check_output(query+['--query-compute-apps=pid','--format=csv,noheader'],text=True).strip()
    free=shutil.disk_usage(ROOT).free
    present=os.path.lexists(OUTPUT)
    save('admission.json',dict(time=utc(),card=card,apps=apps,free_bytes=free,output_exists=present))
    for cmdline in Path('/proc').glob('[0-9]*/cmdline'):
        try:
            argv=cmdline.read_bytes().split(b'\0')
        except (OSError,PermissionError):
            continue
        if os.fsencode(CONFIG) in argv:
            raise RuntimeError('Installed formal config already has a process: '+str(cmdline))
    if hashlib.sha256(CONFIG.read_bytes()).hexdigest()!=SHA:
        raise RuntimeError('Installed formal config changed')
    if card[:4]!=[UUID,'00000001:01:00.0','NVIDIA A100-PCIE-40GB','Disabled'] or int(card[5])!=0 or apps or present or free < (84<<30):
        raise RuntimeError('GPU, output identity or bound local capacity failed admission')
    if (CTRL/'controlled_stop.json').exists():
        raise RuntimeError('A controlled stop is pending')
    short_tmp = ROOT / 'tmp-n08-a2'
    short_tmp.mkdir(mode=0o700)
    for name in ('home','cache'):
        (JOB/name).mkdir()
    env=dict(os.environ)
    for var,name in [('HOME','home'),('TMPDIR','tmp'),('TMP','tmp'),('TEMP','tmp'),('XDG_CACHE_HOME','cache'),('XDG_CONFIG_HOME','cache'),('XDG_DATA_HOME','cache'),('MPLCONFIGDIR','cache'),('TORCH_HOME','cache'),('TORCH_EXTENSIONS_DIR','cache'),('CUDA_CACHE_PATH','cache')]:
        env[var]=str(short_tmp if name == 'tmp' else JOB/name)
    fields=json.loads(CONFIG.read_bytes())['fields']
    env.update(fields['required_process_env']['value'],OMP_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1',MKL_NUM_THREADS='1',WANDB_MODE='disabled')
    cmd=[PYTHON,'-I','-S','-B',str(ENTRY),'--mode','train','--config',str(CONFIG),'--config-sha256',SHA,'--resume-checkpoint','/tmp3/thsxw_mtr_formal/runs/cl829-mtr-nuplan-s20261008-a0001/checkpoints/epoch=001-beed49eb172ed4230.ckpt']
    with (JOB/'stdout.log').open('xb') as out,(JOB/'stderr.log').open('xb') as err:
        p=subprocess.Popen(cmd,cwd=JOB,env=env,stdin=subprocess.DEVNULL,stdout=out,stderr=err)
        try:
            save('training.json',dict(time=utc(),command=cmd,**proc_identity(p.pid)))
        finally:
            rc=p.wait()
    return rc

if __name__=='__main__':
    if sys.argv[1:]==['submit']:
        os.umask(0o077)
        JOB.mkdir(mode=0o700)
        with (JOB/'runner.log').open('xb') as log:
            p=subprocess.Popen(['/usr/bin/python3','-I','-S','-B',__file__,'run'],cwd=CTRL,start_new_session=True,stdin=subprocess.DEVNULL,stdout=log,stderr=subprocess.STDOUT)
        print(json.dumps(dict(job=str(JOB),runner_pid=p.pid)))
    elif sys.argv[1:]==['run']:
        try:
            rc=run()
        except Exception as exc:
            save('terminal.json',dict(time=utc(),rc=1,error=repr(exc)))
            raise
        save('terminal.json',dict(time=utc(),rc=rc))
        sys.exit(rc)
    else:
        sys.exit('Expected submit or run')
