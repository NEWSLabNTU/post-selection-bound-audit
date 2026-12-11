"""Build the CL999A supplement 01 scripts for 241 (version 02 of make_launch.py, which is kept with its scripts).

Writes launch/r2_a_stage_241.sh, r2_b_controls_241.sh, r2_c_precheck_241.sh, r2_d_start_241.sh, r2_e_status_241.sh,
r2_f_check_241.sh.  Order: stage; loader controls (background); pre-start checks; the run only after the controls pass.
All writes on 241 are under /home/thsxw/cl999_glue_rehearsal/r2 (r1 is only read by the P1 v2 rerun on its trace).
usage: python -I -B tools/make_launch_02.py   (run from exec_glue; deterministic output)
"""
import base64
import hashlib
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
T5 = HERE.parents[1]
EXEC2 = T5 / 'cl965_heldout7b_apply_entry/exec2'
APPROVAL = T5 / 'cl997_heldout7b_approval_package'
BASE = '/home/thsxw/cl999_glue_rehearsal'
RUN = BASE + '/r2'
R1 = BASE + '/r1'
PY = '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'
S1 = '/home/thsxw/cl131/cl965_apply_entry/stage1_r2_retry/code'
FIT = '/home/thsxw/cl131/cl965_apply_entry/cl449_v5_frozen'
OLD_PRIVATE = '/home/thsxw/cl131/cl965_apply_entry/stage1_r2_retry/private'
OUT = HERE / 'launch'
THREADS = 'export OMP_NUM_THREADS=4 MKL_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4 CUDA_VISIBLE_DEVICES=""'


def sha(data):
    return hashlib.sha256(data).hexdigest()


def payload(local, remote):
    data = local.read_bytes()
    return [f"base64 -d > '{remote}' <<'PAYLOAD'", base64.b64encode(data).decode('ascii'), 'PAYLOAD',
            f"printf '%s  %s\\n' {sha(data)} '{remote}' | sha256sum -c"]


def header(title):
    return ['set -eu', 'umask 077', f'# CL999A supplement 01 {title}',
            'nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv', 'free -g | head -2']


