"""Build hash-checked transfer scripts for the two explicitly authorized hosts."""

import base64
import hashlib
import sys
from pathlib import Path


def text(stage):
    return ['set -euo pipefail', 'nvidia-smi --query-gpu=index,memory.used,memory.total,utilization.gpu --format=csv,noheader',
            'free -g', "date '+%FT%T%z'", 'umask 077', stage,
            'mkdir -p "$root"', 'cd "$root"', 'mkdir code',
            'export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 CUDA_VISIBLE_DEVICES=']


def deploy(lines, files):
    for name, source in files.items():
        raw = source.read_bytes()
        digest = hashlib.sha256(raw).hexdigest()
        lines.extend([f"base64 -d > 'code/{name}' <<'PAYLOAD'", base64.b64encode(raw).decode('ascii'), 'PAYLOAD',
                      f"printf '%s  code/{name}\\n' {digest} | sha256sum -c"])


def write(output, lines):
    with output.open('xb') as handle:
        handle.write(('\n'.join(lines) + '\n').encode('ascii'))


def prepare_243(folder, output):
    root = '/mnt/disk1/thsxw/unitraj_av2_v1'
    script = text(f'root={root}/cl965_stage2/a1')
    names = ('enumerate_recordings_v1.py', 'anchor_grid_v1.json', 'anchor_keys_v1.py', 'coverage_v1.py',
             'assemble_dev_recordings.py', 'rehearse_coverage.py')
    deploy(script, {name: folder / name for name in names})
    script.extend([
        f'base={root}',
        'source="$base/code/task_B_dev_manifest_2026-10-23_v3"',
        'python="$base/env/miniforge3/envs/convert_nuplan/bin/python"',
        'run=(nice -n 19 "$python" -B)',
        'dev_allow="$source/train_development_full_db_extraction_allowlist.csv"',
        'if test ! -f "$dev_allow"; then dev_allow="$base/runtime/task_B_dev_manifest_2026-10-23_v3/run_v1/train_development_full_db_extraction_allowlist.csv"; fi',
        '"${run[@]}" code/assemble_dev_recordings.py "$base/cl968_rehearsal/inputs/s05_members.txt" "$dev_allow" recordings.json',
        '"${run[@]}" code/rehearse_coverage.py',
        '"${run[@]}" code/enumerate_recordings_v1.py "$base/cl968_rehearsal/dbroot" recordings.json code/anchor_grid_v1.json "$source/enumerate_dev_anchors.py" "$source/task_B_config.json" independent.json',
        'control="$base/runtime/task_D_dev_conversion_2026-10-23_v1/lists/dev2915.cbound.json"',
        '"${run[@]}" code/coverage_v1.py "$control" 7ac982fa92afaf9b44642db754195a5a588f55d3080c478a6ba029c729e24e9d recordings.json independent.json code/anchor_grid_v1.json',
    ])
    write(output, script)


def prepare_241(folder, output, identity_sha, eligibility, counts):
    root = '/home/thsxw/cl965_stage2/a5'
    script = text(f'root={root}')
    names = ('anchor_grid_v1.json', 'anchor_keys_v1.py', 'coverage_v1.py', 'protected_eligibility.py', 'decision_probe.py')
    deploy(script, {**{name: folder / name for name in names}, 'read_isolation_retry.py': folder.parent / 'exec' / 'read_isolation_retry.py'})
    for name, source, expected in (
        ('REGISTERED_ELIGIBILITY_SOURCE', eligibility, '0de573016638ddb4315b7961d1611565926fba933c0290946f9846e9f2727945'),
        ('REGISTERED_COUNTS_SOURCE', counts, 'c5a099e586dbe35f20f7b4c1915459c36451b5991524f6dafdec3cd0ad1d23f9'),
    ):
        raw = source.read_bytes()
        if hashlib.sha256(raw).hexdigest() != expected:
            raise ValueError(f'{name} frozen digest')
        script.append(f"export {name}='{base64.b64encode(raw).decode('ascii')}'")
    script.extend([
        'data=/home/thsxw/cl968_h5rehearsal',
        'python=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python',
        'run=(nice -n 19 "$python" -B)',
        'h5="$data/h5/0.h5"',
        "printf '%s  %s\\n' 179a585896bc8bca33b1c88d60285faf91b774aee25b3cfcddd64e4711963210 \"$data/inputs/s07_rows.json\" a55f7270b0cc86813082e464182befdf79df1236d54258e86dcad4804bae38cd \"$data/inputs/s07_pull_sums.txt\" 651d30308687b7a7b72e28f8a3cb97b4f3824d9132df71b1b8ce534dee0d3af7 /home/thsxw/cl133/code/base_dataset_provenance_cl133.py | sha256sum -c",
        'command -v strace >/dev/null',
        f'"${{run[@]}}" code/protected_eligibility.py code/anchor_grid_v1.json "$data/inputs/s07_rows.json" "$data/inputs/s07_pull_sums.txt" "$data/scenes" "$h5" - - {identity_sha} "$root/safe_keys.json"',
        'unset REGISTERED_ELIGIBILITY_SOURCE REGISTERED_COUNTS_SOURCE',
        'mkdir scratch',
        'track=(nice -n 19 strace -qq -yy -e trace=open,openat,openat2)',
        '"${track[@]}" -o allowed.trace "$python" -B code/decision_probe.py run "$root/safe_keys.json" "$root/scratch"',
        '"${track[@]}" -o protected.trace "$python" -B code/decision_probe.py run "$root/safe_keys.json" "$root/scratch" "$h5"',
        '"${run[@]}" code/decision_probe.py audit "$root" "$h5"',
    ])
    write(output, script)


if __name__ == '__main__':
    host, directory, output, *args = sys.argv[1:]
    if host == '243':
        prepare_243(Path(directory), Path(output))
    else:
        prepare_241(Path(directory), Path(output), args[0], *(Path(arg) for arg in args[1:]))
