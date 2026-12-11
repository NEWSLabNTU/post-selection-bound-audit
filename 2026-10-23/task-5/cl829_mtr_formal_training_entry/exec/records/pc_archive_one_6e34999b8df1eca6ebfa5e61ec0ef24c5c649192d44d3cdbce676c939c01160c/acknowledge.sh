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
path = Path('/home/thsxw/mtr_formal_241/womd_accept_20261202_01/archive_acks/epoch=002-bcd4b1b2f85704dc8.ckpt.archive_ack.json')
if not path.parent.is_dir() or path.parent.resolve(strict=True) != path.parent:
    raise ValueError('Source acknowledgement directory is not canonical')
raw = base64.b64decode('eyJhcmNoaXZlX2NoZWNrcG9pbnQiOiJEOlxcQ29kZXhcXDIwMjYtMTAtMjNcXHRhc2stNVxcY2w4MjlfbXRyX2Zvcm1hbF90cmFpbmluZ19lbnRyeVxcZXhlY1xcY2hlY2twb2ludF9hcmNoaXZlXFx3b21kXzI0MVxcYWNjZXB0XzIwMjYxMjAyXzAxXFxlcG9jaD0wMDItYmNkNGIxYjJmODU3MDRkYzguY2twdCIsImFyY2hpdmVfaG9zdCI6IkxBUFRPUC03MEFFVkEzMCIsImFyY2hpdmVfcm9vdCI6IkQ6XFxDb2RleFxcMjAyNi0xMC0yM1xcdGFzay01XFxjbDgyOV9tdHJfZm9ybWFsX3RyYWluaW5nX2VudHJ5XFxleGVjXFxjaGVja3BvaW50X2FyY2hpdmVcXHdvbWRfMjQxXFxhY2NlcHRfMjAyNjEyMDJfMDEiLCJjaGVja3BvaW50X3NoYTI1NiI6ImI3NjU3NDc2M2NmODEzYjIzYjg1ZmJjMDQxNzI4YjdjNDZhZmI4ODhjNDk4NGJhMTBmYWNkZDhhYzZhN2I0NjUiLCJjb21wb25lbnRzX3NoYTI1NiI6ImQ0MjA3YTJjZThiMTUzMzM5NDdjMzVmY2I0OGVhYTI1Njg3ODk4M2NlMGY3MmQ1MTA4MjVkMDUxNjY2NGI5NjIiLCJpZGVudGl0eSI6ImNsODI5LXdvbWQtMjQxLW5hdGl2ZSIsIm51bXB5IjoiMi4wLjIiLCJvYnNlcnZlZF91dGMiOiIyMDI2LTEyLTAyVDA5OjU4OjU2LjE5ODgzNSswMDowMCIsInBlcl90ZW5zb3JfZXF1YWwiOnRydWUsInByb3RvY29sX2NvZGVfc2hhMjU2IjoiODY0NDBmYzI0OGJjOTMyMTM4NmFlNzA2NWVmNzRhODAyMzZiZDc0ODM4ZTQ2OGJhNWU2NTUzMTg4MGE4ZDZkMSIsInJlY2VpdmVyX2NvZGVfc2hhMjU2IjoiODJkMDEyZTU4YWMxZTkzODU3ZDg0OThkYzViMzQxNDNlNzIwNGNlZGE3NmIxMTUwOGVkODBiZDE4YzU5OGI1YiIsInJlcXVlc3Rfc2hhMjU2IjoiNmUzNDk5OWI4ZGYxZWNhNmViZmE1ZTYxZWMwZWYyNGM1YzY0OTE5MmQ0NGQzY2RiY2U2NzZjOTM5YzAxMTYwYyIsInNjaGVtYSI6ImNsODI5LWF0dGFjaGVkLXJlcGxpY2EtdjEiLCJ0b3JjaCI6IjIuOC4wK2NwdSJ9Cg==', validate=True)
if hashlib.sha256(raw).hexdigest() != '9a62df7c800d3fe27fd995dc2f663f274608e848abd5e2b7a019c5c66ff99acb':
    raise ValueError('Acknowledgement transfer digest differs')
part = Path(str(path) + '.part')
with part.open('xb') as handle:
    handle.write(raw)
    handle.flush()
    os.fsync(handle.fileno())
os.link(part, path)
print('ARCHIVE_ACKNOWLEDGEMENT_SHA256', hashlib.sha256(path.read_bytes()).hexdigest())

CL829_ARCHIVE
