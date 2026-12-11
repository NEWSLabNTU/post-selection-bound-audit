"""Build launch/s4_21_stage_code_r3_241.sh and launch/s4_22_p3_p4_241.sh (CL999A supplement 04 sections 2-3).

s4_21: W/code_r3 from the r2 code sources on 241 (stage1_r2_retry/code, cl449_v5_frozen; the same cp lines as the r2
       stage script make_launch_02.py) plus, by payload, apply_heldout_r3.py, load_heldout.py and the two cl965 exec2
       files; every staged file checked with sha256sum -c against the table embedded in apply_heldout_r3.py
       (expected_code()), and the file count (table + driver). Then the real configuration and the denied-probe file
       into W/inputs, and the P3/P4 tools into W/probe_supp04/tools. No run.
s4_22: P3 (config stage only, private dir W/probe_supp04/p3) and the P4 input readings; CPU only.
usage: python -I -B tools/make_s4_21.py   (run from exec_glue/supp04)
"""
import base64
import hashlib
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
GLUE = HERE.parent
T5 = GLUE.parents[1]
EXEC2 = T5 / 'cl965_heldout7b_apply_entry/exec2'
PY = '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'
W = '/home/thsxw/cl999_ho7b_decision'
S1 = '/home/thsxw/cl131/cl965_apply_entry/stage1_r2_retry/code'
FIT = '/home/thsxw/cl131/cl965_apply_entry/cl449_v5_frozen'
THREADS = 'export OMP_NUM_THREADS=4 MKL_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4 CUDA_VISIBLE_DEVICES=""'


def sha(data):
    return hashlib.sha256(data).hexdigest()


def payload(local, remote):
    data = local.read_bytes()
    return [f"base64 -d > '{remote}' <<'PAYLOAD'", base64.b64encode(data).decode('ascii'), 'PAYLOAD',
            f"printf '%s  %s\\n' {sha(data)} '{remote}' | sha256sum -c"]


def header(title):
    return ['set -eu', 'umask 077', f'# CL999A supplement 04 {title}',
            'nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv', 'free -g | head -2',
            'df -Pk /home | tail -1',
            # margin: code ~200 KB, config 6 KB, P3 variants < 1 MB; refuse below 10 GB free
            'avail=$(df -Pk /home | tail -1 | awk \'{print $4}\'); test "$avail" -gt 10485760']


