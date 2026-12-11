"""Resume the original r7 certificate with the owner's shared-GPU memory policy."""

import importlib.util
import json
import os
from pathlib import Path
import re
import subprocess
import sys


ROOT = Path('/tmp3/thsxw_wf/cl788/full02_20261130_r6')
R7_ENTRY = ROOT/'bundle_r7/run_full_ledger02_r7.py'
ATTEMPT = ROOT/'seed_20261006/certificate_r7_a02'
OLD = ROOT/'seed_20261006/certificate_r7_a01'
MANIFEST_SHA = 'e06bd618f829d50321481935c821439cba9d9420ba8052c2a16530d25b4d8ab4'
R7_SHA = '6815a2d805df3abd6d968bf29cfe462153d1fda2974ee7d213cdd011f6f7501d'
GPU_PARENT = 'GPU-d675772b-2b14-5155-8855-14786b425f58'
MIG = 'MIG-1f985427-c4d5-5325-8248-9d6294931ce8'
WORKERS = 8
MEASURED_RESERVED_BYTES = 2281701376
CONTEXT_ALLOWANCE_BYTES = WORKERS*1024**3
HEADROOM_BYTES = 2*1024**3
REQUIRED_BYTES = MEASURED_RESERVED_BYTES+CONTEXT_ALLOWANCE_BYTES+HEADROOM_BYTES


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def admit_device(listing, process_rows, visible, original_check, free_bytes):
    # Preserve the original physical/MIG identity check before changing occupancy admission.
    original_check(listing, '', visible)
    processes = []
    for line in process_rows.splitlines():
        if not line.strip():
            continue
        match = re.fullmatch(r'\s*((?:GPU|MIG)-[a-f0-9-]+)\s*,\s*(\d+)\s*', line)
        require(match is not None, 'cannot parse the original compute-app identity rows')
        processes.append(dict(uuid=match[1],pid=int(match[2])))
    require(free_bytes >= REQUIRED_BYTES, f'certificate requires {REQUIRED_BYTES} free bytes; observed {free_bytes}')
    return processes


def completed_trainings(base):
    runs = base.read(base.DAEMON)['runs']
    third = runs['formal-s20261008-v1']
    require(third['state']=='finished' and (third.get('result') or {}).get('completed_epochs')==150,
            'third seed has not finished all 150 epochs')
    require(not any(row['state']=='running' for row in runs.values()), 'another registered training is running')
    pids = {1040823, *(row['pid'] for row in runs.values() if isinstance(row.get('pid'),int))}
    for pid in pids:
        try:
            cmd = (Path('/proc')/str(pid)/'cmdline').read_bytes()
        except FileNotFoundError:
            continue
        require(b'/home/thsxw/wf_train/entry/train_entry.py' not in cmd, 'registered training process is still live')
    space = os.statvfs('/tmp3')
    require(space.f_bavail*space.f_frsize >= 10**12, 'shared /tmp3 is below the CL807 1 TB floor')


def load_original():
    from hashlib import sha256
    require(sha256(R7_ENTRY.read_bytes()).hexdigest()==R7_SHA, 'original r7 entry changed')
    spec = importlib.util.spec_from_file_location('cl788_original_r7', R7_ENTRY)
    entry = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(entry)
    entry.ensure_bundle(MANIFEST_SHA)
    return entry


