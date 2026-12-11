set -euo pipefail
umask 077
d=/home/thsxw/mtr_formal_241/nas_s07_a0005/nightwatch_20261209
cd "$d"
date -Iseconds
/usr/bin/python3 -I -S -B - <<'PY'
import ast,hashlib,json,time
from datetime import datetime
from pathlib import Path
here=Path.cwd()
root=Path('/home/thsxw/mtr_formal_241')
assert time.time()<datetime.fromisoformat('2026-12-10T14:00:00+08:00').timestamp()
def dig(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def rd(p):return json.loads(p.read_bytes())
def replace(s,a,b):
    assert s.count(a)==1,(a,s.count(a))
    return s.replace(a,b)
def put(n,s):
    with (here/n).open('x',encoding='utf-8',newline='\n') as f:f.write(s)
assert (here/'once_day14.claim').read_text().split()[-1]=='s07_a0008'
assert all(not (root/p).exists() for p in ('f709','nas_s07_a0009','evo_nas_s07_a0009'))
assert all(not (here/p).exists() for p in ('once_day14b.claim','arm_watch_day14b.py','resume_day14b.py','poll_resume_a0009.sh','day14b_watch.log','day14b_resume.log'))
work=root/'f708'
for f in (work/'s20261007'/'exit.json',work/'serial_exit.json'):
    if f.exists() and rd(f).get('exit_code')==0:
        print('DAY14B_NOT_NEEDED_SUCCESS_EXIT')
        raise SystemExit(42)
launch=rd(work/'s20261007'/'launch.json')
pkg=root/'evo_nas_s07_a0008'
cfg=dig(pkg/'MTR_WOMD_S20261007_NAS.json')
recip=pkg/'TARGET_NAS_PARSE_RECEIPT.json'
parse=dig(recip)
assert parse==rd(root/'nas_s07_a0008'/'serial_submission.json')['parse_receipt_sha256']
job,=rd(recip)
binding='e104b3bcb40aa26bef228fe66c9a9387c36f132ffa7e538a8317e51b7db19241'
assert job['seed']==20261007 and job['mode']=='resume' and job['config']['sha256']==cfg and job['binding_config_sha256']==binding
logs=list((root/'runs/cl829-mtr-womd-s20261007-a0008/runs').glob('*/step_log_rank0.jsonl'))
assert len(logs)==1
with logs[0].open('rb') as f:first=json.loads(f.readline())
epoch=job['resume']['epoch']
assert epoch==39 and first['epoch']==40 and first['global_step']==job['resume']['global_step']
r=rd(logs[0].parent/'run_record.json')
assert r['binding_config_sha256']==binding and cfg==launch['config_sha256']==r['config_file_sha256']
assert any(e.get('kind')=='rng_restored' and e.get('at_completed_epoch')==epoch for e in map(json.loads,(logs[0].parent/'run_events.jsonl').read_bytes().splitlines()))
helper,watch,poll=[here/x for x in ('resume_day14.py','arm_watch_day14.py','poll_resume_a0008.sh')]
assert dig(helper)=='a5b2e9de64df929f2f46004a844febe8876b5b4db74265cfbe668460b1e3adbf'
assert dig(watch)=='f91fd5f267f37d2a89b66df7764d2a093e000ac1c378d2426cd158343eb4e2d7'
assert dig(poll)=='0b23880bb938d7e1e63a5fefc2e699a27d4d08c0b150c33d40bb0d7fa01c82ea'
h=helper.read_text()
line,=[l for l in h.splitlines() if l.startswith('    oldcfg,oldparse=')]
assert 'if old==7 else KNOWN[old]' in line
h=replace(h,line,f'    oldcfg,oldparse=({cfg!r},{parse!r}) if old==8 else KNOWN[old]')
for a,b in (("newwork='f708'","newwork='f709'"),("'once_day14.claim'","'once_day14b.claim'"),("else build(7,8,True)","else build(8,9,True)"),("['epoch']>=38","['epoch']>=39")):
    h=replace(h,a,b)
w=watch.read_text().replace("'once_day14.claim'","'once_day14b.claim'").replace("'day14_resume.log'","'day14b_resume.log'").replace('DAY14_','DAY14B_')
for a,b in (("root/'f708'","root/'f709'"),("'poll_resume_a0008.sh' if continuing else 'poll_resume_a0007.sh'","'poll_resume_a0009.sh' if continuing else 'poll_resume_a0008.sh'"),("'resume_day14.py'","'resume_day14b.py'")):
    w=replace(w,a,b)
p=poll.read_text().replace('f708','f709').replace('a0008','a0009')
assert p!=poll.read_text()
assert ast.parse(h) and ast.parse(w)
put('resume_day14b.py',h)
put('arm_watch_day14b.py',w)
put('poll_resume_a0009.sh',p)
print('DAY14B_PARENT_BOUND',epoch,first['global_step'],cfg,parse,flush=True)
PY
bash -n poll_resume_a0009.sh
sha256sum resume_day14b.py arm_watch_day14b.py poll_resume_a0009.sh
tmux new-session -d -s mtr07_dayb_1210 -n until14 -c "$d" "exec /usr/bin/python3 -I -S -B arm_watch_day14b.py >>day14b_watch.log 2>&1"
for i in 1 2 3 4 5 6 7 8; do
  if grep -Eq 'DAY14B_(WAIT|CHECK_FAILURE|FINISHED)' day14b_watch.log; then break; fi
  sleep 1
done
grep -E 'DAY14B_(ARMED|WAIT|CHECK_FAILURE|FINISHED)' day14b_watch.log
tmux list-panes -t mtr07_dayb_1210 -F '#{pane_pid} #{pane_dead}' || grep -q DAY14B_FINISHED day14b_watch.log
if test -f once_day14b.claim; then cat once_day14b.claim; else echo DAY14B_CLAIM_UNUSED; fi
q=/home/thsxw/mtr_formal_241/throughput06_20261206/production_s06_gpu0_20261209
echo 'MTR06 READBACK'
tail -4 "$q/nvme_watch_20261210.log" || true
find "$q/certificate/w" -maxdepth 1 -name '*.npz' -printf '.' | wc -c
