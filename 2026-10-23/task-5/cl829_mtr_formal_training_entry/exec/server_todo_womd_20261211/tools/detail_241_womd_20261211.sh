set -u
# Read-only detail of the MTR WOMD line on 241 (12-11): seed-06 ledgers and seed-08 epoch times. No writes.
date -Iseconds
T=/home/thsxw/mtr_formal_241
R=$T/throughput06_20261206
P=$R/production_s06_gpu0_20261209
echo TP_DIRS
ls -la --time-style=+%m-%d_%H:%M "$R" | head -40
echo P_DIR
ls -la --time-style=+%m-%d_%H:%M "$P"
for s in formal certificate; do
  echo "STAGE $s"
  ls -la --time-style=+%m-%d_%H:%M "$P/$s" 2>&1 | head -20
  printf 'NPZ_COUNT %s ' "$s"; find "$P/$s/w" -maxdepth 1 -name '*.npz' -printf '.' 2>/dev/null | wc -c
done
echo PRODUCTION_LOG
grep -v 'UserWarning\|IntTensor' "$P/production.log" | grep -v '^LEDGER_PROGRESS' | tail -30
grep '^LEDGER_PROGRESS' "$P/production.log" | tail -2
echo NVME_RESUME_LOG
grep -v 'UserWarning\|IntTensor' "$P/nvme_resume.log"
echo NVME_WATCH_LOG
cat "$P/nvme_watch_20261210.log"
echo OWN_PROCS
ps -u thsxw -o pid=,etime=,args= | grep -E 'womd_production|production_s0|resume_certificate|run_seeds|entry_launcher|watch_s08' | grep -v grep | cut -c1-220
/usr/bin/python3 -I -S -B - <<'CL829_DETAIL'
import json
from pathlib import Path
P=Path('/home/thsxw/mtr_formal_241/throughput06_20261206/production_s06_gpu0_20261209')
for s in ('formal','certificate'):
    for name in ('READBACK.json','VERIFY.json','LEDGER_DONE.json','RUN_IDENTITY.json'):
        f=P/s/name
        if f.is_file():
            try:d=json.loads(f.read_bytes())
            except Exception as e:print('JSON',s,name,'unreadable',repr(e));continue
            if isinstance(d,dict):
                print('JSON',s,name,json.dumps({k:v for k,v in d.items() if not isinstance(v,(list,dict))},sort_keys=True,default=str)[:700])
            else:print('JSON',s,name,type(d).__name__,len(d))
    lj=P/s/'LEDGER.jsonl'
    if lj.is_file():
        n=sum(1 for _ in lj.open('rb'));print('LEDGER_ROWS',s,n)
prev=None
for lg in (Path('/home/thsxw/mtr_formal_241/nas_s08_a0001/s08_watch.log'),):
    for raw in lg.read_text(errors='replace').splitlines():
        parts=raw.split(' ',2)
        if len(parts)<3 or not parts[1].startswith('S08_'):
            continue
        if parts[1]!='S08_PROGRESS':
            print('S08EV',raw[:300]);continue
        try:d=json.loads(parts[2])
        except ValueError:continue
        key=(d.get('attempt'),d.get('epoch'))
        if key!=prev:print('S08EP',parts[0],d.get('attempt'),d.get('epoch'),d.get('batch'),d.get('step'))
        prev=key
    print('S08LAST',raw[:300])
CL829_DETAIL
echo CL829_DETAIL_END
