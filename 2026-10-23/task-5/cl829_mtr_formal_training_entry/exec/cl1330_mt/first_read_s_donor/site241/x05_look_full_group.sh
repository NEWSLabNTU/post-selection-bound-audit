nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
D=/home/thsxw/cl1344_full_a01
cd "$D" || exit 1
date '+%F %T'; uptime; free -m | sed -n 2p; df -h /home | tail -1
cat full/console.txt; ls full
echo "== set"; cat full/set.txt; echo "== run"; cut -c1-700 full/run.txt
R=$(ls -d full/base/run_* | tail -1)/root
echo "== receipts"; for f in $R/admin/PRELABEL_*.json $R/admin/EXIT_*.json $R/admin/STATE_*.json $R/admin/CHECK_*.json $R/admin/HANDED_*.json $R/admin/JOINT_step_*.json $R/admin/HOLD*; do [ -f "$f" ] && { echo "-- $(basename $f)"; cut -c1-1500 "$f"; echo; }; done
echo "== measured"; cut -c1-500 "$(dirname $R)/measured.txt" 2>/dev/null
echo "== size on disk"; du -sh "$R" full/base/set 2>/dev/null; find $R/records_20261006 -type f -printf '%s %f\n' 2>/dev/null | sort -rn | head -14
echo "== processes"; ps -u thsxw -o pid=,etimes=,cputimes=,rss=,psr=,args= | grep -a "cl1344_full" | grep -v grep | cut -c1-170 | head
echo "== group"
/usr/bin/python3 -I -B - <<'END'
# to which control group do my processes belong, and what do the settings files of the groups above it say about the out-of-memory service. Reads only
import glob, os
me, seen = os.getuid(), {}
for p in filter(str.isdigit, os.listdir('/proc')):
    try:
        if os.stat('/proc/' + p).st_uid != me:
            continue
        args = open('/proc/%s/cmdline' % p, 'rb').read().split(b'\0')
        if b'tmux' not in args[0] and not any(b'cl1341_first_read_b13' in a or b'cl1344_' in a or a.startswith(b'rehearsal/') for a in args):
            continue
        g = open('/proc/%s/cgroup' % p).read().strip()
        seen.setdefault(g, []).append((int(p), b' '.join(args)[:70].decode('utf-8', 'replace')))
    except OSError:
        pass
for g, ps in sorted(seen.items()):
    print('GROUP', g, '|', len(ps), 'of my processes, for example', ps[0])
units = {'-.slice'}
for g in seen:
    units |= {u for u in g.split('::', 1)[1].split('/') if u}
for u in sorted(units):
    names = {u}
    if u.startswith('user-') and u.endswith('.slice'):
        names.add('user-.slice')
    if '@' in u:
        names.add(u.split('@')[0] + '@.service')
    if u.startswith('session-'):
        names |= {'session-.scope', 'scope'}
    files = [f for d in ('/etc/systemd/system', '/etc/systemd/system.control', '/run/systemd/system.control', '/run/systemd/system', '/run/systemd/transient', '/run/systemd/generator', '/usr/lib/systemd/system') for n in names for f in [d + '/' + n, *sorted(glob.glob(d + '/' + glob.escape(n) + '.d/*.conf'))] if os.path.isfile(f)]
    print('UNIT', u, '| files', files)
    for f in files:
        try:
            for x in open(f):
                if any(w in x for w in ('OOM', 'Memory', 'Delegate')):
                    print('     ', f.rsplit('/', 1)[1], '|', x.strip())
        except OSError as e:
            print('      not readable', f, type(e).__name__)
for g in seen:
    path = '/sys/fs/cgroup' + g.split('::', 1)[1]
    while path.startswith('/sys/fs/cgroup'):
        row = []
        for k in ('memory.max', 'memory.high', 'memory.oom.group', 'memory.current'):
            try:
                row.append('%s %s' % (k, open(path + '/' + k).read().strip()))
            except OSError:
                pass
        print('LIMITS', path, '|', ', '.join(row))
        path = path.rsplit('/', 1)[0]
    break
print('linger', os.path.exists('/var/lib/systemd/linger/' + os.environ.get('USER', 'thsxw')))
for f in ('/etc/systemd/logind.conf', *sorted(glob.glob('/etc/systemd/logind.conf.d/*.conf')), *sorted(glob.glob('/usr/lib/systemd/logind.conf.d/*.conf'))):
    if os.path.isfile(f):
        print(f, [x.strip() for x in open(f) if 'UserProcesses' in x or 'RemoveIPC' in x])
END
