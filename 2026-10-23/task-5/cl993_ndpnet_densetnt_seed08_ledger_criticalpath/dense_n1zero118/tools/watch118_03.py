"""Read-only watch of the CL1077 job (and the CL1076 CPU checks) on 118 from the PC; the job does not depend on it.
Usage: python -B watch118.py <seconds between reads> <log name (new)> <stop pattern> [<stop pattern> ...]
Ends with 0 when a pattern matches a NEW line (regex over the remote text), 2 after ten failed connections in a row,
3 when / on 118 has under 35 GB free. Log: dense_n1zero118/watch/<log name>."""
import datetime, re, subprocess, sys, time
from pathlib import Path
H = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(H.parents[1] / 'cl820_labdrive_loader/exec'))
from transport import ssh  # noqa: E402
REMOTE = b'''nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
J=/home/thsxw/dense_n1zero118_20261213; K=/home/thsxw/dense_s0pre118_20261213
echo "NOW $(date -Is)"; echo "FREE $(df -B1 --output=avail / | tail -1)"
for s in dense_n1zero118 dense_s0pre118_checks; do tmux has-session -t "=$s" 2>/dev/null && echo "SESSION $s up" || echo "SESSION $s gone"; done
grep -E "^20" "$J/job.log" | grep -v VERSIONS | cut -c1-1000 | tail -60
cat "$K/checks/steps.txt" 2>/dev/null | sed "s/^/CHECKSTEP /"; test -e "$K/checks/DONE" && echo CHECKS_DONE
for d in $(ls -d "$J"/runs/*/ | tail -2); do echo "RUN $d $(grep -c window_setup "$d/timing.jsonl")"; done
echo "DONE_SHARDS $(ls "$J/done" | grep -c _s)"
'''
EXTRA = b'''echo "DF $(df -B1 --output=source,size,used,avail,target / /home/thsxw | tail -n +2 | tr '\\n' ';')"
timeout 150 nice -n 19 du -x -B1 -d1 /home/thsxw 2>/dev/null | sort -rn | sed "s/^/DU /"; echo "DU_RC ${PIPESTATUS[0]} $(date -Is)"
'''
every, name, pats = int(sys.argv[1]), sys.argv[2], [re.compile(p) for p in sys.argv[3:]]
(H / 'watch').mkdir(exist_ok=True); out = (H / 'watch' / name).open('x', encoding='utf-8', buffering=1); seen, bad, first = set(), 0, True
while True:
    try:
        r = subprocess.run(ssh('118', ['bash', '--noprofile', '--norc', '-s']), input=REMOTE + (EXTRA if first else b''), capture_output=True, timeout=240 if first else 90)
        text, ok = r.stdout.decode('utf-8', 'replace'), 'DONE_SHARDS' in r.stdout.decode('utf-8', 'replace')
    except subprocess.TimeoutExpired:
        text, ok = '', False
    stamp = datetime.datetime.now().astimezone().isoformat(timespec='seconds')
    if not ok:
        bad += 1; print(stamp, 'READ_FAILED', bad, file=out)
        if bad >= 10:
            print(stamp, 'WATCH_END network'); sys.exit(2)
        time.sleep(60); continue
    bad, first = 0, False; new = [x for x in text.splitlines() if x not in seen]; seen.update(new)
    print(stamp, *new, sep='\n  ', file=out)
    hit = [x for x in new if any(p.search(x) for p in pats)]
    free = int(re.search(r'^FREE +(\d+)', text, re.M).group(1))
    if hit or free < 35_000_000_000:
        print(stamp, 'WATCH_END', 'free', free); print(text); sys.exit(0 if hit else 3)
    time.sleep(every)
