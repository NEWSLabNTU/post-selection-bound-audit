"""Read completed original nuPlan CPU metadata only; never opens H5 or starts a scan."""

import base64
import contextlib
import hashlib
import importlib.util
import io
import json
import sys

from run_step1_readonly import HERE, HOSTS, T5, WRAPPERS


REMOTE = '''import base64, hashlib, json
from pathlib import Path
root = Path('/mnt/disk1/thsxw/mtr_formal_243')
control = root / 'cpu_transport_retry_control_v1'
exit_path = control / 'exit.json'
status = json.loads(exit_path.read_bytes())
expected = {'source_sha256': '05d7e7953f67e68d28e993f950fee272f5bfe1ddf2a839c69e827a45ef3ca665', 'spec_sha256': '0d06f58ae729b21299c19cac499536c949c51dd654bb0cd9ba7944cd6d57fb55'}
if status['exit_code'] != 0 or status['bindings'] != expected:
    raise ValueError('The original bound nuPlan job did not finish successfully')
for name in ('stdout.txt', 'stderr.txt'):
    if hashlib.sha256((control / name).read_bytes()).hexdigest() != status[name]:
        raise ValueError('The original durable log changed')
files = {'source_exit.json': exit_path, 'full_stdout.txt': control / 'stdout.txt',
         'full_stderr.txt': control / 'stderr.txt', 'complete.json': root / 'membership_transport_retry_v1/complete.json'}
for name, path in files.items():
    raw = path.read_bytes()
    print('COMPLETED_MEMBERSHIP_FILE', json.dumps({'file': name, 'sha256': hashlib.sha256(raw).hexdigest(),
          'base64': base64.b64encode(raw).decode()}, sort_keys=True))
'''


def main():
    records = HERE / 'records/nuplan_membership_completed_243'
    records.mkdir()
    request = records / 'request_source.sh'
    with request.open('xb') as handle:
        handle.write(b"nvidia-smi || exit $?\nenv CUDA_VISIBLE_DEVICES= PYTHONDONTWRITEBYTECODE=1 python3 -I -B - <<'CL829_READBACK'\n"
                     + REMOTE.encode() + b'\nCL829_READBACK\n')
    relative, expected = WRAPPERS['243']
    wrapper_path = T5 / relative
    if hashlib.sha256(wrapper_path.read_bytes()).hexdigest() != expected:
        raise ValueError('The original transport differs')
    spec = importlib.util.spec_from_file_location('cl829_completed_nuplan_wrapper', wrapper_path)
    wrapper = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(wrapper)
    wrapper.LOG = records / 'ssh_log'
    sys.argv = [str(wrapper_path), HOSTS['243'], '--script', str(request), '--timeout', '60']
    with contextlib.redirect_stdout(io.StringIO()):
        status = wrapper.main()
    receipt = wrapper.LOG / ('0001_' + HOSTS['243'])
    metadata = json.loads((receipt / 'meta.json').read_bytes())
    if status != 0 or metadata['rc'] != 0:
        raise RuntimeError('Completed metadata readback refused; preserve its raw output')
    rows = [json.loads(row[len('COMPLETED_MEMBERSHIP_FILE '):])
            for row in (receipt / 'stdout.txt').read_text(encoding='utf-8').splitlines()
            if row.startswith('COMPLETED_MEMBERSHIP_FILE ')]
    names = {'source_exit.json', 'full_stdout.txt', 'full_stderr.txt', 'complete.json'}
    if len(rows) != len(names) or {row['file'] for row in rows} != names:
        raise ValueError('The readback artifact inventory differs')
    for row in rows:
        raw = base64.b64decode(row['base64'], validate=True)
        if hashlib.sha256(raw).hexdigest() != row['sha256']:
            raise ValueError('Received completed metadata bytes differ')
        with (records / row['file']).open('xb') as handle:
            handle.write(raw)
    complete = json.loads((records / 'complete.json').read_bytes())
    original = (records / 'full_stdout.txt').read_text(encoding='utf-8').splitlines()
    docs = [json.loads(row) for row in original if row.startswith('{')]
    progress = [row for row in docs if 'root_id' in row]
    terminal = [row for row in docs if 'membership' in row]
    if terminal != [complete] or len(progress) != 20 or any(row['reference_only'] or row['mtr_only'] for row in progress):
        raise ValueError('Original terminal or full physical-join progress differs')
    if (complete['dataset'] != 'nuplan' or complete['membership']['rows'] != 705832
            or set(complete['orders']) != {'20261006', '20261007', '20261008'}
            or any(row['rows'] != 705832 for row in complete['orders'].values())
            or sum(row['reference'] for row in progress) != 705832 or sum(row['mtr'] for row in progress) != 705832):
        raise ValueError('Completed nuPlan population differs from the governing dispatch')
    print('NUPLAN_COMPLETED_MEMBERSHIP', json.dumps({'batches': len(progress), 'complete': complete,
          'complete_sha256': hashlib.sha256((records / 'complete.json').read_bytes()).hexdigest(),
          'scope': 'metadata and original log readback; large membership/order files not transferred'}, sort_keys=True))


if __name__ == '__main__':
    main()
