# read-only: every key of seed 08's config (long values cut), any key or value naming a time limit, kernel stack state of the main process sampled 40 times, schedulers of this account
date -Is
/usr/bin/python3 -B -I -S - /tmp3/thsxw_wf/womd_v1/configs/womd-s20261008-v1-application-corrected.json <<'PY'
import collections, json, re, sys, time
from pathlib import Path
t = Path(sys.argv[1]).read_text(); d = json.loads(t)
print('TOP', sorted(d)); f = d['fields']; print('N', len(f), 'KEYS', ' '.join(sorted(f)))
print('LIMIT_WORDS', re.findall(r'.{0,60}(?:timeout|time_limit|watchdog|stall|heartbeat|max_wall|deadline|restart).{0,60}', t, re.I))
for k in sorted(f):
    if k > 'train_roots': print('F', k, json.dumps(f[k])[:200])
c = collections.Counter()
for _ in range(200):
    s = Path('/proc/778564/stat').read_text().rsplit(')', 1)[1].split()[0]
    try: w = Path('/proc/778564/wchan').read_text()
    except OSError as e: w = type(e).__name__
    c[(s, w)] += 1; time.sleep(.1)
print('MAIN_STATE 200 samples in 20 s', c.most_common(12))
PY
echo CRONTAB; crontab -l 2>&1 | head -20; echo TMUX; tmux ls 2>&1 | head
date -Is
