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
path = Path('/home/thsxw/mtr_formal_241/womd_accept_20261202_01/reference_c/checkpoints/epoch=002-b1ba642a6fde44d94.ckpt')
def digest():
    value = hashlib.sha256()
    with path.open('rb') as handle:
        for block in iter(lambda: handle.read(2**20), b''):
            value.update(block)
    return value.hexdigest()
if path.resolve(strict=True) != path or not path.is_file() or path.stat().st_size != 783998557 or digest() != 'e4d313bd76159226a92eca62229f8ee4a0722cf3e14b14fdf5e92c772a6abaed':
    raise ValueError('Source checkpoint bytes differ before transfer')
with path.open('rb') as handle:
    for block in iter(lambda: handle.read(2**20), b''):
        sys.stdout.buffer.write(block)
sys.stdout.buffer.flush()
if digest() != 'e4d313bd76159226a92eca62229f8ee4a0722cf3e14b14fdf5e92c772a6abaed':
    raise ValueError('Source checkpoint changed during transfer')

CL829_ARCHIVE
