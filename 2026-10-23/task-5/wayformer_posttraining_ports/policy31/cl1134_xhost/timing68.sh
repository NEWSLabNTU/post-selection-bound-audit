nvidia-smi --query-gpu=uuid,memory.free --format=csv,noheader,nounits
set -eu
date -Is
cd /mnt/disk1/thsxw/cl1167_ndpnet_repeat243
test "$(pwd -P)" = /mnt/disk1/thsxw/cl1167_ndpnet_repeat243
nice -n 19 python3 -IBS - <<'PY'
from pathlib import Path
import re,datetime,collections
root=Path.cwd()
def safe(n):
 p=root/n
 return p.resolve()==p and p.is_file() and not re.search(r'(?i)truth|label|heldout|seal|prediction|score',n)
if safe('code/job243.sh'):
 for i,l in enumerate((root/'code/job243.sh').read_text().splitlines(),1):
  if re.search(r'(?i)timeout|\bfor |while |run_|pass|repeat|seed|sleep|wait |\.log|progress|job_start|job_end|^run |^one |^launch |^do |^nice ',l) and not re.search(r'(?i)truth|label|heldout|seal|prediction|score',l):
   print('schedule',i,re.sub(r'--(?:checkpoint|inputs|output) +\S+','',l)[:260])
if safe('job.log'):
 p=root/'job.log'
 print('job.log mtime',datetime.datetime.fromtimestamp(p.stat().st_mtime).astimezone().isoformat())
 lines=collections.deque(maxlen=25)
 with p.open(errors='replace') as f:
  for i,l in enumerate(f,1):
   if re.search(r'(?i)truth|label|heldout|seal|prediction|score',l):continue
   hit=re.findall(r'(?i)20\d\d-\d\d-\d\d[T ]\d\d:\d\d:\d\d[.0-9:+-]*|\b\d+/\d+\b|\b(?:seed|pass|part|repeat|progress|stage|run|start|started|end|finish|done|elapsed|wall|total|processed|completed|duration|exit|rc|time|windows|batch|count|steps|eta|rate|samples|frames)\w*[" ]*[:= ]+[" ]*[\w./:+-]{1,55}|\b(?:a|b)_2026100\d_p\d+_t\d+|2026100[678]|\b(?:START|BEGIN|DONE|END|EXIT|FINISH|WAIT|RETRY|LAUNCH|STOP)\b',l)
   if hit:lines.append((i,hit[:12]))
 for x in lines:print(x)
PY
