"""Seed 06 after seed 07 (owner, 2026-12-24): run_r2.sh from the sent run_cause_s06.sh, the waiter after07.sh, and the start script.  Criteria, lists, packing and programs stay.
usage: python -B make_serial.py"""
import difflib
import hashlib
from pathlib import Path

H = Path(__file__).resolve().parent
sha = lambda b: hashlib.sha256(b).hexdigest()
old = (H.parent / 'start_r3/run_cause_s06.sh').read_bytes()
assert sha(old).startswith('2e1ffa83')
s = old.decode()
for a, b, n in (
        ('# A finished part is kept; the same command continues.  A file STOP_AFTER_PART in this folder ends the run between two parts.\n',
         '# A finished part is kept; the same command continues.  A file STOP_AFTER_PART_r2 in this folder ends the run between two parts.\n'
         '# r2 of run.sh (owner 2026-12-24): started after seed 07 has ended; a part starts only with 80 GiB of host memory available; a killed part (137) is not run again.\n', 1),
        ('flock -n 9 || { echo "another run of this folder is alive"; exit 9; }\n', 'flock 9                                   # waits for the first run.sh of this folder\n', 1),
        ('STOP_AFTER_PART ]', 'STOP_AFTER_PART_r2 ]', 2),
        ('  WAITS=0; FAILS=0\n',
         '  WAITS=0; FAILS=0; HOST=0\n'
         '  while [ "$(awk \'/^MemAvailable:/{print int($2/1048576)}\' /proc/meminfo)" -lt 80 ]; do\n'
         '    [ $HOST -eq 0 ] && echo "$(date -Is) $NAME waits for host memory"\n'
         '    HOST=$((HOST+1)); [ $HOST -lt 1440 ] || end "STOPPED: $NAME host memory" 1\n'
         '    sleep $PAUSE\n'
         '  done\n'
         '  echo "$(date -Is) $NAME host memory available $(awk \'/^MemAvailable:/{print int($2/1048576)}\' /proc/meminfo) GiB, waited $HOST"\n', 1),
        ('    RC=$?\n    if [ $RC -eq 4 ]', '    RC=$?\n    [ $RC -eq 137 ] && end "STOPPED: $NAME killed (137), not run again" 1\n    if [ $RC -eq 4 ]', 1)):
    if s.count(a) != n:
        raise SystemExit('%d times %r' % (s.count(a), a))
    s = s.replace(a, b)
(H / 'run_r2.sh').write_bytes(s.encode())
(H / 'DIFF_run_r2.txt').write_bytes(''.join(difflib.unified_diff(old.decode().splitlines(True), s.splitlines(True), 'run_cause_s06.sh', 'run_r2.sh', n=0)).encode())
w = '''# seed 06 after seed 07 (owner 2026-12-24): waits for the end of the cause run of seed 07, then runs run_r2.sh once
P=/home/thsxw/mtr_eval_118_20261212/prod_r1
cd $P/cause_full_s06 || exit 2
exec 8> AFTER07.lock
flock -n 8 || { echo "a waiter is alive"; exit 9; }
echo "$(date -Is) waiting for seed 07"
for I in $(seq 1 2880); do
  grep -q 'CAUSE_END s07 JUDGE_EXIT' $P/cause_full_s07/RUN.log && break
  sleep 60
done
if ! grep -q 'CAUSE_END s07 JUDGE_EXIT 0$' $P/cause_full_s07/RUN.log; then echo "$(date -Is) AFTER07_END seed 07 did not end with five of five, seed 06 not started"; exit 1; fi
echo "$(date -Is) seed 07 ended, start of run_r2.sh"
bash run_r2.sh >> RUN_r2.log 2>&1 < /dev/null
RC=$?
echo "$(date -Is) AFTER07_END run_r2 exit $RC"
exit $RC
'''
(H / 'after07.sh').write_bytes(w.encode())
t = ['nvidia-smi --query-gpu=index,memory.free,memory.used,utilization.gpu --format=csv,noheader', 'set -eu', 'umask 077', 'P=/home/thsxw/mtr_eval_118_20261212/prod_r1', '[ "$(hostname)" = newslab-118-server ]', 'cd $P/cause_full_s06',
     "echo '%s  run.sh' | sha256sum -c --quiet" % sha(old)]
for n, b in (('run_r2.sh', s), ('after07.sh', w)):
    assert '\nEOF_S\n' not in b and b.endswith('\n')
    t += ['test ! -e $P/cause_full_s06/' + n, "cat > $P/cause_full_s06/%s <<'EOF_S'" % n, b[:-1], 'EOF_S', "echo '%s  %s' | sha256sum -c --quiet" % (sha(b.encode()), n)]
t += ['echo FILES_OK 2', 'setsid nohup bash after07.sh > AFTER07.log 2>&1 < /dev/null &', 'echo "AFTER07_PID $!"', 'sleep 5', 'cat AFTER07.log', 'tail -n 2 RUN.log | cut -c1-160', 'echo START_DONE']
(H / 'START_S06_AFTER_07.sh').write_bytes(('\n'.join(t) + '\n').encode())
for n in ('run_r2.sh', 'after07.sh', 'START_S06_AFTER_07.sh', 'DIFF_run_r2.txt'):
    print(sha((H / n).read_bytes()), n)
