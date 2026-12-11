"""CL471 supplement 06: write the 142 script that creates one new directory for the candidates' rehearsal and starts it detached."""
import datetime
import hashlib
import io
import pathlib
import tarfile

H = pathlib.Path(__file__).resolve().parent.parent
files = {'payload/deploy_start_v3_1.sh': 'remote/deploy_start_v3_1.sh',
         'payload/watch_launch_v4_1.sh': 'remote/watch_launch_v4_1.sh',
         'payload/s06_acceptance_compare_142_v2.sh': 'checks/s06_acceptance_compare_142_v2.sh',
         'payload/formal_daemon_v3.py': 'remote/formal_daemon_v3.py',
         'payload/formal_daemon_v3_1.py': 'remote/formal_daemon_v3_1.py',
         'payload/launch_preconditions_v1.py': 'remote/launch_preconditions_v1.py',
         'payload/autobot_ref.json': 'ref241/configs/formal-s20261007-v1.json',
         'h/s05_harness_v1.py': 'checks/s05_harness_v1.py',
         'h/s06_harness_v1.py': 'checks/s06_harness_v1.py',
         'h/s06_rehearse_v1.py': 'checks/s06_rehearse_v1.py',
         'h/s06_fault_harness_v2.py': 'checks/s06_fault_harness_v2.py',
         'h/s06_extra_cases_v2.py': 'checks/s06_extra_cases_v2.py',
         'h/s06_rehearse_start_v2.py': 'checks/s06_rehearse_start_v2.py',
         'h/s06_run_candidates_v2.sh': 'checks/s06_run_candidates_v2.sh'}
buf, sums = io.BytesIO(), []
with tarfile.open(fileobj=buf, mode='w:gz') as tar:
    for name, rel in sorted(files.items()):
        data = (H / rel).read_bytes()
        assert b'\r' not in data, rel
        if rel.endswith('.py'):
            compile(data, rel, 'exec')
        info = tarfile.TarInfo(name)
        info.size, info.mode = len(data), 0o644
        tar.addfile(info, io.BytesIO(data))
        sums.append('%s  %s' % (hashlib.sha256(data).hexdigest(), name))
stamp = datetime.datetime.now().strftime('%Y%m%dT%H%M%S')
root = '/tmp3/thsxw_wf/cl471/rehearsal_s06_candidates_' + stamp
hexed = buf.getvalue().hex()
script = '\n'.join([
    'nvidia-smi -L',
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
    'nohup setsid nice -n 10 bash h/s06_run_candidates_v2.sh %s > run.log 2>&1 < /dev/null &' % root,
    'sleep 1',
    'echo "REHEARSAL_DIR %s"' % root,
    ''])
out = H / ('checks/s06_deploy_candidates_%s.sh' % stamp)
with open(out, 'x', encoding='utf-8', newline='\n') as f:
    f.write(script)
print(out.relative_to(H).as_posix())