def apply_shared_policy(entry):
    base = entry.base
    import gpu_rehearsal_r4 as gpu

    original_device = gpu.gpu0_admission

    def shared_device(listing, process_rows, visible):
        query = gpu.nvidia('--id='+GPU_PARENT, '--query-gpu=uuid,memory.free', '--format=csv,noheader,nounits')
        rows = [line.split(',') for line in query.splitlines() if line.strip()]
        require(len(rows)==1 and rows[0][0].strip()==GPU_PARENT, 'memory query is outside the original bound device')
        free = int(rows[0][1].strip())*1024**2
        apps = admit_device(listing,process_rows,visible,original_device,free)
        completed_trainings(base)
        base.event('CL788_SHARED_MEMORY_ADMISSION',dict(free_bytes=free,required_bytes=REQUIRED_BYTES,
                   measured_reserved_bytes=MEASURED_RESERVED_BYTES,context_allowance_bytes=CONTEXT_ALLOWANCE_BYTES,
                   headroom_bytes=HEADROOM_BYTES,cuda_visible=visible,existing_apps=apps))
        return apps

    def shared_preflight(work, op):
        completed_trainings(base)
        probe = base.bind(base.BUNDLE/'runmeta/step1_142_cl788.sh',base.PROBE_SHA)
        result = subprocess.run(['bash','--noprofile','--norc',probe['path']],capture_output=True)
        refs = {}
        for name, data in ((op+'.preflight.txt',result.stdout),(op+'.preflight.stderr.txt',result.stderr)):
            path = work/name
            with path.open('xb') as stream:
                stream.write(data)
                stream.flush()
                os.fsync(stream.fileno())
            refs[name] = base.bind(path)
        require(result.returncode==0, 'original read-only preflight failed')
        rows = dict(line.split(' ',1) for line in result.stdout.decode().splitlines() if line.startswith('CL788_'))
        card, train = json.loads(rows['CL788_142']),json.loads(rows['CL788_142_TRAINING'])
        require((card['gpu0_mig'],card['enough_space'],card['required_work_bytes'],train['seed'])==
                (MIG,True,160000000000,20261008), 'original card, space or training binding differs')
        require(train['state']=='finished' and train['result']['completed_epochs']==150,
                'original preflight does not report finished 150-epoch training')
        apps = shared_device(gpu.nvidia('-L'),gpu.nvidia('--query-compute-apps=gpu_uuid,pid','--format=csv,noheader'),MIG)
        base.event('CL788_SHARED_PREFLIGHT',dict(op=op,card=card,training=train,apps=apps,records=refs))
        return {}

    gpu.gpu0_admission = shared_device
    base.gpu_preflight = shared_preflight
    return shared_device


def main():
    require(len(sys.argv)==2 and sys.argv[1] in ('launch','work'), 'expected launch or work')
    entry = load_original()
    base = entry.base
    shared = apply_shared_policy(entry)
    completed_trainings(base)
    if sys.argv[1]=='launch':
        # Admission checks precede creation of this attempt or any certificate worker.
        import gpu_rehearsal_r4 as gpu
        shared(gpu.nvidia('-L'),gpu.nvidia('--query-compute-apps=gpu_uuid,pid','--format=csv,noheader'),MIG)
        base.bind(OLD/'terminal.json','f58ce275f30aef609d0e230237fbd0f2bd42839bd378eeacf6cf6e71a987018c')
        require(not ATTEMPT.exists(), 'certificate a02 already exists')
        ATTEMPT.mkdir()
        wrapper = base.bind(__file__)
        policy = base.write(ATTEMPT/'SHARED_GPU_POLICY.json',dict(
            owner_instruction='2026-12-02: start when remaining VRAM suffices; whole-GPU idleness is unnecessary',
            wrapper=wrapper,original_entry=base.bind(R7_ENTRY,R7_SHA),original_manifest_sha256=MANIFEST_SHA,
            measured_reserved_bytes=MEASURED_RESERVED_BYTES,context_allowance_bytes=CONTEXT_ALLOWANCE_BYTES,
            headroom_bytes=HEADROOM_BYTES,required_free_bytes=REQUIRED_BYTES))
        command = [base.PYTHON,'-B',str(Path(__file__).resolve()),'work']
        with (ATTEMPT/'runner.stdout.txt').open('xb',buffering=0) as out, (ATTEMPT/'runner.stderr.txt').open('xb',buffering=0) as err:
            child = subprocess.Popen(command,stdin=subprocess.DEVNULL,stdout=out,stderr=err,start_new_session=True)
        receipt = dict(seed=20261006,pid=child.pid,command=command,time=base.now(),
                       manifest_sha256=MANIFEST_SHA,wrapper=wrapper,policy=policy)
        base.write(ATTEMPT/'launch.json',receipt)
        base.event('CL788_SHARED_LAUNCH',receipt)
        return 0
    policy = base.read(ATTEMPT/'SHARED_GPU_POLICY.json')
    base.bind(__file__,policy['wrapper']['sha256'])
    # Delegate all prediction, reuse, checkpoint, batch-one, audit and comparison code to the original entry.
    sys.argv = [str(R7_ENTRY),'work','20261006','a02',MANIFEST_SHA,'--workers','8','--previous','a01']
    return entry.main()


if __name__=='__main__':
    sys.exit(main())
