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
path = Path('/home/thsxw/mtr_formal_241/womd_accept_20261202_01/native_b_recovery/checkpoints/epoch=002-bcd4b1b2f85704dc8.ckpt')
def digest():
    value = hashlib.sha256()
    with path.open('rb') as handle:
        for block in iter(lambda: handle.read(2**20), b''):
            value.update(block)
    return value.hexdigest()
if path.resolve(strict=True) != path or not path.is_file() or path.stat().st_size != 783998557 or digest() != 'b76574763cf813b23b85fbc041728b7c46afb888c4984ba10facdd8ac6a7b465':
    raise ValueError('Source checkpoint bytes differ before transfer')
with path.open('rb') as handle:
    remaining = 258740224
    prefix = hashlib.sha256()
    while remaining:
        block = handle.read(min(2**20, remaining))
        if not block:
            raise ValueError('Checkpoint prefix ended early')
        prefix.update(block)
        remaining -= len(block)
    if prefix.hexdigest() != '4eb7db0269c4e7d5cec88d58dd7f87ead125e9ed1b5bfd0497b60a628f85fcf6':
        raise ValueError('241 prefix differs from the bytes preserved by the PC receiver')
    for block in iter(lambda: handle.read(2**20), b''):
        sys.stdout.buffer.write(block)
sys.stdout.buffer.flush()
if digest() != 'b76574763cf813b23b85fbc041728b7c46afb888c4984ba10facdd8ac6a7b465':
    raise ValueError('Source checkpoint changed during transfer')

CL829_ARCHIVE
