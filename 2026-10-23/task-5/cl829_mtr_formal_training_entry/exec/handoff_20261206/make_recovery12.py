"""Adapt the used a0011 recovery (prepare/driver/status) to the fifth CUDA timeout: new attempt a0012 resumes the
published epoch 27 of a0011. Reads recovery11 as a template only; recovery11 files are not re-executed."""
import base64, difflib, hashlib, re
from pathlib import Path

HERE = Path(__file__).resolve().parent
R11 = HERE / 'recovery11'
DEST = HERE / 'recovery12'
DEST.mkdir(exist_ok=False)


def put(name, text):
    (DEST / name).write_bytes(text.replace('\r\n', '\n').encode())


def adapt(text, mapping):
    # Simultaneous replacement avoids changing an old identity twice.
    return re.sub('|'.join(re.escape(k) for k in sorted(mapping, key=len, reverse=True)), lambda m: mapping[m.group()], text)


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


# Facts of the failed a0011, from this task's read-only call #6179 (run_failed, RUN_LINEAGE last row,
# nas_archive_complete for epoch 27, checkpoints listing without epoch=028).
assert sha(R11 / 'observed/6151/MTR_WOMD_S20261006_NAS.json') == '5e2ec06b4e5c0e56fff2d11e35c382e3b701c32ca3cae50e7dca64eb8d5a744e'
assert sha(R11 / 'observed/6151/TARGET_NAS_PARSE_RECEIPT.json') == '131daa51c9308575b355baae876acf2f37bbe1f84296b07970b47b81d6aaaa31'
mapping = {
    'evo_nas_cuda_recovery10': 'evo_nas_cuda_recovery11',
    'evo_nas_cuda_recovery11': 'evo_nas_cuda_recovery12',
    'a0010': 'a0011', 'a0011': 'a0012', 'fr10': 'fr11',
    'fc79b2810bd847e5b340f110d45e07b6': 'e7a7f671bf9b4a70a15c2f283cc6506e',
    '4b6ce37aaded1449e9021c867f1d333578436b9a0ae3c4f3a074b73e5f347e68': sha(R11 / 'observed/6151/MTR_WOMD_S20261006_NAS.json'),
    '7b673ea5b212ae65631d8c75f0d8f529435e2a234a003c6cac32baf79fd8d1a0': sha(R11 / 'observed/6151/TARGET_NAS_PARSE_RECEIPT.json'),
    '728924282666c41b985877ab1b00f04933c34bfb2b034b1c883267f1321bde2a': 'dedbdddfc38c425fec9d9da6fa1e2af6ac82a2dc58077a027778f7a72a2dc224',
    '==25': '==27', "'epoch':25": "'epoch':27", "'completed_epoch':25": "'completed_epoch':27",
    '47525': '51327', 'epoch=026': 'epoch=028',
    'Fourth CUDA launch-timeout interruption': 'Fifth CUDA launch-timeout interruption',
    'epoch25, repeat incomplete epoch26': 'epoch27, repeat incomplete epoch28'}
old = (R11 / 'prepare_resume11.py').read_text(encoding='utf-8')
new = adapt(old, mapping)
put('prepare_resume12.py', new)
driver = (R11 / 'run_three_seeds_nas.py').read_text(encoding='utf-8')
put('run_three_seeds_nas.py', adapt(driver, {'evo_nas_cuda_recovery11': 'evo_nas_cuda_recovery12', 'fr11': 'fr12'}))
put('read_current.sh', adapt((R11 / 'read_current.sh').read_text(encoding='utf-8'), {'fr11': 'fr12', 'a0011': 'a0012'}))
put('PREPARE_DIFF.txt', ''.join(difflib.unified_diff(old.splitlines(True), new.splitlines(True),
                                                     fromfile='prepare_resume11.py', tofile='prepare_resume12.py')))
