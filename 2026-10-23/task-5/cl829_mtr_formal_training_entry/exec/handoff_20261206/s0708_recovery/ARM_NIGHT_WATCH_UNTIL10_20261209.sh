set -euo pipefail
umask 077
d=/home/thsxw/mtr_formal_241/nas_s07_a0005/nightwatch_20261209
cd "$d"
old=$(tmux list-panes -s -t mtr07_night_1209 -F '#{pane_id} #{pane_pid} #{pane_dead}' | awk '$2==4004068 && $3==0 { print $1 }')
test -n "$old"
test ! -e once.claim
test ! -e /home/thsxw/mtr_formal_241/f706
test ! -e /home/thsxw/mtr_formal_241/nas_s07_a0006
test ! -e /home/thsxw/mtr_formal_241/evo_nas_s07_a0006
cat > arm_watch_until10.py <<'ARM'
"""Owner-authorized one-night CL829 MTR WOMD seed-07 watch on 241."""
import json,os,subprocess,time
from datetime import datetime
from pathlib import Path

here=Path(__file__).resolve().parent
root=Path('/home/thsxw/mtr_formal_241')
seed='s20261007'
stop=datetime.fromisoformat('2026-12-10T10:00:00+08:00').timestamp()
os.umask(0o077)
def say(label,value=''):
    print(datetime.now().astimezone().isoformat(),label,value,flush=True)

def run():
    helper=None
    blocked=False
    target=root/'f706'/seed/'launch.json'
    next_poll=time.monotonic()
    say('NIGHT10_ARMED','interval=600 deadline=2026-12-10T10:00:00+08:00 scope=07 max_resume=1')
    while time.time()<stop:
        if helper is not None and helper.poll() is not None:
            detail=(here/'resume_once.log').read_text(encoding='utf-8',errors='replace')
            blocked=(here/'once.claim').exists() or helper.returncode!=0 or not (
                'WAIT_GPU1_MEMORY' in detail.splitlines()[-1] if detail.splitlines() else False)
            say('NIGHT10_RESUME_HELPER_EXIT',f'rc={helper.returncode} no_further_attempt={blocked}')
            helper=None
        continuing=target.is_file()
        script=here/('poll_resume_a0006.sh' if continuing else 'poll.sh')
        try:
            text=subprocess.check_output(['/usr/bin/bash',str(script)],timeout=35,text=True,encoding='utf-8')
            print(text,end='',flush=True)
            row,=[json.loads(l[len('CL829_POLL '):]) for l in text.splitlines() if l.startswith('CL829_POLL ')]
            assert not row['next_seed_launched'] and row['seed']==20261007
            if continuing:
                say('NIGHT10_WATCH_RESUMED_ATTEMPT','no further automatic resume')
            elif row['child_alive'] is True or row['driver_alive'] is True:
                say('NIGHT10_WAIT','current attempt active; untouched')
            elif not blocked and helper is None and not (here/'once.claim').exists() and time.time()<stop:
                if all(row[x] is False for x in ('child_alive','driver_alive')) and all(
                        isinstance(row[x],dict) and row[x].get('exit_code') not in (None,0)
                        for x in ('child_exit','serial_exit')):
                    with (here/'resume_once.log').open('a') as f:
                        helper=subprocess.Popen(['/usr/bin/python3','-I','-S','-B',
                            str(here/'night_resume_until10.py'),'--once'], stdin=subprocess.DEVNULL,
                            stdout=f,stderr=subprocess.STDOUT,start_new_session=True)
                    say('NIGHT10_CHECK_FAILURE',f'pid={helper.pid}')
                else:
                    say('NIGHT10_WAIT','no confirmed nonzero child and driver exit')
        except (ValueError,AssertionError,subprocess.SubprocessError) as e:
            say('NIGHT10_NO_ACTION',repr(e))
        next_poll+=600
        wait=max(0,min(stop-time.time(),next_poll-time.monotonic()))
        time.sleep(wait)
    say('NIGHT10_EXPIRED','no new submission after deadline')

if __name__=='__main__':
    run()
ARM
/usr/bin/python3 -I -S -B - <<'PY'
import ast,hashlib
from pathlib import Path
p=Path('night_resume.py')
raw=p.read_bytes()
assert hashlib.sha256(raw).hexdigest()=='90dc6bb75ced4cc8daac87cc5df06e2198a82e28c7459405ed0c4287babc0f9a'
old=b'2026-12-10T08:00:00+08:00'
new=b'2026-12-10T10:00:00+08:00'
assert raw.count(old)==1
updated=raw.replace(old,new)
assert updated.replace(new,old)==raw
ast.parse(updated)
ast.parse(Path('arm_watch_until10.py').read_bytes())
with Path('night_resume_until10.py').open('xb') as f:f.write(updated)
src=Path('poll.sh').read_bytes()
assert hashlib.sha256(src).hexdigest()=='10748b02c769c59bd959d725835fe903fccd05f3843adcbcb4680c2c6751e5e1'
with Path('poll_resume_a0006.sh').open('xb') as f:f.write(src.replace(b'f705',b'f706').replace(b'a0005',b'a0006'))
PY
/usr/bin/bash -n poll_resume_a0006.sh
sha256sum arm_watch_until10.py night_resume_until10.py poll_resume_a0006.sh
tmux new-window -d -t mtr07_night_1209 -n until10 -c "$d" "exec /usr/bin/python3 -I -S -B arm_watch_until10.py >>night_until10.log 2>&1"
for t in 1 2 3 4 5 6 7; do
    if grep -Eq 'NIGHT10_(WAIT|CHECK_FAILURE|WATCH_RESUMED_ATTEMPT)' night_until10.log; then break; fi
    sleep 1
done
grep 'NIGHT10_ARMED ' night_until10.log
grep -Eq 'NIGHT10_(WAIT|CHECK_FAILURE|WATCH_RESUMED_ATTEMPT)' night_until10.log
# Signal only the old monitor pane, never the detached training process.
tmux send-keys -t "$old" C-c
sleep 1
tmux list-panes -s -t mtr07_night_1209 -F '#{window_name} #{pane_id} #{pane_pid} #{pane_dead}'
tail -9 night_until10.log
if test ! -e once.claim; then echo NIGHT10_NO_RESUME_CONSUMED; fi
echo NIGHT10_ARM_READBACK_END

