"""PC. Make both walk roots. usage: python setup_walk.py TAG"""
import json
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'prog'))
import pump

tag = sys.argv[1]
box = HERE / tag
mk = [sys.executable, str(HERE / 'make_config.py'), tag]
print(subprocess.run(mk, stdout=subprocess.PIPE, stderr=subprocess.STDOUT).stdout.decode())
n = tag[4:]
R241, R142 = '/home/thsxw/wf_nuplan_7b_walk_' + n, '/tmp3/thsxw_wf/wf1206_walk_' + n
DRIVE = '/home/thsxw/labdrive_home/CL1331_WF_%s_setup' % tag
inv = json.loads((box / 'inventory.json').read_text())
tmp = box / 'setup_only.json'
tmp.write_text(json.dumps(dict(tag=tag, root={'241': R241, '142': R142}, python={}, release='')))
P = pump.Pump(tmp)


def run(host, py, script, args, label, seconds):
    code = (HERE / script).read_bytes().hex()
    code = '\n'.join(code[i:i + 4000] for i in range(0, len(code), 4000))
    out = P.sh(host, "umask 077\nP=$(xxd -r -p <<'PYEND'\n%s\nPYEND\n)\nCUDA_VISIBLE_DEVICES= %s -I -B -c \"$P\" %s 2>&1 | tail -n 25\n" % (code, py, args), label, seconds)
    print(host, label, '\n' + out, flush=True)
    return out


def place(host, root):
    raw = (box / 'inventory.json').read_bytes().hex()
    raw = '\n'.join(raw[i:i + 4000] for i in range(0, len(raw), 4000))
    print(P.sh(host, "umask 077\nset -o noclobber\nxxd -r -p > %s/inventory.json <<'E'\n%s\nE\nsha256sum %s/inventory.json\n" % (root, raw, root), 'inventory'))


a = run('241', inv['241']['python'], 'build241.py', 'key ' + R241, 'key', 60)
key = re.search(r'PUBLIC ([0-9a-f]{64})', a).group(1)
place('241', R241)
b = run('142', '/usr/bin/python3', 'seal142.py', '%s %s %s' % (R142, DRIVE, key), 'seal', 200)
place('142', R142)
c = run('241', inv['241']['python'], 'build241.py', 'root %s %s' % (R241, DRIVE), 'root', 400)
sha = [re.search(r'PLAIN_SHA ([0-9a-f]{64})', x).group(1) for x in (b, c)]
print('bundle digest equal on both hosts:', sha[0] == sha[1])
got = json.loads([x for x in c.splitlines() if x.startswith('JSON ')][0][5:])
(box / 'built241.json').write_text(json.dumps(got, sort_keys=True))
print(subprocess.run(mk, stdout=subprocess.PIPE, stderr=subprocess.STDOUT).stdout.decode())
