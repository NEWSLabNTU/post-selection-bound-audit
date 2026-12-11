set -eu
python3 -B - <<'PY'
from pathlib import Path
import os,subprocess,json
p=Path('/proc/1422037')
if p.exists():
    cmd=(p/'cmdline').read_bytes().replace(b'\0',b' ').decode()
    expected='tar -c -C /home/thsxw/ndpnet_densetnt_evalprep_20261203 native_v1 access.jsonl '
    print('OWN_TRANSFER_IDENTITY',json.dumps(dict(pid=1422037,observed=cmd,expected=expected,uid=p.stat().st_uid)))
    if cmd==expected and p.stat().st_uid==os.getuid():
        subprocess.run(['ionice','-c2','-n7','-p','1422037'],check=True)
        subprocess.run(['ionice','-p','1422037'],check=True)
PY
