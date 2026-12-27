nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
taskset -pc 9,10,12,13,14,19,20,23 $$ > /dev/null
date '+%F %T'
cd /
timeout 100 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B -s - /home/thsxw/cl436_womd_reader/formal_dev35_evo20/bindings/RELEASE.json 6477f2e2a488012f1b903c19820f81a4f8c277b2538e10da66bfc8ec9e607588 /mnt/evo/thsxw/womd_eval/formal_v1/converted /home/thsxw/mtr_womd_first_read_4/code <<'END_OF_LOOK'
"""Reads only, writes nothing, opens no label file. Three parts:
  stat     every scene file and the annotation file named in the bindings: there, a plain file, size, times; against the time the bindings were written
  classes  can the reader's own unpickler reach every class numpy arrays and plain containers are stored with, in this interpreter
  source   what the installed MetaDrive lets the converter store: the lines of its own check (the text of the library, not run)
No scenario name and no path of a scene is printed. Usage: q02_look.py <bindings> <its sha256> <converted root> <folder of the programs>"""
import ast
import collections
import hashlib
import importlib.util
import json
import os
import pickle
import stat
import sys
import time
import warnings
from io import BytesIO

bindings, pin, root, code = sys.argv[1:5]
day = lambda t: time.strftime('%Y-%m-%d %H:%M:%S', time.localtime(t))
print('python', sys.version.split()[0], 'isolated', sys.flags.isolated, 'no user site', sys.flags.no_user_site)

raw = open(bindings, 'rb').read()
print('== stat | bindings as pinned:', hashlib.sha256(raw).hexdigest() == pin)
d = json.loads(raw)
made = os.lstat(bindings)
print('bindings written', day(made.st_mtime), '| inode last changed', day(made.st_ctime))


def look(paths, word):
    out, later, sizes, m, c = collections.Counter(), collections.Counter(), [], [], []
    for p in paths:
        try:
            a = os.lstat(p)
        except OSError as e:
            out['not there: ' + type(e).__name__] += 1
            continue
        out['plain file' if stat.S_ISREG(a.st_mode) else 'NOT a plain file'] += 1
        out['own' if a.st_uid == os.getuid() else 'of another user'] += 1
        out['one name' if a.st_nlink == 1 else 'more than one name'] += 1
        out['readable' if os.access(p, os.R_OK) else 'NOT readable'] += 1
        out['EMPTY'] += a.st_size == 0
        later['contents changed after the bindings were written'] += a.st_mtime > made.st_mtime
        later['inode changed after the bindings were written'] += a.st_ctime > made.st_mtime
        sizes.append(a.st_size), m.append(a.st_mtime), c.append(a.st_ctime)
    print(word, 'asked', len(paths), dict(out))
    if sizes:
        print('  bytes: sum', sum(sizes), 'smallest', min(sizes), 'largest', max(sizes))
        print('  contents last changed: first', day(min(m)), 'last', day(max(m)), '| inode: first', day(min(c)), 'last', day(max(c)))
        print('  ', dict(later))


scenes = [x['path'] for x in d['locators'].values()]
print('scenes', len(scenes), 'different', len(set(scenes)), 'all below the converted root:', all(p.startswith(root.rstrip('/') + '/') for p in scenes),
      '| fields of a locator', sorted({k for x in d['locators'].values() for k in x}))
look(scenes, 'scene files:')
look([d['annotations']['path']], 'annotation file:')
kinds = collections.Counter(os.path.dirname(p) for p in scenes)
print('folders with scenes', len(kinds))

print('== classes')
sys.path.insert(0, code)
import numpy as np
import labels41
print('numpy', np.__version__, '| the program is', labels41.__file__)
ask = [(a % b, n) for n, a in (('_reconstruct', 'numpy.%s.multiarray'), ('scalar', 'numpy.%s.multiarray'), ('_frombuffer', 'numpy.%s.numeric')) for b in ('core', '_core')]
ask += [('numpy', 'ndarray'), ('numpy', 'dtype'), ('collections', 'OrderedDict'), ('collections', 'defaultdict'), ('builtins', 'set'), ('_codecs', 'encode'),
        ('metadrive.scenario.scenario_description', 'ScenarioDescription')]
