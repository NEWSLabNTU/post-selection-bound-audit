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
python3 -I -S -B - <<'CL829_BASIS'
"""Export a bound reference config and current MTR code/config metadata, never data H5."""

import base64
import hashlib
import json
from pathlib import Path


def export(path, expected, source_root):
    path, source_root = Path(path), Path(source_root)
    raw = path.read_bytes()
    if path.resolve(strict=True) != path or hashlib.sha256(raw).hexdigest() != expected:
        raise ValueError('The reference config differs from its earlier bound bytes')
    files = [item for item in (source_root / 'unitraj').rglob('*')
             if item.is_file() and item.suffix in ('.py', '.cu', '.cpp', '.h', '.so')
             and 'build' not in item.relative_to(source_root).parts]
    files.extend(source_root / name for name in ('unitraj/configs/config.yaml', 'unitraj/configs/method/MTR.yaml',
                 'unitraj/models/mtr/cluster_64_center_dict_6s.pkl', 'unitraj/models/mtr/cluster_64_center_dict_8s.pkl'))
    hashes = {}
    for item in files:
        if item.resolve(strict=True) != item:
            raise ValueError('The MTR source chain contains a noncanonical path')
        hashes[item.relative_to(source_root).as_posix()] = hashlib.sha256(item.read_bytes()).hexdigest()
    result = {'reference_config': {'path': str(path), 'sha256': expected, 'base64': base64.b64encode(raw).decode()},
              'mtr_source_root': str(source_root), 'bound_source_sha256': hashes}
    print(json.dumps(result, sort_keys=True), flush=True)

export('/tmp3/thsxw_wf/formal_v3_2/configs/formal-s20261006-v1.json', '6bd4536d89f50b72e5f5052b103ac8956b2059294d95581dfd2f1f231217d2fe', '/tmp3/thsxw_cl722_mtr_trial_20261128/src')

CL829_BASIS
