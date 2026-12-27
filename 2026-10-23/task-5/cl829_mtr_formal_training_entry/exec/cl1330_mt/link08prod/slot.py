"""Single administrative resource receipt only, no job rights."""
from contact08 import deliver
from pathlib import Path
import hashlib,sys,re
src=Path(__file__).with_name('overlay')/'site139.py'
b=src.read_bytes()
assert hashlib.sha256(b).hexdigest() in (src.parent/'PACKAGE.sha256').read_text()
text=b.decode()
ram=text[text.index('def available30():'):text.index('def assess30(')]
tag=sys.argv[1];assert re.fullmatch('resources[0-9]{2}',tag)
deliver(tag,"""set -eu
test "$(id -un)" = thsxw
test "$(hostname)" = newslab-server139
date -Is
df -B1 --output=source,avail,iavail,target /var/tmp /home/thsxw /mnt/wd/thsxw
cut -d' ' -f1-3 /proc/loadavg
nproc
/usr/bin/python3 -IBS - <<'PY'
import subprocess,time
from pathlib import Path
"""+ram+"""
for i in range(2):
 if i:time.sleep(1)
 def query(option):
  return subprocess.check_output(['/usr/bin/nvidia-smi','-i','0',option,'--format=csv,noheader,nounits'],text=True,timeout=15).strip()
 print('epoch_ns',time.time_ns(),'ram',available30(),'gpu',query('--query-gpu=index,uuid,driver_version,memory.free,utilization.gpu'),'apps',len(query('--query-compute-apps=pid').splitlines()))
PY
vmstat 1 2
date -Is
""")
