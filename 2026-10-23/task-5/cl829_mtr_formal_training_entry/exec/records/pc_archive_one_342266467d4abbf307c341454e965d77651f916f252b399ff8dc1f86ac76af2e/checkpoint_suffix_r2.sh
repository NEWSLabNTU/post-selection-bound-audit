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
path = Path('/home/thsxw/mtr_formal_241/womd_accept_20261202_01/timing_non_strict/checkpoints/epoch=001-b064834e4095e442a.ckpt')
def digest():
    value = hashlib.sha256()
    with path.open('rb') as handle:
        for block in iter(lambda: handle.read(2**20), b''):
            value.update(block)
    return value.hexdigest()
if path.resolve(strict=True) != path or not path.is_file() or path.stat().st_size != 783998301 or digest() != 'a2a5d5c47b7939bf8dc25e11bb68f7fa319730762937b034d36ebaf36e87444f':
    raise ValueError('Source checkpoint bytes differ before transfer')
with path.open('rb') as handle:
    remaining = 462946304
    prefix = hashlib.sha256()
    while remaining:
        block = handle.read(min(2**20, remaining))
        if not block:
            raise ValueError('Checkpoint prefix ended early')
        prefix.update(block)
        remaining -= len(block)
    if prefix.hexdigest() != '899dc9e37166924683a6068e285fcb6b371cbf64cd59451b9121e578f1579514':
        raise ValueError('241 prefix differs from the bytes preserved by the PC receiver')
    for block in iter(lambda: handle.read(2**20), b''):
        sys.stdout.buffer.write(block)
sys.stdout.buffer.flush()
if digest() != 'a2a5d5c47b7939bf8dc25e11bb68f7fa319730762937b034d36ebaf36e87444f':
    raise ValueError('Source checkpoint changed during transfer')

CL829_ARCHIVE
