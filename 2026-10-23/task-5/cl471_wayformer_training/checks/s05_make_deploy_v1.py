"""CL471 supplement 05: write the 142 script that creates one new rehearsal directory, unpacks the payload there and starts the driver detached.
The payload travels as hex (verified by SHA on arrival).  Nothing under /home/thsxw/wf_train is written."""
import datetime
import hashlib
import io
import pathlib
import tarfile

H = pathlib.Path(__file__).resolve().parent.parent
files = {'payload/formal_daemon_v3.py': 'remote/formal_daemon_v3.py',
         'payload/launch_preconditions_v1.py': 'remote/launch_preconditions_v1.py',
         'payload/autobot_ref.json': 'ref241/configs/formal-s20261007-v1.json',
         'h/s05_harness_v1.py': 'checks/s05_harness_v1.py',
         'h/s05_stop_launcher_v1.py': 'checks/s05_stop_launcher_v1.py',
         'h/s05_stop_child_v1.py': 'checks/s05_stop_child_v1.py',
         'h/s05_rehearse_v1.py': 'checks/s05_rehearse_v1.py'}
buf, sums = io.BytesIO(), []
with tarfile.open(fileobj=buf, mode='w:gz') as tar:
    for name, rel in sorted(files.items()):
        data = (H / rel).read_bytes()
        compile(data, rel, 'exec') if rel.endswith('.py') else None
        info = tarfile.TarInfo(name)
        info.size, info.mode = len(data), 0o644
        tar.addfile(info, io.BytesIO(data))
        sums.append('%s  %s' % (hashlib.sha256(data).hexdigest(), name))
stamp = datetime.datetime.now().strftime('%Y%m%dT%H%M%S')
root = '/tmp3/thsxw_wf/cl471/rehearsal_s05_' + stamp
hexed = buf.getvalue().hex()
script = '\n'.join([
    'nvidia-smi',
    'set -eC',
    'mkdir %s' % root,
    'cd %s' % root,
    '/usr/bin/python3 -I -c "import sys; sys.stdout.buffer.write(bytes.fromhex(sys.stdin.read()))" > payload.tgz <<\'HEXEOF\'',
] + [hexed[i:i + 120] for i in range(0, len(hexed), 120)] + [
    'HEXEOF',
    'echo "%s  payload.tgz" | sha256sum -c' % hashlib.sha256(buf.getvalue()).hexdigest(),
    'tar --keep-old-files -xzf payload.tgz',
    "sha256sum -c <<'SUMEOF'",
] + sums + [
    'SUMEOF',
    'echo "entry files live: $(ls /home/thsxw/wf_train/entry/*.py | wc -l)"',
    'PYTHONDONTWRITEBYTECODE=1 nohup setsid nice -n 10 /home/thsxw/cl464/venv310/bin/python -B h/s05_rehearse_v1.py %s > driver.log 2>&1 < /dev/null &' % root,
    'sleep 3',
    'echo "REHEARSAL_DIR %s"' % root,
    "pgrep -u thsxw -fc '[s]05_rehearse_v1.py'",
    ''])
out = H / ('checks/s05_deploy_rehearsal_%s.sh' % stamp)
with open(out, 'x', encoding='utf-8', newline='\n') as f:
    f.write(script)
print(out.relative_to(H).as_posix())
