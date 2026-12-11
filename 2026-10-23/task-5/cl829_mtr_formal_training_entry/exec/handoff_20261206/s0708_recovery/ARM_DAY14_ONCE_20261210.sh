set -euo pipefail
echo '=== CERTIFICATE 06 STATUS ==='
P=/home/thsxw/mtr_formal_241/throughput06_20261206/production_s06_gpu0_20261209
if [ -d "$P/certificate/w" ]; then
  find "$P/certificate/w" -maxdepth 1 -type f -name '*.npz' -printf '%T@ %TY-%Tm-%TdT%TH:%TM:%TS %f\n' | sort -n | tail -5
  printf 'CERT_SAVED '; find "$P/certificate/w" -maxdepth 1 -type f -name '*.npz' | wc -l
fi
ps -p 866971 -o pid,ppid,stat,etime,time,wchan,comm || true
ps --ppid 866971 -o pid,ppid,stat,etime,time,wchan,comm || true
if command -v pstree >/dev/null; then pstree -p 866971 | head -35 || true; fi
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader,nounits || true
if [ -r "$P/production.log" ]; then grep -E '^(LEDGER|READBACK_PASS)' "$P/production.log" | tail -9; fi
echo '=== MTR 07 DAY14 ==='
umask 077
d=/home/thsxw/mtr_formal_241/nas_s07_a0005/nightwatch_20261209
cd "$d"
date -Iseconds
grep -q 'EXTRA10_EXPIRED ' night_extra_until10.log
test ! -e once_day14.claim
bash poll_resume_a0007.sh
/usr/bin/python3 -I -S -B - <<'PY'
import ast,hashlib,json,time
from datetime import datetime
from pathlib import Path
here=Path.cwd()
root=Path('/home/thsxw/mtr_formal_241')
before='2026-12-10T10:00:00+08:00'
after='2026-12-10T14:00:00+08:00'
assert time.time()<datetime.fromisoformat(after).timestamp()
def dig(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def rd(p):return json.loads(p.read_bytes())
def replace(s,x,y,n=None):
    hits=s.count(x)
    assert hits and (n is None or hits==n),(x,hits,n)
    return s.replace(x,y)
def put(n,s):
    with (here/n).open('x',encoding='utf-8',newline='\n') as f:f.write(s)
assert (here/'once_extra.claim').read_text().split()[-1]=='s07_a0007'
assert all(not (root/p).exists() for p in ('f708','nas_s07_a0008','evo_nas_s07_a0008'))
assert all(not (here/p).exists() for p in ('once_day14.claim','arm_watch_day14.py','resume_day14.py','poll_resume_a0008.sh','day14_watch.log','day14_resume.log'))
work=root/'f707'
for receipt in (work/'s20261007'/'exit.json',work/'serial_exit.json'):
    if receipt.exists() and rd(receipt).get('exit_code')==0:
        raise SystemExit('DAY14_NOT_ARMED_SUCCESS_EXIT_ALREADY_PRESENT')
launch=rd(work/'s20261007'/'launch.json')
pkg=root/'evo_nas_s07_a0007'
cfg=dig(pkg/'MTR_WOMD_S20261007_NAS.json')
receipt=pkg/'TARGET_NAS_PARSE_RECEIPT.json'
parse=dig(receipt)
assert parse==rd(root/'nas_s07_a0007'/'serial_submission.json')['parse_receipt_sha256']
job,=rd(receipt)
binding='e104b3bcb40aa26bef228fe66c9a9387c36f132ffa7e538a8317e51b7db19241'
assert job['seed']==20261007 and job['mode']=='resume' and job['config']['sha256']==cfg and job['binding_config_sha256']==binding
logs=list((root/'runs/cl829-mtr-womd-s20261007-a0007/runs').glob('*/step_log_rank0.jsonl'))
assert len(logs)==1 and logs[0].stat().st_size
with logs[0].open('rb') as f:first=json.loads(f.readline())
epoch=job['resume']['epoch']
assert first['epoch']==epoch+1 and first['global_step']==job['resume']['global_step']
rec=rd(logs[0].parent/'run_record.json')
assert rec['binding_config_sha256']==binding and cfg==launch['config_sha256']==rec['config_file_sha256']
assert any(e.get('kind')=='rng_restored' and e.get('at_completed_epoch')==epoch for e in map(json.loads,(logs[0].parent/'run_events.jsonl').read_bytes().splitlines()))
helper=here/'night_resume_extra_until10.py'
watch=here/'arm_watch_extra_until10.py'
poll=here/'poll_resume_a0007.sh'
assert dig(helper)=='8ad4970957b8610de3b38f7133f4cf8ccc0066a27b71ec403f0d2f6450873d9e'
assert dig(watch)=='a75ae6b7c23999d13d40b02fbcc4b34d2da3c8f7041cf58b827ae553a4869daf'
assert dig(poll)=='051bd70e5fa072b8d9b2faf700ac02861ff6a3c6c9ad24eb067dce24359bdd87'
h=replace(helper.read_text(),before,after,1)
lines=[l for l in h.splitlines() if l.startswith('    oldcfg,oldparse=')]
assert len(lines)==1 and 'if old==6 else KNOWN[old]' in lines[0]
h=replace(h,lines[0],f'    oldcfg,oldparse=({cfg!r},{parse!r}) if old==7 else KNOWN[old]',1)
h=replace(h,"newwork='f707'","newwork='f708'",1)
h=replace(h,"'once_extra.claim'","'once_day14.claim'",1)
h=replace(h,"else build(6,7,True)","else build(7,8,True)",1)
h=replace(h,"['epoch']>=29","['epoch']>=38",1)
h=replace(h,'a0005 before 08:00 Taipei','a0007 before 14:00 Taipei',1)
w=replace(watch.read_text(),before,after,2)
w=replace(w,"root/'f707'","root/'f708'",1)
w=replace(w,"'poll_resume_a0007.sh' if continuing else 'poll_resume_a0006.sh'","'poll_resume_a0008.sh' if continuing else 'poll_resume_a0007.sh'",1)
w=replace(w,"'once_extra.claim'","'once_day14.claim'")
w=replace(w,"'resume_extra_once.log'","'day14_resume.log'")
w=replace(w,"'night_resume_extra_until10.py'","'resume_day14.py'",1)
w=replace(w,'EXTRA10_','DAY14_')
w=replace(w,'            if continuing:\n','            if all(isinstance(row[x],dict) and row[x].get("exit_code")==0 for x in ("child_exit","serial_exit")):\n                say("DAY14_FINISHED","seed 07 exited successfully")\n                return\n            if continuing:\n',1)
p=replace(replace(poll.read_text(),'f707','f708'),'a0007','a0008')
assert ast.parse(h) and ast.parse(w)
put('resume_day14.py',h)
put('arm_watch_day14.py',w)
put('poll_resume_a0008.sh',p)
print('DAY14_PARENT_BOUND',epoch,first['global_step'],cfg,parse,flush=True)
PY
bash -n poll_resume_a0008.sh
sha256sum resume_day14.py arm_watch_day14.py poll_resume_a0008.sh
tmux new-session -d -s mtr07_day_1210 -n until14 -c "$d" "exec /usr/bin/python3 -I -S -B arm_watch_day14.py >>day14_watch.log 2>&1"
for i in 1 2 3 4 5 6 7; do
  if grep -Eq 'DAY14_(WAIT|CHECK_FAILURE|FINISHED)' day14_watch.log; then break; fi
  sleep 1
done
grep 'DAY14_ARMED ' day14_watch.log
grep -E 'DAY14_(WAIT|CHECK_FAILURE|FINISHED)' day14_watch.log | head -1
tmux list-panes -s -t mtr07_day_1210 -F '#{window_name} #{pane_id} #{pane_pid} #{pane_dead}' || grep -q DAY14_FINISHED day14_watch.log
if test -e once_day14.claim; then cat once_day14.claim; else echo DAY14_CLAIM_UNUSED; fi