def main():
    spec = importlib.util.spec_from_file_location('apply_heldout_r2_build', HERE / 'apply_heldout_r2.py')
    driver = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(driver)
    table = driver.expected_code()
    if sha((HERE / 'load_heldout.py').read_bytes()) != driver.CL999A_LOADER['load_heldout.py']:
        raise SystemExit('load_heldout.py differs from the digest embedded in apply_heldout_r2.py')
    for key, name in (('draft', 'APPROVAL_RECORD_7B_DRAFT_v3.md'), ('signed', 'APPROVAL_RECORD_7B_SIGNED.md')):
        if sha((APPROVAL / name).read_bytes()) != driver.APPROVAL_SHA256[key]:
            raise SystemExit(f'{name} differs from the signed digest')
    OUT.mkdir(exist_ok=True)

    stage = header('r2 stage: code, inputs, P0 (writes only under ' + RUN + ')')
    stage += [
        'df -Pk /home | tail -1',
        # Margin: r1 used ~100 MB (package ~80 MB, trace 16 MB); refuse below 10 GB free (100x).
        'avail=$(df -Pk /home | tail -1 | awk \'{print $4}\'); test "$avail" -gt 10485760',
        f'test -d {R1}', f'test ! -e {RUN}', f'mkdir {RUN}', f'cd {RUN}',
        'mkdir code code/cl449 code/cl131 code/cl162 input input/approval private private/runtime tools checks',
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
    stage += payload(HERE / 'apply_heldout_r2.py', 'code/apply_heldout_r2.py')
    stage += payload(HERE / 'load_heldout.py', 'code/load_heldout.py')
    stage += payload(EXEC2 / 'anchor_keys_v1.py', 'code/anchor_keys_v1.py')
    stage += payload(EXEC2 / 'coverage_v1.py', 'code/coverage_v1.py')
    for name in ('APPROVAL_RECORD_7B_DRAFT_v3.md', 'APPROVAL_RECORD_7B_SIGNED.md'):
        stage += payload(APPROVAL / name, f'input/approval/{name}')
    for name in ('prep_rehearsal_inputs_02.py', 'acceptance_checks_02.py', 'loader_controls.py', 'compare_packages.py',
                 'compare_packages_02.py'):
        stage += payload(HERE / 'tools' / name, f'tools/{name}')
    stage.append("sha256sum -c <<'CHECK'")
    stage += [f'{digest}  code/{rel}' for rel, digest in sorted(table.items())]
    stage.append('CHECK')
    stage += [
        'echo "code files: $(find code -type f | wc -l) (expected %d)"' % (len(table) + 1),
        "printf 'CL999A synthetic denied probe, outside every declared input\\n' > denied_probe.txt",
        THREADS,
        f'nice -n 19 {PY} -I -B tools/prep_rehearsal_inputs_02.py {RUN}',
        # the three r1 stand-ins are rebuilt the same way; they must be byte-identical to r1
        f'for f in safe_keys.json protected_receipt.json exposure.json; do cmp -- {R1}/input/$f input/$f && echo "same as r1: $f"; done',
        f'nice -n 19 {PY} -I -B tools/acceptance_checks_02.py p0 {RUN}',
        'date -u +%Y-%m-%dT%H:%M:%SZ > STAGED_UTC', 'cat STAGED_UTC',
    ]

    controls = header('r2 loader controls (ruling 1), CPU only, background; output under ' + RUN + '/checks')
    controls += [
        f'cd {RUN}', 'test -f STAGED_UTC', 'test ! -e checks/LOADER_CONTROLS_START_UTC',
        'date -u +%Y-%m-%dT%H:%M:%SZ > checks/LOADER_CONTROLS_START_UTC', THREADS,
        f'export TMPDIR="{RUN}/private/runtime" HOME="{RUN}/private/runtime"',
        "nohup setsid nice -n 19 ionice -c2 -n7 bash -c '",
        '    run="$1"; cd "$run"; ulimit -c 0',
        f'    {PY} -I -B "$run/tools/loader_controls.py" "$run" </dev/null >"$run/checks/loader_controls.txt" 2>&1',
        '    rc=$?',
        '    date -u "+%Y-%m-%dT%H:%M:%SZ" > "$run/checks/LOADER_CONTROLS_END_UTC"',
        '    printf "%s\\n" "$rc" > "$run/checks/LOADER_CONTROLS_RC"',
        f"' _ {RUN} </dev/null >/dev/null 2>&1 &",
        'sleep 2', 'cat checks/LOADER_CONTROLS_START_UTC', 'pgrep -f "loader_controls.py" -a | head -3 || true',
    ]

    start = header('r2 start: one apply_heldout_r2.py run (held-out loader on dev inputs) under strace, CPU only, background')
    start += [
        f'cd {RUN}', 'test -f STAGED_UTC', 'test ! -e START_UTC', 'command -v strace >/dev/null',
        'test -z "$(ls -A private | grep -v ^runtime$)"',
        'date -u +%Y-%m-%dT%H:%M:%SZ > START_UTC',
        'export OMP_NUM_THREADS=4 MKL_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4',
        f'export TMPDIR="{RUN}/private/runtime" HOME="{RUN}/private/runtime" CUDA_VISIBLE_DEVICES=""',
        "nohup setsid nice -n 19 ionice -c2 -n7 bash -c '",
        '    run="$1"; cd "$run"; ulimit -c 0',
        f'    py={PY}',
        '    sha=$(cat input/config_loader.sha256)',
        '    strace -f -qq -yy -e trace=open,openat,openat2 -o "$run/private/read.trace" \\',
        '        "$py" -I -B "$run/code/apply_heldout_r2.py" "$run/input/config_loader.json" "$sha" "$run/private" </dev/null >/dev/null 2>&1',
        '    rc=$?',
        '    date -u "+%Y-%m-%dT%H:%M:%SZ" > "$run/END_UTC"',
        '    printf "%s\\n" "$rc" > "$run/RC"',
        '    if test "$rc" -eq 0; then printf "1\\n" > "$run/PASS"; else printf "0\\n" > "$run/PASS"; fi',
        '    test -f "$run/private/PUBLIC.json" && cp -- "$run/private/PUBLIC.json" "$run/PUBLIC.json"',
        f"' _ {RUN} </dev/null >/dev/null 2>&1 &",
        'sleep 2', 'cat START_UTC', 'pgrep -f "apply_heldout_r2.py" -a | head -3 || true',
    ]

    status = header('r2 status (read-only)')
    status += [f'cd {RUN}',
               'for f in STAGED_UTC START_UTC END_UTC RC PASS checks/LOADER_CONTROLS_START_UTC checks/LOADER_CONTROLS_END_UTC '
               'checks/LOADER_CONTROLS_RC; do printf "%s: " "$f"; cat "$f" 2>/dev/null || echo -; done',
               'cat PUBLIC.json 2>/dev/null; echo',
               'pgrep -f "apply_heldout_r2.py|loader_controls.py" -a | head -6 || true',
               'ls -la private', 'test -f private/apply_error.txt && tail -30 private/apply_error.txt || true',
               'test -f checks/loader_controls.txt && cat checks/loader_controls.txt || true']

    precheck = header('r2 pre-start checks: P8 (real mode refused at the configuration stage), stream refusal, P1 v2 on the '
                      'saved r1 trace; writes only under ' + RUN + '/checks')
    precheck += [f'cd {RUN}', 'test -f STAGED_UTC', 'test ! -e START_UTC', 'command -v strace >/dev/null', THREADS]
    for name in ('p8', 'stream'):
        precheck.append(f'nice -n 19 {PY} -I -B tools/acceptance_checks_02.py {name} {RUN} || echo "exit $?"')
    precheck += ['echo "== P1 v2 rerun on the saved r1 trace (reads r1 only)"',
                 f'nice -n 19 {PY} -I -B tools/acceptance_checks_02.py p1v2 {R1} || echo "exit $?"']

    check = header('r2 checks P1 v2, P2-P5 and the field comparison after the run; writes only under ' + RUN + '/checks')
    check += [f'cd {RUN}', 'test -f RC', 'test -f checks/LOADER_CONTROLS_RC', THREADS]
    for name in ('p1v2', 'p2', 'p3', 'p4', 'p5', 'cmpneg'):
        check.append(f'nice -n 19 {PY} -I -B tools/acceptance_checks_02.py {name} {RUN} || echo "exit $?"')
    check += [
        'echo "== field comparison: CL965 retry package vs r2"',
        f'nice -n 19 {PY} -I -B tools/compare_packages_02.py {OLD_PRIVATE} {RUN}/private || echo "exit $?"',
        'echo "== field comparison: r1 vs r2"',
        f'nice -n 19 {PY} -I -B tools/compare_packages_02.py {R1}/private {RUN}/private || echo "exit $?"',
        'sha256sum private/seal_manifest.json private/PUBLIC.json private/driver_evidence.json private/package.json '
        'checks/loader_controls.txt',
    ]

    for name, lines in (('r2_a_stage_241.sh', stage), ('r2_b_controls_241.sh', controls),
                        ('r2_c_precheck_241.sh', precheck), ('r2_d_start_241.sh', start),
                        ('r2_e_status_241.sh', status), ('r2_f_check_241.sh', check)):
        data = ('\n'.join(lines) + '\n').encode('ascii')
        path = OUT / name
        if path.exists() and path.read_bytes() != data:
            raise SystemExit(f'{name} exists with other bytes; write a new name instead')
        path.write_bytes(data)
        print(sha(data), name)


if __name__ == '__main__':
    main()
