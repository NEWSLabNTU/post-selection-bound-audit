"""Read-only watch of the CL1147 job on 118 from the PC (the job does not depend on it). Sends scripts/progress118_abd_04.sh every <seconds>.
Usage: python -B watch118_abd.py <seconds> <log name (new)>   Ends 0 on ALL_END, 2 after ten failed reads in a row, 3 when / has under 31 GB free,
4 on LOW_SPACE or NOT_STARTED or a RUN_END / COMPARE_EXIT that is not 0 (a report only; nothing is restarted)."""
import datetime, re, subprocess, sys, time
from pathlib import Path
H = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(H.parents[1] / 'cl820_labdrive_loader/exec'))
from transport import ssh  # noqa: E402
body = (H / 'scripts/progress118_abd_04.sh').read_bytes(); (H / 'watch').mkdir(exist_ok=True)
out = (H / 'watch' / sys.argv[2]).open('x', encoding='utf-8', buffering=1); seen, bad = set(), 0
while True:
    try:
        r = subprocess.run(ssh('118', ['bash', '--noprofile', '--norc', '-s']), input=body, capture_output=True, timeout=90); t = r.stdout.decode('utf-8', 'replace')
    except subprocess.TimeoutExpired:
        t = ''
    now = datetime.datetime.now().astimezone().isoformat(timespec='seconds'); ok = 'WAIT_START' in t
    if not ok:
        bad += 1; print(now, 'READ_FAILED', bad, file=out)
        if bad >= 10:
            print(now, 'WATCH_END network'); sys.exit(2)
        time.sleep(60); continue
    bad = 0; new = [x for x in t.splitlines() if x not in seen]; seen.update(new); print(now, *new, sep='\n  ', file=out)
    free = int(re.search(r'^(\d{9,})$', t, re.M).group(1)); err = re.search(r'LOW_SPACE|NOT_STARTED|RUN_END \S+ rc=[1-9]|COMPARE_EXIT.* [1-9]\d*$', t, re.M)
    code = 0 if 'ALL_END' in t else 4 if err else 3 if free < 31_000_000_000 else None
    if code is not None:
        print(now, 'WATCH_END', code, 'free', free); print(t); sys.exit(code)
    time.sleep(int(sys.argv[1]))
