set -euo pipefail
date -Iseconds
nvidia-smi --query-gpu=index,uuid,memory.used,memory.free,utilization.gpu --format=csv,noheader,nounits
vmstat 1 2
/usr/bin/python3 -I -S -B - <<'CL829_R2_PRECONDITIONS'
import hashlib,json,os,shutil
from pathlib import Path
ctl=Path('/home/thsxw/mtr_formal_241/evo_switch_20261202')
bound={'relocate_old_candidate.py':'0b9c2f1765c6e3d3654960edc526acae9d517cd61f0c2e25ae6b6814adec9f19',
       'copy_mtr_inputs_candidate.py':'743946084e5d0897194f03003d57d79b97344316596b70648ed42d9627e35fe4',
       'MTR_INPUT_COPY_MANIFEST.json':'2412647ac3a04eb4dce66c09113d3bb10058d83d643397456a7e294d8496be73',
       'CANDIDATE_INSTALL_PACKET.json':'e92fc92d006e87c87e251769b6fc81f44c2988027575bde92508e00974e0b6ed'}
assert (ctl/'concurrency_pause_targets.json').is_file()
for name,digest in bound.items(): assert hashlib.sha256((ctl/name).read_bytes()).hexdigest()==digest
sources=[Path('/mnt/evo/thsxw/unitraj_av2_v1/data'),Path('/mnt/evo/thsxw/womd_train')]
for path in sources: assert path.resolve(strict=True)==path
destinations=[Path('/home/thsxw/cl829_evo_relocated_20261202/unitraj_av2_v1/data'),
              Path('/home/thsxw/cl829_evo_relocated_20261202/womd_train'),
              Path('/mnt/evo/thsxw/mtr_formal_241_evo_20261202'),ctl/'parallel_copy_r2.py',ctl/'io_parallel_r2_launch.json']
assert not any(path.exists() for path in destinations)
own=[]; source_refs=[]
for proc in Path('/proc').iterdir():
    if not proc.name.isdecimal() or int(proc.name)==os.getpid():continue
    try:
        if proc.stat().st_uid!=os.getuid():continue
        args=(proc/'cmdline').read_bytes().split(b'\0')
        if any(str(ctl/name).encode() in args for name in ('io_runner.sh','relocate_old_candidate.py','copy_mtr_inputs_candidate.py')):
            own.append(int(proc.name))
        for fd in (proc/'fd').iterdir():
            try:
                path=os.readlink(fd)
                if any(path.startswith(str(source)+'/') for source in sources):source_refs.append({'pid':int(proc.name),'path':path})
            except OSError:pass
    except (OSError,ProcessLookupError):continue
free=shutil.disk_usage('/mnt/evo/thsxw').free; home=shutil.disk_usage('/home/thsxw').free
result={'evo_free_bytes':free,'home_free_bytes':home,'old_copy_processes':own,'old_source_open_files':source_refs,
        'destinations_absent':True,'bound_files':bound,'initial_reservation_bytes':18525229964,
        'cache_v2_target':os.readlink('/mnt/evo/thsxw/womd_train/cache_v2')}
print('CL829_R2_PRECONDITIONS',json.dumps(result,sort_keys=True))
assert not own and not source_refs
assert free>=18525229964 and free+189259329536>=207710120718
assert home>=189146487938+206158430208
CL829_R2_PRECONDITIONS
