set -eu
python3 -B - <<'PY'
from pathlib import Path
import os,json
for p in Path('/proc').iterdir():
    if not p.name.isdigit():continue
    try:
        if p.stat().st_uid!=os.getuid():continue
        cmd=(p/'cmdline').read_bytes().replace(b'\0',b' ').decode(errors='replace')
        if 'tar -c -C /home/thsxw/ndpnet_densetnt_evalprep_20261203' in cmd:
            print(json.dumps(dict(pid=p.name,cmd=cmd,status=(p/'status').read_text(),wchan=(p/'wchan').read_text(),io=(p/'io').read_text())))
    except (FileNotFoundError,ProcessLookupError):pass
PY
