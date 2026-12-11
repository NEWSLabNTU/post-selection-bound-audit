set -eu
t=/mnt/evo/thsxw/cl436_a_dev35_02
py=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
p=3918670
if ! test -f "$t/CL893_ASSEMBLY_R2.exit"; then
    ps -o pid,ppid,stat,etime,%cpu,rss,comm --pid "$p" --ppid "$p" || test -f "$t/CL893_ASSEMBLY_R2.exit"
    exit
fi
"$py" -I -B - <<'PYEOF'
import hashlib
import json
from pathlib import Path
import re
T = Path('/mnt/evo/thsxw/cl436_a_dev35_02')
status = int((T/'CL893_ASSEMBLY_R2.exit').read_text())
print('assembly_exit=' + str(status))

def administrative(path):
    if path.is_file() and path.resolve() == path:
        raw = path.read_bytes()
        print(path.name, hashlib.sha256(raw).hexdigest(), len(raw))
        return raw
    return b''

output = administrative(T/'CL893_ASSEMBLY_R2.out')
if status == 0:
    result = json.loads(output.splitlines()[-1])
    print(json.dumps({k: result[k] for k in ('status','launch','launcher','release','inventory_rows')}, sort_keys=True))
else:
    keys = ('import_seed_discovery', 'import_joint_discovery','import_seed_replay','import_joint_replay',
            'entry_search','t3','release')
    docs = [output]
    for key in keys:
        docs.extend(administrative(T/'release_assembly'/(key+s)) for s in ('.out','.err'))
    docs.extend(administrative(T/'release_r2'/name) for name in
                ('staging_check.out','staging_check.err','release_build.err'))
    for raw in docs:
        for line in raw.decode(errors='replace').splitlines():
            if re.fullmatch(r'[A-Za-z_][A-Za-z_0-9]*(?:Error|Refused): [A-Za-z0-9_ ()-]+', line):
                print(line)
            elif re.fullmatch(r'\{"phase": "(seed|joint)", "status": "refused", "category": "[A-Za-z]+"\}', line):
                print(line)
            elif re.fullmatch(r'  File "[^"]+/(?:womdr/[a-z_]+|[a-z_0-9]+)\.py", line \d+, in [a-zA-Z0-9_<>]+', line):
                print(line)
    print('reader_admitted=' + str((T/'ADMISSION.jsonl').exists()).lower())
PYEOF
