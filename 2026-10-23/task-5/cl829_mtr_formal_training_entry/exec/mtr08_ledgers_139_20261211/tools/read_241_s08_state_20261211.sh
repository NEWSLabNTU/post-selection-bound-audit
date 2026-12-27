set -u
# Read-only (12-11 evening): 08 stop of a0002 and resume a0003, watcher state, a0003 config digest, and where the
# seed-07 terminal checkpoint replica lives on the NAS (route for the 139 copy). Writes nothing, sends no signal.
nvidia-smi --query-gpu=index,uuid,memory.used,memory.free,utilization.gpu --format=csv,noheader,nounits
date -Iseconds
R=/home/thsxw/mtr_formal_241
echo "== tmux"; tmux ls 2>&1
echo "== df"; df -B1 --output=target,avail,size "$R" | tail -n 1
for w in f08a0002 f08a0003 f08a0004; do
  for f in serial_launch.json serial_exit.json s20261008/launch.json s20261008/exit.json s20261008/seed_complete.json; do
    if [ -f "$R/$w/$f" ]; then printf 'FILE %s/%s %s\n' "$w" "$f" "$(head -c 400 "$R/$w/$f" | tr '\n' ' ')"; fi
  done
done
echo "== extra claim"; cat "$R/nas_s08_a0002/once_s08_extra.claim" 2>&1 | head -c 1500; echo
echo "== extra watcher, non-progress lines"; grep -v 'S08_EXTRA_PROGRESS' "$R/nas_s08_a0002/s08_extra_watch.log" | tail -n 25 | cut -c1-600
echo "== extra watcher, last line"; tail -n 1 "$R/nas_s08_a0002/s08_extra_watch.log" | cut -c1-400
echo "== a0003 control"; ls -la --time-style=+%m-%d_%H:%M "$R/nas_s08_a0003" 2>&1 | head -n 40
echo "== third watcher, non-progress lines"; grep -v 'S08_THIRD_PROGRESS' "$R/nas_s08_a0003/s08_third_watch.log" 2>&1 | tail -n 20 | cut -c1-600
echo "== third watcher, last line"; tail -n 1 "$R/nas_s08_a0003/s08_third_watch.log" 2>&1 | cut -c1-400
echo "== a0003 package json digests"; sha256sum "$R"/evo_nas_s08_a0003/*.json 2>&1 | head -n 12
echo "== 07 a0008 package json digests"; sha256sum "$R"/evo_nas_s07_a0008/*.json 2>&1 | head -n 12
/usr/bin/python3 -I -S -B - <<'PYEND'
import json
from pathlib import Path
R=Path('/home/thsxw/mtr_formal_241/runs')
keep=('kind','run_id','epoch','global_step','type','message','checkpoint','checkpoint_path','checkpoint_sha256','checkpoint_replica','attempts','source_bytes','completed_epochs','last_complete_checkpoint','observed_utc','time_utc')
def rows(p):
    return [json.loads(x) for x in p.read_bytes().splitlines() if x.strip()]
for rid in ('cl829-mtr-womd-s20261008-a0002','cl829-mtr-womd-s20261008-a0003'):
    p=R/rid/'RUN_LINEAGE.jsonl'
    if not p.is_file():
        print('LINEAGE_MISSING',rid);continue
    rs=rows(p)
    print('LINEAGE',rid,'rows',len(rs),'kinds',sorted({r.get('kind') for r in rs}))
    for r in rs[-4:]:
        print('LROW',rid,json.dumps({k:(str(r[k])[:400] if k=='message' else r[k]) for k in keep if k in r},sort_keys=True,default=str))
p=R/'cl829-mtr-womd-s20261007-a0008'/'RUN_LINEAGE.jsonl'
for r in rows(p):
    if r.get('kind')=='nas_archive_complete' and str(r.get('checkpoint','')).find('epoch=040')>=0:
        print('S07_NAS40',json.dumps({k:r[k] for k in keep if k in r},sort_keys=True,default=str))
PYEND
echo "== mounts of the replica roots"
findmnt -rno TARGET,SOURCE,FSTYPE -T /home/thsxw/labdrive_home 2>&1 | head -n 3
echo CL829_READ_END
