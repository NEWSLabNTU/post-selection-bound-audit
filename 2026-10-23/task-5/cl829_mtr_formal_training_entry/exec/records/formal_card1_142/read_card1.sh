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
import json, subprocess
raw = subprocess.check_output(['nvidia-smi', '-i', '1', '--query-gpu=index,uuid,name,pci.bus_id,mig.mode.current', '--format=csv,noheader'], text=True)
rows = [[field.strip() for field in row.split(',')] for row in raw.splitlines() if row.strip()]
print('GPU1_BINDING_RAW', json.dumps(rows))
if len(rows) != 1 or len(rows[0]) != 5 or rows[0][0] != '1' or 'A100' not in rows[0][2] or rows[0][4] != 'Disabled':
    raise ValueError('The registered physical GPU 1 is not a whole A100')
print('GPU1_BINDING', json.dumps(dict(zip(('index', 'uuid', 'name', 'pci_bus_id', 'mig'), rows[0])), sort_keys=True))

CL829_ARCHIVE
