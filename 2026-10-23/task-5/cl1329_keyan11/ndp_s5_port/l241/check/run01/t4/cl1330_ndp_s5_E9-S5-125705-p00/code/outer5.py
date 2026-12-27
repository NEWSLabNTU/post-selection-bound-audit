
import json, os, subprocess, sys, time
from pathlib import Path
root, grant, package, lane = Path(sys.argv[1]), sys.argv[2], sys.argv[3], sys.argv[4]
exit_file = root / 'admin' / (lane + '.exit.json')
fd = os.open(exit_file, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
child_out = open(root / 'admin' / (lane + '.child.txt'), 'xb')
args = [sys.executable, '-I', '-B', str(root / 'code/entry5.py'), str(root), grant, package, lane]
if os.environ.get('STANDIN_BAD') == '1':
    args = args[:2] + args[3:]
p = subprocess.Popen(args, cwd=str(root), stdin=subprocess.DEVNULL, stdout=child_out, stderr=subprocess.STDOUT)
rc = p.wait()
child_out.close()
os.write(fd, (json.dumps(dict(lane=lane, rc=rc), sort_keys=True) + '\n').encode())
os.close(fd)