def main():
    spec = importlib.util.spec_from_file_location('apply_heldout_r3_build', GLUE / 'apply_heldout_r3.py')
    driver = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(driver)
    table = driver.expected_code()
    if sha((GLUE / 'load_heldout.py').read_bytes()) != driver.CL999A_LOADER['load_heldout.py']:
        raise SystemExit('load_heldout.py differs from the digest embedded in apply_heldout_r3.py')
    config = HERE / 'config/config_ho7b_real.json'
    config_sha = (HERE / 'config/config_ho7b_real.sha256').read_text(encoding='ascii').strip()
    if sha(config.read_bytes()) != config_sha:
        raise SystemExit('config digest file differs')
    C = W + '/code_r3'
    stage = header('s4_21: stage W/code_r3, the real configuration and the P3/P4 tools (no run)')
    stage += [
        f'test ! -e {C}', f'test ! -e {W}/inputs/config_ho7b_real.json', f'test ! -e {W}/inputs/denied_probe_cl999a.txt',
        f'test -d {W}/probe_supp04/tools', f'test ! -e {W}/probe_supp04/p3',
        f'mkdir -m 0700 {C} {C}/cl449 {C}/cl131 {C}/cl162', f'cd {C}',
        f'cp -- {S1}/actions.py {S1}/handoff.py {S1}/prejoin.py {S1}/first_round_refs.py {S1}/read_isolation_retry.py '
        f'{S1}/displacement.py {S1}/prelabel.py ./',
        f'cp -- {FIT}/cl449/__init__.py {FIT}/cl449/inputs.py cl449/',
        f'cp -- {FIT}/frozen/cl131/cl131/*.py cl131/',
        f'cp -- {FIT}/frozen/cl162v12/cl162/__init__.py {FIT}/frozen/cl162v12/cl162/core.py '
        f'{FIT}/frozen/cl162v12/cl162/features_v1.py cl162/',
        'cp -- ' + ' '.join(f'{FIT}/frozen/cl259/{n}.py' for n in
                            ('cl240_core', 'cl243_core', 'cl244_core', 'cl247_core', 'cl248_core', 'cl253_core', 'cl259_core'))
        + ' ./',
    ]
    stage += payload(GLUE / 'apply_heldout_r3.py', f'{C}/apply_heldout_r3.py')
    stage += payload(GLUE / 'load_heldout.py', f'{C}/load_heldout.py')
    stage += payload(EXEC2 / 'anchor_keys_v1.py', f'{C}/anchor_keys_v1.py')
    stage += payload(EXEC2 / 'coverage_v1.py', f'{C}/coverage_v1.py')
    stage.append("sha256sum -c <<'CHECK'")
    stage += [f'{digest}  {rel}' for rel, digest in sorted(table.items())]
    stage.append('CHECK')
    stage += ['n=$(find . -type f | wc -l); echo "code files: $n (expected %d = %d bound + driver)"; test "$n" -eq %d'
              % (len(table) + 1, len(table), len(table) + 1),
              'find . -type d | sort', 'ls -la . | awk \'NR>1{print $1, $5, $9}\'']
    stage += payload(config, f'{W}/inputs/config_ho7b_real.json')
    stage += [f'chmod 0400 {W}/inputs/config_ho7b_real.json',
              f"printf '%s\\n' {config_sha} > {W}/inputs/config_ho7b_real.sha256",
              f"printf 'CL999A denied probe for the real run, outside every declared input\\n' > {W}/inputs/denied_probe_cl999a.txt"]
    for name in ('p3_config_stage_01.py', 'p4_inputs_01.py'):
        stage += payload(HERE / 'tools' / name, f'{W}/probe_supp04/tools/{name}')
    stage += ['date -u +%Y-%m-%dT%H:%M:%SZ > ' + W + '/probe_supp04/STAGED_UTC', 'cat ' + W + '/probe_supp04/STAGED_UTC']

    run = header('s4_22: P3 config stage (private dir W/probe_supp04/p3) and P4 input readings, CPU only')
    run += [f'cd {W}/probe_supp04', 'test -f STAGED_UTC', 'test ! -e p3', THREADS,
            f'export TMPDIR="{W}/probe_supp04" HOME="{W}/probe_supp04"',
            f'sha=$(cat {W}/inputs/config_ho7b_real.sha256)',
            'echo "== P3"',
            f'nice -n 19 {PY} -I -B tools/p3_config_stage_01.py {C} {W}/inputs/config_ho7b_real.json "$sha" '
            f'{W}/probe_supp04/p3 || echo "exit $?"',
            'echo "== P4 input readings"',
            f'nice -n 19 {PY} -I -B tools/p4_inputs_01.py {C} {W}/inputs/config_ho7b_real.json "$sha" || echo "exit $?"',
            'echo "== code root unchanged"', f'cd {C}', "sha256sum -c --quiet <<'CHECK' && echo 'code root unchanged: OK'"]
    run += [f'{digest}  {rel}' for rel, digest in sorted(table.items())]
    run += [f'{sha((GLUE / "apply_heldout_r3.py").read_bytes())}  apply_heldout_r3.py', 'CHECK',
            f'ls -la {W}/probe_supp04 {W}/probe_supp04/p3 | awk \'{{print $1, $5, $9}}\'']

    for name, lines in (('s4_21_stage_code_r3_241.sh', stage), ('s4_22_p3_p4_241.sh', run)):
        data = ('\n'.join(lines) + '\n').encode('ascii')
        out = HERE / 'launch' / name
        if out.exists() and out.read_bytes() != data:
            raise SystemExit(f'{name} exists with other bytes; write a new name instead')
        out.write_bytes(data)
        print(sha(data), name)
    print('code table entries', len(table), 'config', config_sha)


if __name__ == '__main__':
    main()
