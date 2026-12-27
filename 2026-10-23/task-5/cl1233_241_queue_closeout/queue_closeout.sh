#!/bin/bash
set -eu
date -Is
nvidia-smi --query-gpu=index,uuid,memory.free,utilization.gpu --format=csv
python3 -IB - <<'PY'
import os, stat, subprocess
from pathlib import Path
def kind(p):
    try:
        mode=p.lstat().st_mode
    except FileNotFoundError:
        return 'absent'
    except OSError as e:
        return 'unknown:'+str(e.errno)
    return 'dir' if stat.S_ISDIR(mode) else 'file' if stat.S_ISREG(mode) else 'non-regular'
apps=subprocess.check_output(['nvidia-smi','--query-compute-apps=gpu_uuid,pid','--format=csv,noheader'],text=True)
for row in apps.splitlines():
    gpu,pid=(t.strip() for t in row.split(','))
    try:
        match=os.stat('/proc/'+str(int(pid))).st_uid == os.getuid()
    except OSError:
        match='unknown'
    print('gpu',gpu,'same_uid',match)
m=Path('/home/thsxw/mtr_formal_241')
c=m/'runs/cl829-mtr-womd-s20261008-a0004/checkpoints/epoch=040-bc75ecbce4eb34e50.ckpt'
print('checkpoint_stat_only',kind(c))
s=m/'cl1138_gpu1/s08'
print('table', (s/'run_s08/TABLE.txt').read_text().splitlines())
nas=Path('/home/thsxw/labdrive_home')
print('nas_mounted',os.path.ismount(nas))
for a,b,end in [(4500,5250,'END_20261214T224904.json'),(5250,5858,'END_20261214T232533.json')]:
    seg='seg_%d_%d'%(a,b)
    p=s/'out/s08_zero/zero'/seg
    print(seg,[(k,kind(p/k)) for k in (end,'SHA256SUMS.txt','SEG_VERIFIED.json')])
    d=s/'run_s08/state'/('zero__08__%d__%d.done'%(a,b))
    print('done',d.read_text().strip())
    if os.path.ismount(nas):
        target=nas/'mtr_formal/womd_241_20261205/s08_noise_zero_20261214/zero'/seg
        print(seg,'nas_final_stat',kind(target),'nas_copying_stat',kind(target.with_name(seg+'.copying')))
PY
cd /home/thsxw/mtr_formal_241/cl1138_gpu1
tail -n 1 s08_share/share.log | cut -c1-175
tail -n 1 s08/wait.log | cut -c1-175
tail -n 2 s08/run_s08/queue.log
sha256sum s08/pkg/s08_run.py s08/pkg/zero_queue.py s08/run_s08/claim_row.py s08_share/share_241.py
tmux ls || :
tmux list-panes -a -F '#{session_name} #{pane_dead} #{pane_current_command}' || :
date -Is
