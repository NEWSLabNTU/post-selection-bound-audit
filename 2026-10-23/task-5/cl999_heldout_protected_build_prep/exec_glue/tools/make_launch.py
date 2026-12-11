"""Build the CL999A 241 scripts (stage, start, status, check) from the local files. Deterministic output.

usage: python -I -B tools/make_launch.py   (run from exec_glue)
"""
import base64
import hashlib
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
T5 = HERE.parents[1]
EXEC2 = T5 / 'cl965_heldout7b_apply_entry/exec2'
BASE = '/home/thsxw/cl999_glue_rehearsal'
RUN = BASE + '/r1'
PY = '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'
S1 = '/home/thsxw/cl131/cl965_apply_entry/stage1_r2_retry/code'
FIT = '/home/thsxw/cl131/cl965_apply_entry/cl449_v5_frozen'
OLD_PRIVATE = '/home/thsxw/cl131/cl965_apply_entry/stage1_r2_retry/private'
OUT = HERE / 'launch'


def sha(data):
    return hashlib.sha256(data).hexdigest()


def payload(local, remote):
    data = local.read_bytes()
    return [f"base64 -d > '{remote}' <<'PAYLOAD'", base64.b64encode(data).decode('ascii'), 'PAYLOAD',
            f"printf '%s  %s\\n' {sha(data)} '{remote}' | sha256sum -c"]


def header(title):
    return ['set -eu', 'umask 077', f'# CL999A {title}', 'nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv',
            'free -g | head -2']


