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
import base64, hashlib, os
from pathlib import Path
path = Path('/home/thsxw/mtr_formal_241/womd_accept_20261202_01/archive_acks/epoch=002-b1ba642a6fde44d94.ckpt.archive_ack.json')
if not path.parent.is_dir() or path.parent.resolve(strict=True) != path.parent:
    raise ValueError('Source acknowledgement directory is not canonical')
raw = base64.b64decode('eyJhcmNoaXZlX2NoZWNrcG9pbnQiOiJEOlxcQ29kZXhcXDIwMjYtMTAtMjNcXHRhc2stNVxcY2w4MjlfbXRyX2Zvcm1hbF90cmFpbmluZ19lbnRyeVxcZXhlY1xcY2hlY2twb2ludF9hcmNoaXZlXFx3b21kXzI0MVxcYWNjZXB0XzIwMjYxMjAyXzAxXFxlcG9jaD0wMDItYjFiYTY0MmE2ZmRlNDRkOTQuY2twdCIsImFyY2hpdmVfaG9zdCI6IkxBUFRPUC03MEFFVkEzMCIsImFyY2hpdmVfcm9vdCI6IkQ6XFxDb2RleFxcMjAyNi0xMC0yM1xcdGFzay01XFxjbDgyOV9tdHJfZm9ybWFsX3RyYWluaW5nX2VudHJ5XFxleGVjXFxjaGVja3BvaW50X2FyY2hpdmVcXHdvbWRfMjQxXFxhY2NlcHRfMjAyNjEyMDJfMDEiLCJjaGVja3BvaW50X3NoYTI1NiI6ImU0ZDMxM2JkNzYxNTkyMjZhOTJlY2E2MjIyOWY4ZWU0YTA3MjJjZjNlMTRiMTRmZGY1ZTkyYzc3MmE2YWJhZWQiLCJjb21wb25lbnRzX3NoYTI1NiI6ImI3Y2RkMjEyMWNiMDJmMjgzYjc0NGM4Nzk1OTA1ZjA0YmQ3ZDhkNGJiMDlhOWZlZmJhZDJjMWVmNGRlZjE3M2YiLCJpZGVudGl0eSI6ImNsODI5LXdvbWQtMjQxLXJlZmVyZW5jZSIsIm51bXB5IjoiMi4wLjIiLCJvYnNlcnZlZF91dGMiOiIyMDI2LTEyLTAyVDA1OjQwOjI0LjY2NDQ2NCswMDowMCIsInBlcl90ZW5zb3JfZXF1YWwiOnRydWUsInByb3RvY29sX2NvZGVfc2hhMjU2IjoiODY0NDBmYzI0OGJjOTMyMTM4NmFlNzA2NWVmNzRhODAyMzZiZDc0ODM4ZTQ2OGJhNWU2NTUzMTg4MGE4ZDZkMSIsInJlY2VpdmVyX2NvZGVfc2hhMjU2IjoiODJkMDEyZTU4YWMxZTkzODU3ZDg0OThkYzViMzQxNDNlNzIwNGNlZGE3NmIxMTUwOGVkODBiZDE4YzU5OGI1YiIsInJlcXVlc3Rfc2hhMjU2IjoiNzJhNThlMTg4NWU2MmQyZDYzYWYwZjVlMmEyMDE2MDg5ZTEzYTRlNmRhNWY3YWU4MzNmNTA0ZDZiYmE4YTkwNCIsInNjaGVtYSI6ImNsODI5LWF0dGFjaGVkLXJlcGxpY2EtdjEiLCJ0b3JjaCI6IjIuOC4wK2NwdSJ9Cg==', validate=True)
if hashlib.sha256(raw).hexdigest() != '8189f1ad8ab0855aedbb5cdfa1d10c462e17c576a2d52600b92394d2593ba3ff':
    raise ValueError('Acknowledgement transfer digest differs')
part = Path(str(path) + '.part')
with part.open('xb') as handle:
    handle.write(raw)
    handle.flush()
    os.fsync(handle.fileno())
os.link(part, path)
print('ARCHIVE_ACKNOWLEDGEMENT_SHA256', hashlib.sha256(path.read_bytes()).hexdigest())

CL829_ARCHIVE
