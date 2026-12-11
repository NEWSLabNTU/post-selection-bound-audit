nvidia_smi_output=$(nvidia-smi 2>&1)
nvidia_smi_rc=$?
printf '%s\n' "$nvidia_smi_output" >&2
printf 'FIRST_NVIDIA_SMI_EXIT observed=%s\n' "$nvidia_smi_rc" >&2
if [ "$nvidia_smi_rc" -ne 0 ]; then
    if [ "$nvidia_smi_rc" -ne 14 ] ||
       [ "$(printf '%s\n' "$nvidia_smi_output" | awk '/^(WARNING|ERROR|Failed)/ { print }')" != 'WARNING: infoROM is corrupted at gpu 0000:01:00.0' ]; then
        exit "$nvidia_smi_rc"
    fi
fi
python3 -I -S -B - <<'CL829_ARCHIVE'
import hashlib, sys
from pathlib import Path
path = Path('/tmp3/thsxw_mtr_formal/nuplan_short_20261202_a/native_a/runs/cl829-nuplan-142-short-native_a-a/checkpoints/epoch=002-bac1a07feb39f4d63.ckpt')
def digest():
    value = hashlib.sha256()
    with path.open('rb') as handle:
        for block in iter(lambda: handle.read(2**20), b''):
            value.update(block)
    return value.hexdigest()
if path.resolve(strict=True) != path or not path.is_file() or path.stat().st_size != 783998301 or digest() != '2c276223d9b4b12c033251da0f5d12c4e8cf38957794e0d706c184cb4b218ecd':
    raise ValueError('Source checkpoint bytes differ before transfer')
with path.open('rb') as handle:
    for block in iter(lambda: handle.read(2**20), b''):
        sys.stdout.buffer.write(block)
sys.stdout.buffer.flush()
if digest() != '2c276223d9b4b12c033251da0f5d12c4e8cf38957794e0d706c184cb4b218ecd':
    raise ValueError('Source checkpoint changed during transfer')

CL829_ARCHIVE
