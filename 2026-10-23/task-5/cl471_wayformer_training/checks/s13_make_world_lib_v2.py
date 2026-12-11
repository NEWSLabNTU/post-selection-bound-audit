"""CL536: build the rehearsal library v2 from v1 by asserted replacements; reason first in checks/s13_world_smoke_v2.reason.txt."""
import difflib
import hashlib
import pathlib

H = pathlib.Path(__file__).resolve().parent.parent
old = (H / 'checks/s11_world_lib_v1.py').read_bytes().decode('utf-8')
new = old
EDITS = [
    ("def put(path, data, mode=None):",
     "def sh_stdin(cmd):\n"
     "    \"\"\"A launch as ssh142.py sends it: the command text is in no process's command line.\"\"\"\n"
     "    subprocess.run(['bash', '--noprofile', '--norc', '-s'], input=(cmd + '\\n').encode(), check=True)\n"
     "\n\ndef put(path, data, mode=None):"),
    ("        sh('cd %s && nohup setsid bash %s", "        sh_stdin('cd %s\\nnohup setsid bash %s"),
    ("    sh('cd %s && %snohup setsid %s -B", "    sh_stdin('cd %s\\n%snohup setsid %s -B"),
    ("    listing = {'train-s02-batch-%s_sample-%d' % (m, i): None for i in range(n if keys else 3)}",
     "    info = {'h5_path': '%s/%s/0.h5' % (FROM_PREFIX, p)}\n"
     "    listing = {'train-s02-batch-%s_sample-%d' % (m, i): info for i in range(n if keys else 3)}"),
    ("REPACK = T + '/cl471/code/repack_daemon.sh'\n",
     "REPACK = T + '/cl471/code/repack_daemon.sh'\nFROM_PREFIX = '/mnt/disk1/thsxw/cl447_wayformer_h5/h5'\n"),
    ("json.dumps({'dst': d + '/0.h5', 'records': n}),",
     "json.dumps({'src': '%s/data/%s/0.h5' % (T, p), 'dst': d + '/0.h5', 'filter': 'lzf', 'groups': n,\n"
     "                                                                      'dst_bytes': os.path.getsize(d + '/0.h5')}),"),
    ("json.dumps({'differences': 0, 'groups_compared': n})))",
     "json.dumps({'groups_compared': n, 'differences': 0, 'first_differences': []})))"),
]
for a, b in EDITS:
    assert new.count(a) == 1, a
    new = new.replace(a, b)
with open(H / 'checks/s13_world_lib_v2.py', 'xb') as f:
    f.write(new.encode('utf-8'))
with open(H / 'records/s13_world_lib_v1_v2.diff', 'x', encoding='utf-8', newline='\n') as f:
    f.write('\n'.join(difflib.unified_diff(old.splitlines(), new.splitlines(), 'checks/s11_world_lib_v1.py', 'checks/s13_world_lib_v2.py', lineterm='', n=0)) + '\n')
print('GENERATED %s checks/s13_world_lib_v2.py' % hashlib.sha256(new.encode('utf-8')).hexdigest())
