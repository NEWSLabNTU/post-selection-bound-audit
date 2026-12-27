set -eu
# Memory record for the K6 number a03 on 241 (owner ruling item 5). Installs one small reader into a new folder
# of my own and starts it in its own tmux socket. It reads /proc, the administrative record 'spawn' (process
# number) and file names in the a03 folder, no result content, and signals nothing. It ends by itself when the K6 outer record exists, or after 66 hours.
umask 077
D=/home/thsxw/k11_k6_a03/watch_test_01
R=/home/thsxw/womd_recv_v1/DenseTNT_CL1324_E9_a02
test -d "$R"
mkdir "$D"
cat > "$D/watch.py" <<'PY'
import json, os, sys, time
from pathlib import Path
R, D, GB = Path(sys.argv[1]), Path(sys.argv[2]), 1 << 30
end = time.monotonic() + 66 * 3600
def mem():
    return {k: int(v.split()[0]) * 1024 for k, v in (l.split(':', 1) for l in Path('/proc/meminfo').read_text().splitlines())}
def stat(pid):
    try:
        s = {k: int(v.split()[0]) * 1024 for k, v in (l.split(':', 1) for l in Path('/proc/%d/status' % pid).read_text().splitlines())
             if k in ('VmRSS', 'VmHWM', 'RssAnon', 'RssFile', 'RssShmem')}
        bank = {}
        for f in Path('/proc/%d/fd' % pid).iterdir():
            try:
                if os.readlink(f) == '/memfd:k6-rows (deleted)':
                    q = os.stat(f)
                    bank[q.st_dev, q.st_ino] = q.st_blocks * 512
            except OSError:
                pass
        s['banks'] = sum(bank.values())
        return s
    except (OSError, ValueError):
        return None
peak = dict(min_available=None, max_rss=0, max_anon=0, max_banks=0, max_anon_plus_banks=0, max_hwm=0)
pid, last, n = None, 0, 0
out = (D / 'samples.jsonl').open('x', buffering=1)
while time.monotonic() < end:
    if pid is None and (R / 'spawn.done').exists():
        pid = json.loads((R / 'spawn').read_bytes())['pid']
    m, s, n = mem(), stat(pid) if pid else None, n + 1
    a = m['MemAvailable']
    if peak['min_available'] is None or a < peak['min_available']:
        peak['min_available'], peak['min_available_at'] = a, time.strftime('%Y-%m-%dT%H:%M:%S')
    if s and 'VmRSS' in s:
        peak['max_rss'] = max(peak['max_rss'], s['VmRSS'])
        peak['max_hwm'] = max(peak['max_hwm'], s['VmHWM'])
        peak['max_banks'] = max(peak['max_banks'], s['banks'])
        peak['max_anon'] = max(peak['max_anon'], s['RssAnon'])
        if s['RssAnon'] + s['banks'] > peak['max_anon_plus_banks']:
            peak['max_anon_plus_banks'], peak['max_anon_plus_banks_at'] = s['RssAnon'] + s['banks'], time.strftime('%Y-%m-%dT%H:%M:%S')
    done = (R / 'outer.done').exists()
    if time.monotonic() - last >= 60 or done:
        last = time.monotonic()
        try:
            groups = sum(1 for f in os.listdir(R / 'restricted') if f.startswith('group-'))
        except OSError:
            groups = None
        out.write(json.dumps(dict(at=time.strftime('%Y-%m-%dT%H:%M:%S'), available=a, load=Path('/proc/loadavg').read_text().split()[:3],
                                  pid=pid, proc=s, group_markers=groups, peak=peak, samples=n)) + '\n')
        t = D / 'peak.tmp'
        t.write_text(json.dumps(dict(peak, samples=n, at=time.strftime('%Y-%m-%dT%H:%M:%S'), ended=done)))
        os.replace(t, D / 'peak.json')
    if done:
        break
    time.sleep(5)
PY
sha256sum "$D/watch.py"
/usr/bin/tmux -S "$D/tmux" -f /dev/null new-session -d -P -F '#{pane_pid}' -s k11_watch -c "$D" /usr/bin/python3 -I -B "$D/watch.py" "$R" "$D"
sleep 3
head -c 900 "$D/samples.jsonl"; echo; cat "$D/peak.json"; echo; /usr/bin/tmux -S "$D/tmux" ls 2>&1 || true
date -Is
