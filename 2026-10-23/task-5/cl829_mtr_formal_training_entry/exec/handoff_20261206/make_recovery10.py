"""Adapt the already used finite recovery to the newly published epoch 21."""
import base64, difflib, hashlib, json
from pathlib import Path

HERE=Path(__file__).resolve().parent
T5=next(p for p in HERE.parents if (p/'cl131_post_seed2_tools').is_dir())
R9=T5/'cl829_mtr_formal_training_entry/exec/formal_training_241_20261202/evo_preparation/gpu1_queue_20261204/nas_switch_20261205/retry/cuda_recovery/r8/recovery9_20261206'
DEST=HERE/'recovery10'
DEST.mkdir(exist_ok=False)
def put(name,text):
    (DEST/name).write_bytes(text.replace('\r\n','\n').encode())
def adapt(text,mapping):
    # Simultaneous replacement avoids changing an old identity twice.
    import re
    return re.sub('|'.join(re.escape(k) for k in sorted(mapping,key=len,reverse=True)),lambda m:mapping[m.group()],text)
mapping={
 'evo_nas_cuda_recovery8':'evo_nas_cuda_recovery9',
 'evo_nas_cuda_recovery9':'evo_nas_cuda_recovery10',
 'a0008':'a0009','a0009':'a0010','fr8':'fr9','fr9':'fr10',
 '21069051737146fc9746355559f7e7d1':'33deb0b3e9d64d1b889463a29fa672ef',
 '50ca1c1515d7d247ac79fbe11df65e125a125827542293b4eaf36cbb312dc5c6':'ad45d9bf5172907f2ca52bf9e644b36cc785c5af59e49ce6c4e96f5b129b3554',
 '3b16093f05c9ae9b5f386db65e79fe89ddde30771e25bd48c1a9287c4f07a60a':'c02db756809ad3c4a2c345907c38a22bfd34af9af3bd6be950d3c8c12c1fbc42',
 '888f5b9d102cfd453a93cc2a5915382a0098c56005f2a091c2fae9af5ffba98c':'a5a79bcc62e4735b35f7fb8764ef718468438f7784397286440e5d96c963492e',
 '==16':'==21',"'epoch':16":"'epoch':21","'completed_epoch':16":"'completed_epoch':21",
 '30416':'39921','epoch=017':'epoch=022',
 'Second CUDA launch-timeout interruption':'Third CUDA launch-timeout interruption',
 'epoch16, repeat incomplete epoch17':'epoch21, repeat incomplete epoch22',
 'preserve failed a0006':'preserve failed a0009'}
old=(R9/'prepare_resume9.py').read_text(encoding='utf-8')
new=adapt(old,mapping)
put('prepare_resume10.py',new)
driver=(R9/'run_three_seeds_nas.py').read_text(encoding='utf-8')
put('run_three_seeds_nas.py',adapt(driver,{'evo_nas_cuda_recovery9':'evo_nas_cuda_recovery10','fr9':'fr10'}))
put('read_current.sh',adapt((R9/'read_current.sh').read_text(encoding='utf-8'),{'fr9':'fr10','a0009':'a0010'}))
put('collect_cuda.py',(R9/'collect_cuda.py').read_text(encoding='utf-8'))
put('PREPARE_DIFF.txt',''.join(difflib.unified_diff(old.splitlines(True),new.splitlines(True),fromfile='prepare_resume9.py',tofile='prepare_resume10.py')))
files={}
for name in ('prepare_resume10.py','run_three_seeds_nas.py'):
    raw=(DEST/name).read_bytes();compile(raw,name,'exec')
    files[name]={'sha256':hashlib.sha256(raw).hexdigest(),'base64':base64.b64encode(raw).decode()}
stage="""set -euo pipefail
umask 077
date -Iseconds
nvidia-smi --query-gpu=index,uuid,memory.used,memory.free,utilization.gpu --format=csv,noheader,nounits
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader,nounits
vmstat 1 2
/usr/bin/python3 -I -S -B - <<'CL829_PREP10'
import base64,hashlib,json,os,shutil,subprocess
from datetime import datetime,timezone
from pathlib import Path
root=Path('/home/thsxw/mtr_formal_241');control=root/'nas_cuda_recovery10'
assert json.loads((root/'fr9/s20261006/exit.json').read_bytes())['exit_code']==1
watched=[str(root/n) for n in ('evo_nas_cuda_recovery9/entry_evo/train_entry.py','evo_nas_cuda_recovery10/entry_evo/train_entry.py','nas_cuda_recovery9/run_three_seeds_nas.py','nas_cuda_recovery10/run_three_seeds_nas.py')]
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
subprocess.run(['/usr/bin/python3','-I','-S','-B',str(control/'prepare_resume10.py')],check=True,timeout=300)
package=root/'evo_nas_cuda_recovery10'
returned=[]
for name in ('TARGET_NAS_PARSE_RECEIPT.json','MTR_WOMD_S20261006_NAS.json','MTR_WOMD_S20261007_NAS.json','MTR_WOMD_S20261008_NAS.json','application_nas.json','registration_s20261006_nas.json','restart_s20261006_nas.json'):
    p=package/name;raw=p.read_bytes();returned.append({'name':name,'path':str(p),'bytes':len(raw),'sha256':hashlib.sha256(raw).hexdigest(),'base64':base64.b64encode(raw).decode()})
print('CL829_CUDA_FILES',json.dumps(returned,sort_keys=True))
CL829_PREP10
""".replace('FILES_PLACEHOLDER',repr(files))
put('stage_and_prepare10.sh',stage)
for p in DEST.iterdir():
    if p.is_file():print(p.name,hashlib.sha256(p.read_bytes()).hexdigest())
