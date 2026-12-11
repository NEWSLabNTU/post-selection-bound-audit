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
path = Path('/tmp3/thsxw_mtr_formal/archive_protocol_fixture/acks/epoch=001-bfixture.ckpt.archive_ack.json')
if not path.parent.is_dir() or path.parent.resolve(strict=True) != path.parent:
    raise ValueError('Source acknowledgement directory is not canonical')
raw = base64.b64decode('eyJhcmNoaXZlX2NoZWNrcG9pbnQiOiJEOlxcQ29kZXhcXDIwMjYtMTAtMjNcXHRhc2stNVxcY2w4MjlfbXRyX2Zvcm1hbF90cmFpbmluZ19lbnRyeVxcZXhlY1xcY2hlY2twb2ludF9hcmNoaXZlXFxycGNfZml4dHVyZV8xNDJcXGVwb2NoPTAwMS1iZml4dHVyZS5ja3B0IiwiYXJjaGl2ZV9ob3N0IjoiTEFQVE9QLTcwQUVWQTMwIiwiYXJjaGl2ZV9yb290IjoiRDpcXENvZGV4XFwyMDI2LTEwLTIzXFx0YXNrLTVcXGNsODI5X210cl9mb3JtYWxfdHJhaW5pbmdfZW50cnlcXGV4ZWNcXGNoZWNrcG9pbnRfYXJjaGl2ZVxccnBjX2ZpeHR1cmVfMTQyIiwiY2hlY2twb2ludF9zaGEyNTYiOiJmNzg5YTZiYmNmYWExMmY5YzE5MzcxMmEwYjEyNGU4MjljMmZlOTZkMTg3M2U2OGFkMGE4MmI1NjZkMmMzMDMxIiwiY29tcG9uZW50c19zaGEyNTYiOiI0ZDJhYWUxMTAzYTNhYmQzMDhjZGZlNGY2ZmQ2OTdiOWIyODMzMzhmY2ExMzAwMGE5OTg0NGU1MzNjMjM0ODNmIiwiaWRlbnRpdHkiOiJjbDgyOS1hcmNoaXZlLXN0YXRpYy1maXh0dXJlIiwibnVtcHkiOiIyLjAuMiIsIm9ic2VydmVkX3V0YyI6IjIwMjYtMTItMDFUMDk6NDU6MDkuOTgyNTI3KzAwOjAwIiwicGVyX3RlbnNvcl9lcXVhbCI6dHJ1ZSwicHJvdG9jb2xfY29kZV9zaGEyNTYiOiJkMWJkOTljNGEwOGZiMTg1NmZlODdiNzczODQzNTUxZmUzZjljMmIzZGNhZjIyOGExNjdkMWExNTZjOTAzYzlmIiwicmVjZWl2ZXJfY29kZV9zaGEyNTYiOiIyOTVkMWY5YmVmY2NmNWFlZjFhYmYwZDU5NTIzZTYyOTY1NDA3Y2RkYTRiMGU0MDQwYjAyYzk3OWI2MTAyNmYyIiwicmVxdWVzdF9zaGEyNTYiOiJiYjUxNmQxZTgxNzYwNzAyODYzMzY4N2RiMzUzNTE3OWM2NWIwYzIxMTc2YTBiNzU0MGEyMDE5YmMwN2JlNTU2Iiwic2NoZW1hIjoiY2w4MjktYXR0YWNoZWQtcmVwbGljYS12MSIsInRvcmNoIjoiMi44LjArY3B1In0K', validate=True)
if hashlib.sha256(raw).hexdigest() != 'ad63d54847eebfba257d021c46a3b25a972803929efcc4a71423b8247e888c36':
    raise ValueError('Acknowledgement transfer digest differs')
part = Path(str(path) + '.part')
with part.open('xb') as handle:
    handle.write(raw)
    handle.flush()
    os.fsync(handle.fileno())
os.link(part, path)
print('ARCHIVE_ACKNOWLEDGEMENT_SHA256', hashlib.sha256(path.read_bytes()).hexdigest())

CL829_ARCHIVE
