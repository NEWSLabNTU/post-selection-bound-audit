"""PC. Read only. Rows 1-29 of the delivered list, measured again on the named host, plus counts of the copies that stay.
Every path comes from the delivered list (its digest is checked); nothing is typed or globbed."""
import hashlib, json, re, sys
from pathlib import Path
E = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(E / 'prog'))
import pump
P = pump.Pump(E / 'walk/walk03/pump_r3.json')
raw = (E / 'DELETION_LIST_WF_NUPLAN_142_20261226.md').read_bytes()
assert hashlib.sha256(raw).hexdigest() == '48f1b521452428a9bbf82bc86f334a9c21d583dd2ecd97289ef840b0321836dc'
rows = {int(a): (h, p) for a, h, p in re.findall(r'(?m)^\|(\d+)\|([^|]+)\|`([^`]+)`\|', raw.decode())}
assert sorted(rows) == list(range(1, 35))
want = {}
for n in ('dl142.txt', 'dl142_drive.txt', 'dl142_local.txt', 'dl241_local.txt'):
    for p, a, b in re.findall(r'(?m)^(?:DIR|ROOT|KEEP) (\S+) (\d+) files (\d+) bytes', (E / 'records/dellist' / n).read_bytes().decode()):
        want.setdefault(p, (int(a), int(b)))
D = '/home/thsxw/labdrive_home/'
one = {n: p for n, (h, p) in rows.items() if n < 28}
assert all(h == 'Lab Drive' for n, (h, p) in rows.items() if n < 28) and rows[28][0] == '142' and rows[29][0] == '241'
assert all(re.fullmatch(re.escape(D) + r'CL1331_WF_[A-Za-z0-9_-]+', p) for p in one.values()) and len(set(one.values())) == 27
LOOK = r'''
import json, os, sys
from concurrent.futures import ThreadPoolExecutor
def look(p):
    if not os.path.lexists(p):
        return p, None
    n = b = odd = links = 0
    for d, sub, files in os.walk(p):
        for f in files + [x for x in sub if os.path.islink(os.path.join(d, x))]:
            s = os.lstat(os.path.join(d, f))
            if (s.st_mode & 0o170000) == 0o120000:
                links += 1
                continue
            odd += (s.st_mode & 0o170000) != 0o100000
            n += 1
            b += s.st_size
    return p, dict(files=n, bytes=b, odd=odd, links=links, link=os.path.islink(p), real=os.path.realpath(p) == p, dir=os.path.isdir(p), mount=os.path.ismount(p), empty=not os.listdir(p), dev=os.stat(p).st_dev)
ps = json.loads(sys.argv[1])
with ThreadPoolExecutor(6) as pool:
    got = dict(pool.map(look, ps))
m = [x.split()[:3] for x in open('/proc/mounts') if ' /home/thsxw/labdrive_home ' in x]
print('JSON ' + json.dumps(dict(got=got, mount=m, drive_dev=os.stat('/home/thsxw/labdrive_home').st_dev)))
'''


def look(host, paths):
    code = LOOK.encode().hex()
    return P.ask(host, "P=$(echo %s | xxd -r -p)\n/usr/bin/python3 -I -B -c \"$P\" '%s' 2>&1 | tail -n 5\n" % (code, json.dumps(paths)), 'recheck', 300)


bad = 0
F142, F241, C = '/tmp3/thsxw_wf/wf1206/', '/home/thsxw/wf_nuplan_7b_241_a01/', '/tmp3/thsxw_wf/cl788/'
parts = ['cache', 's20261006', 's20261007', 's20261008']
keep142 = [F142 + x for x in parts] + [C + 'full01_20261130_s05/full/receive'] + [C + 'full02_20261130_r6/seed_2026100%d/formal' % k for k in (6, 7, 8)] + [rows[30][1], rows[31][1], '/tmp3/thsxw_wf/wf1206_walk_03']
keep241 = [F241 + x for x in parts] + [rows[k][1] for k in (32, 33, 34)]
a = look('142', list(one.values()) + [rows[28][1]] + keep142)
b = look('241', [rows[29][1]] + keep241)
print('drive', a['mount'], b['mount'])
bad += a['mount'] != [['thsxw@140.112.28.100:/home', '/home/thsxw/labdrive_home', 'fuse.sshfs']]
for n in range(1, 30):
    p, g = rows[n][1], (b if n == 29 else a)['got'][rows[n][1]]
    ok = g is not None and g['dir'] and g['real'] and not g['link'] and not g['mount'] and g['odd'] == 0 and g['links'] == 0 and (g['files'], g['bytes']) == want[p]
    ok = ok and (g['dev'] == a['drive_dev'] if n < 28 else g['empty'])
    bad += not ok
    print('PASS' if ok else 'FAIL', 'row', n, p, g and (g['files'], g['bytes'], 'links', g['links']), 'listed', want[p])
for h, ps, r in (('142', keep142, a), ('241', keep241, b)):
    for p in ps:
        g = r['got'][p]
        ok = g is not None and (g['files'], g['bytes']) == want[p] and not p.startswith(D) and (h == '241' or g['dev'] != a['drive_dev'])
        bad += not ok
        print('PASS' if ok else 'FAIL', 'stays', h, p, g and (g['files'], g['bytes'], 'links', g['links']), 'listed', want[p])
print('RESULT', 'FAIL' if bad else 'PASS')
sys.exit(bool(bad))