put('DRIVER_DIFF.txt', ''.join(difflib.unified_diff(driver.splitlines(True), (DEST / 'run_three_seeds_nas.py').read_text(encoding='utf-8').splitlines(True),
                                                    fromfile='recovery11/run_three_seeds_nas.py', tofile='recovery12/run_three_seeds_nas.py')))
files = {}
for name in ('prepare_resume12.py', 'run_three_seeds_nas.py'):
    raw = (DEST / name).read_bytes()
    compile(raw, name, 'exec')
    files[name] = {'sha256': hashlib.sha256(raw).hexdigest(), 'base64': base64.b64encode(raw).decode()}
stage = """set -euo pipefail
umask 077
date -Iseconds
nvidia-smi --query-gpu=index,uuid,memory.used,memory.free,utilization.gpu --format=csv,noheader,nounits
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader,nounits
vmstat 1 2
uptime
df -B1 /home/thsxw/mtr_formal_241
/usr/bin/python3 -I -S -B - <<'CL829_PREP12'
import base64,hashlib,json,os,shutil,subprocess
from datetime import datetime,timezone
from pathlib import Path
root=Path('/home/thsxw/mtr_formal_241');control=root/'nas_cuda_recovery12'
assert json.loads((root/'fr11/s20261006/exit.json').read_bytes())['exit_code']==1
assert shutil.disk_usage(root).free>50*2**30
watched=[str(root/n) for n in ('evo_nas_cuda_recovery11/entry_evo/train_entry.py','evo_nas_cuda_recovery12/entry_evo/train_entry.py','nas_cuda_recovery11/run_three_seeds_nas.py','nas_cuda_recovery12/run_three_seeds_nas.py')]
found=[]
for p in Path('/proc').iterdir():
    if not p.name.isdecimal():continue
    try:
        if p.stat().st_uid!=os.getuid():continue
        args=[v.decode('utf8','replace') for v in (p/'cmdline').read_bytes().split(b'\\0') if v]
        if any(a in watched for a in args):found.append(int(p.name))
    except (FileNotFoundError,ProcessLookupError):continue
assert not found,found
print('CL829_PREP_HEALTH',json.dumps({'observed_utc':datetime.now(timezone.utc).isoformat(),'no_previous_task_process':True,'source_disk_free_bytes':shutil.disk_usage(root).free,'mem_available':[l for l in Path('/proc/meminfo').read_text().splitlines() if l.startswith('MemAvailable:')],'nas_mount':[l for l in Path('/proc/self/mountinfo').read_text().splitlines() if ' /home/thsxw/labdrive_home ' in l]},sort_keys=True),flush=True)
control.mkdir(mode=0o700)
files=FILES_PLACEHOLDER
for name,item in files.items():
    raw=base64.b64decode(item['base64'],validate=True);assert hashlib.sha256(raw).hexdigest()==item['sha256']
    with (control/name).open('xb') as f:f.write(raw)
subprocess.run(['/usr/bin/python3','-I','-S','-B',str(control/'prepare_resume12.py')],check=True,timeout=300)
package=root/'evo_nas_cuda_recovery12'
returned=[]
for name in ('TARGET_NAS_PARSE_RECEIPT.json','MTR_WOMD_S20261006_NAS.json','MTR_WOMD_S20261007_NAS.json','MTR_WOMD_S20261008_NAS.json','application_nas.json','registration_s20261006_nas.json','restart_s20261006_nas.json'):
    p=package/name;raw=p.read_bytes();returned.append({'name':name,'path':str(p),'bytes':len(raw),'sha256':hashlib.sha256(raw).hexdigest(),'base64':base64.b64encode(raw).decode()})
print('CL829_CUDA_FILES',json.dumps(returned,sort_keys=True))
CL829_PREP12
echo CL829_PREP12_END
""".replace('FILES_PLACEHOLDER', repr(files))
put('stage_and_prepare12.sh', stage)
for p in sorted(DEST.iterdir()):
    if p.is_file():
        print(p.name, sha(p))
