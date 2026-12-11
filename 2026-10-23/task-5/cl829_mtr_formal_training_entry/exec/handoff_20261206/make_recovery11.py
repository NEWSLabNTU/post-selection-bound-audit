"""Adapt the used a0010 recovery (prepare/driver/readback) to the fourth CUDA timeout: new attempt a0011 resumes
the published epoch 25 of a0010. Reads recovery10 as a template only; recovery10 files are not re-executed."""
import base64, difflib, hashlib, re
from pathlib import Path

HERE = Path(__file__).resolve().parent
R10 = HERE / 'recovery10'
DEST = HERE / 'recovery11'
DEST.mkdir(exist_ok=False)


def put(name, text):
    (DEST / name).write_bytes(text.replace('\r\n', '\n').encode())


def adapt(text, mapping):
    # Simultaneous replacement avoids changing an old identity twice.
    return re.sub('|'.join(re.escape(k) for k in sorted(mapping, key=len, reverse=True)), lambda m: mapping[m.group()], text)


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


# Facts of the failed a0010, from this task's read-only call #6150 (run_events run_failed / nas_archive_complete).
mapping = {
    'evo_nas_cuda_recovery9': 'evo_nas_cuda_recovery10',
    'evo_nas_cuda_recovery10': 'evo_nas_cuda_recovery11',
    'a0009': 'a0010', 'a0010': 'a0011', 'fr9': 'fr10',
    '33deb0b3e9d64d1b889463a29fa672ef': 'fc79b2810bd847e5b340f110d45e07b6',
    'ad45d9bf5172907f2ca52bf9e644b36cc785c5af59e49ce6c4e96f5b129b3554': sha(R10 / 'observed/6117/MTR_WOMD_S20261006_NAS.json'),
    'c02db756809ad3c4a2c345907c38a22bfd34af9af3bd6be950d3c8c12c1fbc42': sha(R10 / 'observed/6117/TARGET_NAS_PARSE_RECEIPT.json'),
    'a5a79bcc62e4735b35f7fb8764ef718468438f7784397286440e5d96c963492e': '728924282666c41b985877ab1b00f04933c34bfb2b034b1c883267f1321bde2a',
    '==21': '==25', "'epoch':21": "'epoch':25", "'completed_epoch':21": "'completed_epoch':25",
    '39921': '47525', 'epoch=022': 'epoch=026',
    'Third CUDA launch-timeout interruption': 'Fourth CUDA launch-timeout interruption',
    'epoch21, repeat incomplete epoch22': 'epoch25, repeat incomplete epoch26',
    'preserve failed a0009': 'preserve failed a0010'}
old = (R10 / 'prepare_resume10.py').read_text(encoding='utf-8')
new = adapt(old, mapping)
put('prepare_resume11.py', new)
driver = (R10 / 'run_three_seeds_nas.py').read_text(encoding='utf-8')
put('run_three_seeds_nas.py', adapt(driver, {'evo_nas_cuda_recovery10': 'evo_nas_cuda_recovery11', 'fr10': 'fr11'}))
put('read_current.sh', adapt((R10 / 'read_current.sh').read_text(encoding='utf-8'), {'fr10': 'fr11', 'a0010': 'a0011'}))
put('PREPARE_DIFF.txt', ''.join(difflib.unified_diff(old.splitlines(True), new.splitlines(True),
                                                     fromfile='prepare_resume10.py', tofile='prepare_resume11.py')))
put('DRIVER_DIFF.txt', ''.join(difflib.unified_diff(driver.splitlines(True), (DEST / 'run_three_seeds_nas.py').read_text(encoding='utf-8').splitlines(True),
                                                    fromfile='recovery10/run_three_seeds_nas.py', tofile='recovery11/run_three_seeds_nas.py')))
files = {}
for name in ('prepare_resume11.py', 'run_three_seeds_nas.py'):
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
ps -o pid,etime,ni,rss,args -u thsxw | grep -E 'verify_throughput|womd_throughput' | grep -v grep || true
/usr/bin/python3 -I -S -B - <<'CL829_PREP11'
import base64,hashlib,json,os,shutil,subprocess
from datetime import datetime,timezone
from pathlib import Path
root=Path('/home/thsxw/mtr_formal_241');control=root/'nas_cuda_recovery11'
assert json.loads((root/'fr10/s20261006/exit.json').read_bytes())['exit_code']==1
assert shutil.disk_usage(root).free>50*2**30
watched=[str(root/n) for n in ('evo_nas_cuda_recovery10/entry_evo/train_entry.py','evo_nas_cuda_recovery11/entry_evo/train_entry.py','nas_cuda_recovery10/run_three_seeds_nas.py','nas_cuda_recovery11/run_three_seeds_nas.py')]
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
subprocess.run(['/usr/bin/python3','-I','-S','-B',str(control/'prepare_resume11.py')],check=True,timeout=300)
package=root/'evo_nas_cuda_recovery11'
returned=[]
for name in ('TARGET_NAS_PARSE_RECEIPT.json','MTR_WOMD_S20261006_NAS.json','MTR_WOMD_S20261007_NAS.json','MTR_WOMD_S20261008_NAS.json','application_nas.json','registration_s20261006_nas.json','restart_s20261006_nas.json'):
    p=package/name;raw=p.read_bytes();returned.append({'name':name,'path':str(p),'bytes':len(raw),'sha256':hashlib.sha256(raw).hexdigest(),'base64':base64.b64encode(raw).decode()})
print('CL829_CUDA_FILES',json.dumps(returned,sort_keys=True))
CL829_PREP11
echo CL829_PREP11_END
""".replace('FILES_PLACEHOLDER', repr(files))
put('stage_and_prepare11.sh', stage)
for p in sorted(DEST.iterdir()):
    if p.is_file():
        print(p.name, sha(p))