def main():
    spec = importlib.util.spec_from_file_location('apply_heldout_build', HERE / 'apply_heldout.py')
    driver = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(driver)
    table = driver.expected_code()
    OUT.mkdir(exist_ok=True)

    stage = header('stage: code, inputs, P0 (writes only under ' + BASE + ')')
    stage += [
        'df -Pk /home | tail -1',
        # Margin: the CL965 retry package was ~80 MB plus a 17 MB trace; refuse below 10 GB free (100x).
        'avail=$(df -Pk /home | tail -1 | awk \'{print $4}\'); test "$avail" -gt 10485760',
        f'test ! -e {RUN}', f'mkdir -p {BASE}', f'mkdir {RUN}', f'cd {RUN}',
        'mkdir code code/cl449 code/cl131 code/cl162 input private private/runtime tools checks',
        f'cp -- {S1}/actions.py {S1}/handoff.py {S1}/prejoin.py {S1}/first_round_refs.py {S1}/read_isolation_retry.py '
        f'{S1}/displacement.py {S1}/prelabel.py code/',
        f'cp -- {FIT}/cl449/__init__.py {FIT}/cl449/inputs.py code/cl449/',
        f'cp -- {FIT}/frozen/cl131/cl131/*.py code/cl131/',
        f'cp -- {FIT}/frozen/cl162v12/cl162/__init__.py {FIT}/frozen/cl162v12/cl162/core.py '
        f'{FIT}/frozen/cl162v12/cl162/features_v1.py code/cl162/',
        'cp -- ' + ' '.join(f'{FIT}/frozen/cl259/{n}.py' for n in
                            ('cl240_core', 'cl243_core', 'cl244_core', 'cl247_core', 'cl248_core', 'cl253_core', 'cl259_core'))
        + ' code/',
    ]
    stage += payload(HERE / 'apply_heldout.py', 'code/apply_heldout.py')
    stage += payload(EXEC2 / 'anchor_keys_v1.py', 'code/anchor_keys_v1.py')
    stage += payload(EXEC2 / 'coverage_v1.py', 'code/coverage_v1.py')
    for name in ('prep_rehearsal_inputs.py', 'acceptance_checks.py', 'compare_packages.py'):
        stage += payload(HERE / 'tools' / name, f'tools/{name}')
    stage.append("sha256sum -c <<'CHECK'")
    stage += [f'{digest}  code/{rel}' for rel, digest in sorted(table.items())]
    stage.append('CHECK')
    stage += [
        'echo "code files: $(find code -type f | wc -l) (expected %d)"' % (len(table) + 1),
        "printf 'CL999A synthetic denied probe, outside every declared input\\n' > denied_probe.txt",
        'export OMP_NUM_THREADS=4 MKL_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4 CUDA_VISIBLE_DEVICES=""',
        f'nice -n 19 {PY} -I -B tools/prep_rehearsal_inputs.py {RUN}',
        f'nice -n 19 {PY} -I -B tools/acceptance_checks.py p0 {RUN}',
        'date -u +%Y-%m-%dT%H:%M:%SZ > STAGED_UTC', 'cat STAGED_UTC',
    ]

    start = header('start: one apply_heldout.py run under strace, CPU only, background')
    start += [
        f'cd {RUN}', 'test -f STAGED_UTC', 'test ! -e START_UTC', 'command -v strace >/dev/null',
        'test -z "$(ls -A private | grep -v ^runtime$)"',
        'date -u +%Y-%m-%dT%H:%M:%SZ > START_UTC',
        'export OMP_NUM_THREADS=4 MKL_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4',
        f'export TMPDIR="{RUN}/private/runtime" HOME="{RUN}/private/runtime" CUDA_VISIBLE_DEVICES=""',
        "nohup setsid nice -n 19 ionice -c2 -n7 bash -c '",
        '    run="$1"; cd "$run"; ulimit -c 0',
        f'    py={PY}',
        '    sha=$(cat input/config.sha256)',
        '    strace -f -qq -yy -e trace=open,openat,openat2 -o "$run/private/read.trace" \\',
        '        "$py" -I -B "$run/code/apply_heldout.py" "$run/input/config.json" "$sha" "$run/private" </dev/null >/dev/null 2>&1',
        '    rc=$?',
        '    date -u "+%Y-%m-%dT%H:%M:%SZ" > "$run/END_UTC"',
        '    printf "%s\\n" "$rc" > "$run/RC"',
        '    if test "$rc" -eq 0; then printf "1\\n" > "$run/PASS"; else printf "0\\n" > "$run/PASS"; fi',
        '    test -f "$run/private/PUBLIC.json" && cp -- "$run/private/PUBLIC.json" "$run/PUBLIC.json"',
        f"' _ {RUN} </dev/null >/dev/null 2>&1 &",
        'sleep 2', 'cat START_UTC', 'pgrep -f "apply_heldout.py" -a | head -3 || true',
    ]

    status = header('status (read-only)')
    status += [f'cd {RUN}', 'for f in STAGED_UTC START_UTC END_UTC RC PASS; do printf "%s: " "$f"; cat "$f" 2>/dev/null || echo -; done',
               'cat PUBLIC.json 2>/dev/null; echo', 'pgrep -f "apply_heldout.py" -a | head -3 || true',
               'ls -la private', 'test -f private/apply_error.txt && tail -30 private/apply_error.txt || true']

    check = header('checks P1-P5 and the field comparison (writes only under ' + RUN + '/checks)')
    check += [f'cd {RUN}', 'test -f RC', 'export OMP_NUM_THREADS=4 MKL_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4 CUDA_VISIBLE_DEVICES=""']
    for name in ('p1', 'p2', 'p3', 'p4', 'p5'):
        check.append(f'nice -n 19 {PY} -I -B tools/acceptance_checks.py {name} {RUN} || echo "exit $?"')
    check += [f'nice -n 19 {PY} -I -B tools/compare_packages.py {OLD_PRIVATE} {RUN}/private || echo "exit $?"',
              'sha256sum private/seal_manifest.json private/PUBLIC.json private/driver_evidence.json private/package.json']

    for name, lines in (('a_stage_241.sh', stage), ('b_start_241.sh', start), ('c_status_241.sh', status),
                        ('d_check_241.sh', check)):
        data = ('\n'.join(lines) + '\n').encode('ascii')
        (OUT / name).write_bytes(data)
        print(sha(data), name)


if __name__ == '__main__':
    main()
