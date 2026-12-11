nvidia_smi_output=$(nvidia-smi 2>&1)
nvidia_smi_rc=$?
printf '%s
' "$nvidia_smi_output"
printf 'FIRST_NVIDIA_SMI_EXIT observed=%s
' "$nvidia_smi_rc"
if [ "$nvidia_smi_rc" -ne 0 ]; then
    if [ "$nvidia_smi_rc" -ne 14 ] ||
       [ "$(printf '%s
' "$nvidia_smi_output" | awk '/^(WARNING|ERROR|Failed)/ { print }')" != 'WARNING: infoROM is corrupted at gpu 0000:01:00.0' ]; then
        exit "$nvidia_smi_rc"
    fi
fi
python3 -I -S -B - 142 <<'CL829_READ_ONLY'
"""CL829 step 1: metadata and status, without opening training H5 files."""

import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
from datetime import datetime
from pathlib import Path


def emit(name, value):
    print(name, json.dumps(value, ensure_ascii=True, sort_keys=True), flush=True)


def hash_file(path):
    digest = hashlib.sha256()
    with path.open('rb') as stream:
        for chunk in iter(lambda: stream.read(1048576), b''):
            digest.update(chunk)
    return digest.hexdigest()


def preflight_142():
    root = Path('/tmp3/thsxw_cl722_supp06_20261129')
    entry = Path('/home/thsxw/wf_train/entry')
    emit('ENTRY_SHA256', {p.name: hash_file(p) for p in sorted(entry.glob('*.py'))
                          if p.is_file() and p.resolve() == p})
    emit('TMP3_FREE_BYTES', shutil.disk_usage('/tmp3').free)
    for query in ('--query-gpu=index,uuid,name,mig.mode.current,memory.used',
                  '--query-compute-apps=gpu_uuid,pid,used_gpu_memory'):
        subprocess.run(['nvidia-smi', query, '--format=csv,noheader'], check=True)

    state = Path('/tmp3/thsxw_wf/formal_v3_2/daemon_state.json')
    runs = json.loads(state.read_bytes())['runs']
    for identity, row in runs.items():
        if not re.fullmatch(r'formal-s20261008-v\d+', identity):
            continue
        emit('THIRD_SEED_STATE', {'identity': identity, 'state': row.get('state'),
                                  'card': row.get('card'), 'pid': row.get('pid')})
        output = Path('/tmp3/thsxw_wf/formal_logs') / (identity + '.out')
        result = []
        if output.is_file():
            with output.open(encoding='utf-8', errors='replace') as stream:
                for line in stream:
                    if line.startswith('{') and '"exit_code"' in line:
                        row = json.loads(line)
                        if 'status' in row:
                            result.append({key: row.get(key) for key in ('status', 'exit_code')})
        emit('THIRD_SEED_RESULT', {'identity': identity, 'path': str(output), 'rows': result})

    files = {'0.h5', 'file_list.pkl', 'record_digests.jsonl'}
    candidates = [root] + sorted(p for p in root.glob('relay_supp08_v*') if p.is_dir())
    receipts = {}
    for parent in candidates:
        for folder in sorted(parent.glob('train-s02-batch-*')):
            match = re.fullmatch(r'(train-s02-batch-\d{4})(?:-a\d+)?', folder.name)
            certificate = folder / 'complete.json'
            if not match or not certificate.is_file() or certificate.resolve() != certificate:
                continue
            data = json.loads(certificate.read_bytes())
            sizes = data.get('files')
            if not isinstance(sizes, dict) or sizes.keys() != files:
                emit('RELAY_UNCLASSIFIED_CERTIFICATE', {'path': str(certificate), 'keys': sorted(data)})
                continue
            if all((folder / name).is_file() and (folder / name).resolve() == folder / name
                   and (folder / name).stat().st_size == info['bytes']
                   and re.fullmatch(r'[\da-f]{64}', info['sha256']) for name, info in sizes.items()):
                receipts.setdefault(match[1], []).append(str(certificate))
    emit('RELAY_RECEIPTS', {'root': str(root), 'batches': receipts, 'observed': len(receipts), 'expected': 20})


def preflight_118():
    mount = Path('/home/thsxw/labdrive_home')
    root = Path('/home/thsxw/cl820/cl823')
    observed = []
    for line in Path('/proc/self/mountinfo').read_text().splitlines():
        before, after = line.split(' - ', 1)
        if before.split()[4] == str(mount):
            observed.append(after)
    emit('LAB_MOUNT', {'path': str(mount), 'rows': observed,
                       'expected_source': 'thsxw@140.112.28.100:/home', 'expected_fs': 'fuse.sshfs'})
    if observed:
        for name in ('cl820_sample1024', 'mtr_womd_lzf_v1'):
            path = mount / name
            emit('LAB_PRODUCT', {'path': str(path), 'directory': path.is_dir()})
    for query in ('--query-gpu=index,uuid,name,compute_cap,memory.used,driver_version',
                  '--query-compute-apps=gpu_uuid,pid,used_gpu_memory'):
        subprocess.run(['nvidia-smi', query, '--format=csv,noheader'], check=True)
    candidates = [root / 'venv/bin/python', root / 'venv/pyvenv.cfg',
                  root / 'venv/lib/python3.10/site-packages/cl820_runtime.pth']
    emit('CL823_RUNTIME', {str(p): p.is_file() for p in candidates})
    packages = root / 'src/unitraj/models/mtr/ops'
    for name in ('attention', 'knn'):
        directory = packages / name
        emit('CL823_OPERATOR', {'path': str(directory), 'directory': directory.is_dir(),
                                'so': {str(p): hash_file(p) for p in directory.glob('*.so')
                                       if p.is_file() and p.resolve() == p}})


def products(root, pattern):
    folder = root / 'products'
    labels = [p.name for p in sorted(folder.glob(pattern))
              if (p / 'complete.json').is_file() and p.resolve() == p]
    emit('SOURCE_PRODUCTS', {'path': str(folder), 'directory': folder.is_dir(),
                             'certified': len(labels), 'labels': labels})


def preflight_241():
    root = Path('/home/thsxw/cl722_supp06_20261129')
    target = root / 'training_identity_disclosure'
    present = os.path.lexists(target)
    emit('ATTRIBUTION_DIRECTORY', {'path': str(target), 'observed_present': present, 'expected_present': False})
    source = Path('/mnt/evo/thsxw/womd_train/cl211_logs/full_sample_identity_manifest.jsonl')
    expected = '9ca2b31fb50cef415458f31f64dadc41100e7bc60faa5fb2fe25585d7232415c'
    emit('CL211_MANIFEST', {'path': str(source), 'observed': hash_file(source), 'expected': expected})
    products(root, '[0-9][0-9][0-9][0-9][0-9]')
    old_root = Path('/home/thsxw/cl417_evo_relocated/womd_train/cache_v2')
    emit('AUTOBOT_CACHE', {'path': str(old_root), 'directory': old_root.is_dir(),
                           'root_file_lists': sum(1 for p in old_root.glob('training-[0-9]*/file_list.pkl') if p.is_file())})
    emit('ACCOUNT', {'uid': os.getuid(), 'expected_uid_for_attribution': 1000090})


def preflight_243():
    root = Path('/mnt/disk1/thsxw/cl722_supp06_20261129')
    products(root, 'train-s02-batch-[0-9][0-9][0-9][0-9]')
    emit('SOURCE_ROOT', {'path': str(root), 'directory': root.is_dir()})


if __name__ == '__main__':
    emit('OBSERVED', {'host': os.uname().nodename, 'time': datetime.now().astimezone().isoformat()})
    globals()['preflight_' + sys.argv[1]]()

CL829_READ_ONLY
