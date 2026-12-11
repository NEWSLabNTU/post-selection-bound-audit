set -euo pipefail
umask 077
d=/home/thsxw/mtr_formal_241/nas_s07_a0005/nightwatch_20261209
cd "$d"
date -Iseconds
old=$(tmux list-panes -s -t mtr07_night_1209 -F '#{window_name} #{pane_id} #{pane_pid} #{pane_dead}' | awk '$1=="until10" && $3==4006940 && $4==0 {print $2}')
test -n "$old"
bash poll_resume_a0006.sh
/usr/bin/python3 -I -S -B - <<'PY'
import ast,hashlib,json,time
from datetime import datetime
from pathlib import Path
here=Path.cwd()
root=Path('/home/thsxw/mtr_formal_241')
deadline=datetime.fromisoformat('2026-12-10T10:00:00+08:00').timestamp()
assert time.time()<deadline
seed='s20261007'
def digest(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):return json.loads(p.read_bytes())
def replace(s,x,y,n=None):
 hits=s.count(x)
 assert hits and (n is None or hits==n),(x,hits,n)
 return s.replace(x,y)
def put(name,data):
 with (here/name).open('x',encoding='utf-8',newline='\n') as f:f.write(data)
assert (here/'once.claim').read_text().split()[-1]=='s07_a0006'
assert all(not (root/p).exists() for p in ('f707','nas_s07_a0007','evo_nas_s07_a0007'))
assert all(not (here/p).exists() for p in ('once_extra.claim','arm_watch_extra_until10.py','night_resume_extra_until10.py','poll_resume_a0007.sh','night_extra_until10.log','resume_extra_once.log'))
work=root/'f706'
assert not (work/seed/'exit.json').exists() and not (work/'serial_exit.json').exists()
launch=read(work/seed/'launch.json')
proc=Path('/proc')/str(launch['pid'])
assert (proc/'stat').read_text().rsplit(')',1)[1].split()[19]==str(launch['start_ticks'])
logs=list((root/'runs'/'cl829-mtr-womd-s20261007-a0006'/'runs').glob('*/step_log_rank0.jsonl'))
if len(logs)!=1 or not logs[0].stat().st_size:
 print('EXTRA_NOT_ARMED_FIRST_STEP_PENDING',flush=True)
 raise SystemExit(42)
with logs[0].open('rb') as f:first=json.loads(f.readline())
assert first['epoch']==30 and first['global_step']==55129,first
run=logs[0].parent
rec=read(run/'run_record.json')
binding='e104b3bcb40aa26bef228fe66c9a9387c36f132ffa7e538a8317e51b7db19241'
assert rec['binding_config_sha256']==binding
assert any(e.get('kind')=='rng_restored' and e.get('at_completed_epoch')==29 for e in map(json.loads,(run/'run_events.jsonl').read_bytes().splitlines()))
pkg=root/'evo_nas_s07_a0006'
cfg=digest(pkg/'MTR_WOMD_S20261007_NAS.json')
rr=pkg/'TARGET_NAS_PARSE_RECEIPT.json'
recsha=digest(rr)
assert cfg==launch['config_sha256']==rec['config_file_sha256']
assert recsha==read(root/'nas_s07_a0006'/'serial_submission.json')['parse_receipt_sha256']=='bae2f15d25be4653d8054e5a1ab198e1687f89a8e9083fbe115726e9a9e4b1ea'
job,=read(rr)
assert job['seed']==20261007 and job['mode']=='resume' and job['config']['sha256']==cfg and job['binding_config_sha256']==binding
assert job['resume']['epoch']==29 and job['resume']['global_step']==55129
helper=here/'night_resume_until10.py'
watch=here/'arm_watch_until10.py'
poll=here/'poll_resume_a0006.sh'
assert digest(helper)=='d894afa64eb4c31589ac5c163e0ffcef8644dda2717faf6d0a8b7a6122299182'
assert digest(watch)=='f453f01a7ac8c4f089a7095a58d2292db3c00769e2cf17aae2275fb24dd08f79'
assert digest(poll)=='126746b02b853e72fd73fdc86b8ad5fddf26335300f987195028b1fba98ed55c'
h=helper.read_text()
h=replace(h,'    oldcfg,oldparse=KNOWN[old]',f'    oldcfg,oldparse=({cfg!r},{recsha!r}) if old==6 else KNOWN[old]',1)
h=replace(h,"newwork='f706'","newwork='f707'",1)
h=replace(h,"'once.claim'","'once_extra.claim'",1)
h=replace(h,"else build(5,6,True)","else build(6,7,True)",1)
h=replace(h,"['epoch']>=28","['epoch']>=29",1)
w=watch.read_text()
w=replace(w,"root/'f706'","root/'f707'",1)
w=replace(w,"'poll_resume_a0006.sh' if continuing else 'poll.sh'","'poll_resume_a0007.sh' if continuing else 'poll_resume_a0006.sh'",1)
w=replace(w,"'once.claim'","'once_extra.claim'")
w=replace(w,"'resume_once.log'","'resume_extra_once.log'")
w=replace(w,"'night_resume_until10.py'","'night_resume_extra_until10.py'",1)
w=replace(w,"NIGHT10_","EXTRA10_")
assert ast.parse(h) and ast.parse(w)
p=replace(replace(poll.read_text(),'f706','f707'),'a0006','a0007')
put('night_resume_extra_until10.py',h)
put('arm_watch_extra_until10.py',w)
put('poll_resume_a0007.sh',p)
print('EXTRA_FIRST_STEP_CONFIRMED',first['epoch'],first['batch_idx'],first['global_step'],flush=True)
PY
bash -n poll_resume_a0007.sh
sha256sum night_resume_extra_until10.py arm_watch_extra_until10.py poll_resume_a0007.sh
tmux new-window -d -t mtr07_night_1209 -n extra10 -c "$d" "exec /usr/bin/python3 -I -S -B arm_watch_extra_until10.py >>night_extra_until10.log 2>&1"
for i in 1 2 3 4 5 6 7; do
 if grep -q 'EXTRA10_WAIT ' night_extra_until10.log; then break; fi
 sleep 1
done
grep 'EXTRA10_ARMED ' night_extra_until10.log
grep 'EXTRA10_WAIT current attempt active; untouched' night_extra_until10.log
test ! -e once_extra.claim
tmux send-keys -t "$old" C-c
tmux list-panes -s -t mtr07_night_1209 -F '#{window_name} #{pane_id} #{pane_pid} #{pane_dead}'
echo EXTRA10_ARM_READBACK_END
