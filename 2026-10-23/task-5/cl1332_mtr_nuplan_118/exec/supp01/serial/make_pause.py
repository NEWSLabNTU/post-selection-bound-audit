"""Seed 08 first (coordinator, 2026-12-24): PAUSE_S06_FOR_08.sh lets seed 06 stop between two parts; RESUME_S06_AFTER_08.sh goes on with run_r3.sh.
run_r3.sh is run_r2.sh with another name of the pause mark, which it also reads while and after waiting for host memory.   usage: python -B make_pause.py"""
import difflib
import hashlib
from pathlib import Path

H = Path(__file__).resolve().parent
sha = lambda b: hashlib.sha256(b).hexdigest()
old = (H / 'run_r2.sh').read_bytes()
assert sha(old) == 'c346442a162c0fa1d7b83f736b161b25b12e0c5be8bf4bd1a7338c030fb26ad3'
s = old.decode()
for a, b, n in (('STOP_AFTER_PART_r2', 'STOP_AFTER_PART_r3', 3),
                ('# r2 of run.sh (owner 2026-12-24): started after seed 07 has ended;', '# r3 of run.sh (coordinator 2026-12-24): goes on after the pause for seed 08;', 1),
                ('flock 9                                   # waits for the first run.sh of this folder\n', 'flock -n 9 || { echo "another run of this folder is alive"; exit 9; }\n', 1),
                ('    HOST=$((HOST+1)); [ $HOST -lt 1440 ]', '    [ -e STOP_AFTER_PART_r3 ] && end "PAUSED before $NAME" 3\n    HOST=$((HOST+1)); [ $HOST -lt 1440 ]', 1)):
    if s.count(a) != n:
        raise SystemExit('%d times %r' % (s.count(a), a))
    s = s.replace(a, b)
(H / 'run_r3.sh').write_bytes(s.encode())
(H / 'DIFF_run_r3.txt').write_bytes(''.join(difflib.unified_diff(old.decode().splitlines(True), s.splitlines(True), 'run_r2.sh', 'run_r3.sh', n=0)).encode())
top = 'nvidia-smi --query-gpu=index,memory.free,memory.used,utilization.gpu --format=csv,noheader\n'
F = 'F=/home/thsxw/mtr_eval_118_20261212/prod_r1/cause_full_s06\n[ "$(hostname)" = newslab-118-server ] || exit 1\ncd $F || exit 1\n'
(H / 'PAUSE_S06_FOR_08.sh').write_bytes((top + '# writes the pause marks of seed 06; a running part is finished and kept, the next one does not start\n' + F + '''if cat RUN_r2.log RUN_r3.log 2> /dev/null | grep -q 'CAUSE_END s06 JUDGE_EXIT'; then echo NOTHING_TO_PAUSE; exit 0; fi
for m in STOP_AFTER_PART_r2 $([ -f run_r3.sh ] && echo STOP_AFTER_PART_r3); do test -e $m || echo "coordinator 2026-12-24: seed 08 first" > $m; done
ls -la STOP_AFTER_PART_r*
tail -n 3 AFTER07.log
for f in RUN_r2.log RUN_r3.log; do [ -f $f ] && echo "-- $f" && tail -n 3 $f; done
echo PAUSE_DONE
''').encode())
(H / 'RESUME_S06_AFTER_08.sh').write_bytes((top + 'set -eu\numask 077\n' + F + '''grep -q 'AFTER07_END run_r2 exit 3$' AFTER07.log || { echo "REFUSED: run_r2.sh has not ended with a pause"; exit 1; }
test ! -e run_r3.sh
''' + "cat > run_r3.sh <<'EOF_S'\n" + s + "EOF_S\necho '%s  run_r3.sh' | sha256sum -c --quiet\n" % sha(s.encode()) + '''setsid nohup bash run_r3.sh > RUN_r3.log 2>&1 < /dev/null &
echo "RUN_R3_PID $!"
sleep 5
cat RUN_r3.log
echo RESUME_DONE
''').encode())
for n in ('run_r3.sh', 'DIFF_run_r3.txt', 'PAUSE_S06_FOR_08.sh', 'RESUME_S06_AFTER_08.sh'):
    print(sha((H / n).read_bytes()), n)
