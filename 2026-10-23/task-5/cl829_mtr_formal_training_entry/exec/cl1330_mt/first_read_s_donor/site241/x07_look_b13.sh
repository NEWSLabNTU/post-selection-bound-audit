nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
D=/mnt/evo/thsxw/cl1341_first_read_b13; OLD=/mnt/evo/thsxw/cl1341_first_read_b07
cd "$D" || exit 1
date '+%F %T'; uptime; free -m | sed -n 2p
cat probe/console.txt; ls probe/FINISHED 2>/dev/null
echo "== not right"; grep -H -A2 "^FAIL" probe/*.txt | cut -c1-420 | head -40
echo "== data of b07 and of b13"; for f in $OLD/probe/base/set/index/*.json; do cmp "$f" "probe/base/set/index/$(basename "$f")" || echo differs; done; ls probe/base/set/index | wc -l
echo "== programs of b07 against the delivered folder"; diff -rq $OLD/code /home/thsxw/mtr_womd_first_read_4/code && echo "code of b07 = code of mtr_womd_first_read_4"
echo "== programs of b13 against the delivered folder"; diff -rq code /home/thsxw/mtr_womd_first_read_4/code
echo "== rehearsal of b13 against b07"; diff -rq rehearsal $OLD/rehearsal
echo "== with and without"; cut -c1-420 probe/with_without.txt 2>/dev/null
echo "== one passes"; cut -c1-900 probe/one_passes.txt 2>/dev/null
echo "== the column"; grep "acts in\|failed=" probe/donor.txt
echo "== cores of my processes now"; for p in $(ps -u thsxw -o pid=,args= | grep -a "cl1341_first_read_b13\|rehearsal/" | grep -v grep | cut -c1-9 | head -12); do grep -H Cpus_allowed_list /proc/$p/status; done 2>/dev/null | cut -c1-90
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
    files = [f for d in ('/etc/systemd/system', '/run/systemd/system', '/run/systemd/transient', '/run/systemd/generator', '/usr/lib/systemd/system') for n in names for f in [d + '/' + n, *sorted(glob.glob(d + '/' + glob.escape(n) + '.d/*.conf'))] if os.path.isfile(f)]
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