for module, name in ask:
    with warnings.catch_warnings(record=True) as w:
        warnings.simplefilter('always')
        try:
            x = labels41.Scene(BytesIO(b'')).find_class(module, name)
            said = 'reached, ' + ('the stand-in' if x is labels41.Plain else type(x).__name__)
        except BaseException as e:
            said = 'NOT REACHED ' + type(e).__name__
    print('  %-42s %-20s %s%s' % (module, name, said, ' | warns ' + w[0].category.__name__ if w else ''))
for protocol in (4, 5):
    x = dict(a=np.arange(6, dtype=np.float32).reshape(3, 2), b=np.float64(1.5), c=np.array([True, False]), d=['x', 1, None])
    y = labels41.Scene(BytesIO(pickle.dumps(x, protocol))).load()
    print('  own arrays, protocol', protocol, 'come back the same:', all(np.array_equal(x[k], y[k]) for k in 'abc') and x['d'] == y['d'])

print('== source')
for package in ('metadrive', 'scenarionet'):
    s = importlib.util.find_spec(package)
    where = list(s.submodule_search_locations or [])[:1] if s else []
    print(package, 'installed for this interpreter:', bool(s), where)
    if package == 'metadrive' and where:
        text = open(os.path.join(where[0], 'scenario', 'scenario_description.py'), encoding='utf-8').read()
        print('  sha256', hashlib.sha256(text.encode()).hexdigest())
        rows = text.splitlines()
        for n in ast.walk(ast.parse(text)):
            if isinstance(n, ast.Assign) and any(getattr(t, 'id', '') == 'ALLOW_TYPES' for t in n.targets) or isinstance(n, ast.FunctionDef) and n.name in ('_recursive_check_type', 'to_dict'):
                print('\n'.join('  %d: %s' % (k, rows[k - 1]) for k in range(n.lineno, n.end_lineno + 1)))
            if isinstance(n, ast.FunctionDef) and n.name == 'sanity_check':
                print('\n'.join('  %d: %s' % (k, rows[k - 1]) for k in range(n.lineno, n.end_lineno + 1) if any(v in rows[k - 1] for v in ('check_self_type', 'isinstance', '_recursive', 'ALLOW'))))
END_OF_LOOK
echo "look rc $?"
echo "== host"
uptime; free -g | sed -n '1,3p'; echo "swaps:"; cat /proc/swaps
echo "-- does the host update and restart by itself"
apt-config dump 2>/dev/null | grep -iE 'Unattended-Upgrade::Automatic-Reboot|Unattended-Upgrade::Allowed-Origins::|APT::Periodic::(Update-Package-Lists|Unattended-Upgrade)' 
for u in unattended-upgrades.service apt-daily-upgrade.timer apt-daily.timer; do echo "$u enabled: $(systemctl is-enabled $u 2>&1) active: $(systemctl is-active $u 2>&1)"; done
ls -l /run/reboot-required /run/reboot-required.pkgs 2>&1
systemctl list-timers --no-pager 2>&1 | grep -iE 'apt|reboot|shutdown|NEXT'
ls -l /run/systemd/shutdown/scheduled 2>&1
echo "-- who ends processes when memory is short, or at the end of a login"
for u in systemd-oomd.service earlyoom.service nohang.service; do echo "$u enabled: $(systemctl is-enabled $u 2>&1) active: $(systemctl is-active $u 2>&1)"; done
for u in user.slice user-$(id -u).slice user@$(id -u).service; do echo "$u: $(systemctl show $u -p ManagedOOMSwap -p ManagedOOMMemoryPressure -p MemoryMax -p MemoryHigh -p MemorySwapMax -p TasksMax 2>&1 | tr '\n' ' ')"; done
echo "logind: $(loginctl show-user $(id -u) -p Linger -p State 2>&1 | tr '\n' ' ') | at logout: $(systemd-analyze cat-config systemd/logind.conf 2>/dev/null | grep -i 'UserProcesses' | tr '\n' ' ')"
echo "-- quota"
for p in /home/thsxw /mnt/evo/thsxw; do echo "$p: $(findmnt -no SOURCE,TARGET,FSTYPE,OPTIONS -T $p)"; df -h $p | tail -1; df -i $p | tail -1; done
which quota > /dev/null 2>&1 && quota -s 2>&1 | head -8 || echo "no quota program"
date '+%F %T'
