"""Stage the single CL965 R2 engineering retry without rewriting its first run."""

import base64
import hashlib
import sys
from pathlib import Path


def main(folder, destination):
    source = '/home/thsxw/cl131/cl965_apply_entry/stage1_r2'
    retry = source + '_retry'
    launch = (folder / 'launch_r2.sh').read_text(encoding='ascii')
    lines = ['set -eu', 'umask 077', f'previous={source}', f'root={retry}',
             'test "$(cat "$previous/R2_RC")" = 3', 'mkdir "$root"', 'cd "$root"',
             'mkdir code input private private/runtime',
             'cp -- "$previous"/code/*.py code/', 'cp -- "$previous"/input/* input/',
             'for file in input/*; do cmp -s "$file" "$previous/$file"; done',
             'cp -- "$previous/ACCEPTANCE_PLAN_CL965_R2.md" .',
             'cp -- "$previous/R3_COMPLETE_UTC" .',
             'cp -- "$previous/synthetic_protected_target" .']
    for name in ('apply_dev_retry.py', 'read_isolation_retry.py', 'RETRY_CL965_R2.md'):
        entry = (folder / name).read_bytes()
        path = 'code/' + name if name.endswith('.py') else name
        lines.extend([f"base64 -d > '{path}' <<'PAYLOAD'", base64.b64encode(entry).decode('ascii'), 'PAYLOAD',
                      f"printf '%s  %s\\n' {hashlib.sha256(entry).hexdigest()} '{path}' | sha256sum -c"])
    lines.extend([
        "/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -I -B - <<'STAGING'",
        'import hashlib, json', 'from pathlib import Path', 'p = Path("input/code_digests.json")',
        'data = json.loads(p.read_bytes())',
        'for name in ("apply_dev_retry.py", "read_isolation_retry.py"):',
        '    data[name] = hashlib.sha256((Path("code") / name).read_bytes()).hexdigest()',
        'p.write_text(json.dumps(data, sort_keys=True), encoding="utf-8")', 'STAGING',
    ])
    launch = launch.replace(source, retry).replace('apply_dev.py', 'apply_dev_retry.py')
    launch = launch.replace('TMPDIR="$root/private" HOME="$root/private"',
                            'TMPDIR="$root/private/runtime" HOME="$root/private/runtime"')
    destination.write_bytes(('\n'.join(lines) + '\n' + launch).encode('ascii'))


if __name__ == '__main__':
    main(*(Path(value).resolve() for value in sys.argv[1:]))
