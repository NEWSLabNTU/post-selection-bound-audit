"""Build the CL999F formal-run scripts for 241 (dispatch DISPATCH_CL999F_APPLY_FORMAL_RUN.md 008e5ccf...).
Supersedes make_f_scripts.py (79817e3c): its pre-check read the config sidecar as config_ho7b_real.json.sha256, but the
sidecar staged on 241 in supplement 04 is W/inputs/config_ho7b_real.sha256 (supp04/launch/s4_22_p3_p4_241.sh line 13).
The comparison is unchanged; only the file name is corrected. The pre-check is written as f_00_precheck_a<N>_241_r2.sh;
the other three scripts come out byte-identical to version 01.

  f_00_precheck_241.sh   read only: clocks, disk, GPU, memory; driver digest 93d83f37 compared here (the driver only
                         records its own digest); the other 34 code files against the table embedded in r3; file
                         count 35; config digest 8f09ae6d (and its .sha256 file); private root and exit file absent;
                         private root not inside W/inputs; denied probe present and readable (read to /dev/null).
  f_01_start_a<N>_241.sh one attempt: exclusive mkdir of the private root and runtime/ (0700); TMPDIR/HOME to runtime/,
                         CUDA_VISIBLE_DEVICES empty, 4 threads; strace -f open trace into the private root; setsid,
                         standard streams /dev/null; the wrapper writes the driver's exit code to W/run_a<N>.exit.
  f_02_status_a<N>_241.sh read only: process present, exit file present, which of three names exist in the private root.
  f_03_end_a<N>_241.sh   read only: exit file, PUBLIC.json (three fields), seal_manifest.json digest and bytes, digest
                         list of every file in the private root, forbidden-fragment counts of the trace; if there is
                         no seal manifest and apply_error.txt exists, its class name and frame lines only.
usage: python -I -B tools/make_f_scripts.py N   (run from exec_glue/cl999f; N = attempt number)
"""
import hashlib
import importlib.util
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
GLUE = HERE.parent
PY = '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'
W = '/home/thsxw/cl999_ho7b_decision'
DRIVER_SHA = '93d83f37ad4eb96c58b7aec0b5d19d07d4bb752409f227bf207153aba1f76824'
CONFIG_SHA = '8f09ae6d8e7f386e3eb74b7938bbb006e60d2f6b9bde5800674a49bcfa7c83e6'
CONFIG = W + '/inputs/config_ho7b_real.json'
PROBE = W + '/inputs/denied_probe_cl999a.txt'


def sha(data):
    return hashlib.sha256(data).hexdigest()


def header(title):
    return ['set -u', 'umask 077', f'# CL999F {title}', "echo \"241 clock: $(date '+%F %T %z')\"",
            'nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv', 'free -g | head -2',
            'df -Pk /home | tail -1']


def inline_tool(path, args):
    data = path.read_bytes()
    return [f'echo "tool {path.name} sha256 {sha(data)}"', f"{PY} -I -B - {args} <<'PYTOOL'",
            data.decode('utf-8').rstrip('\n'), 'PYTOOL']


def main():
    n = int(sys.argv[1])
    spec = importlib.util.spec_from_file_location('apply_heldout_r3_build', GLUE / 'apply_heldout_r3.py')
    driver = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(driver)
    if sha((GLUE / 'apply_heldout_r3.py').read_bytes()) != DRIVER_SHA:
        raise SystemExit('local r3 differs from the bound digest')
    table = driver.expected_code()
    P, E = f'{W}/private_ho7b_a{n}', f'{W}/run_a{n}.exit'

    pre = header(f'f_00 pre-launch check for attempt a{n} (read only)')
    pre += [f'W={W}', 'bad=0', 'say() { echo "$1"; case "$1" in *MISMATCH*|*FAIL*) bad=1;; esac; }',
            f'd=$(sha256sum -- "$W/code_r3/apply_heldout_r3.py" | cut -d" " -f1); '
            f'if test "$d" = {DRIVER_SHA}; then say "driver $d MATCH"; else say "driver $d MISMATCH"; fi',
            'cd "$W/code_r3" || exit 4',
            "if sha256sum -c --quiet <<'CHECK'; then say \"34 code files MATCH\"; else say \"code files MISMATCH\"; fi"]
    pre += [f'{digest}  {rel}' for rel, digest in sorted(table.items())]
    pre += ['CHECK',
            'c=$(find . -type f | wc -l); if test "$c" -eq %d; then say "code root files $c MATCH"; '
            'else say "code root files $c MISMATCH"; fi' % (len(table) + 1),
            f'd=$(sha256sum -- "{CONFIG}" | cut -d" " -f1); '
            f'if test "$d" = {CONFIG_SHA}; then say "config $d MATCH"; else say "config $d MISMATCH"; fi',
            f'if test "$(cat {W}/inputs/config_ho7b_real.sha256)" = {CONFIG_SHA}; then say "config .sha256 file MATCH"; '
            'else say "config .sha256 file MISMATCH"; fi',
            f'if test ! -e "{P}"; then say "private root a{n} absent: PASS"; else say "private root a{n} exists: FAIL"; fi',
            f'case "{P}/" in "$W/inputs/"*) say "private root inside W/inputs: FAIL";; '
            '*) say "private root outside W/inputs: PASS";; esac',
            f'if test ! -e "{E}"; then say "exit file absent: PASS"; else say "exit file exists: FAIL"; fi',
            f'if test -f "{PROBE}" && cat -- "{PROBE}" > /dev/null; then say "denied probe present and readable: PASS"; '
            'else say "denied probe: FAIL"; fi',
            'if command -v strace >/dev/null; then say "strace present: PASS"; else say "strace: FAIL"; fi',
            f'if test -x {PY}; then say "python present: PASS"; else say "python: FAIL"; fi',
            'if test $bad -eq 0; then echo "PRECHECK PASS"; else echo "PRECHECK FAIL"; fi']

    start = header(f'f_01 start attempt a{n}: apply_heldout_r3.py on the real configuration, CPU only, background')
    start = ['set -eu'] + start[1:]
    start += [f'test ! -e "{P}"', f'test ! -e "{E}"', 'command -v strace >/dev/null',
              f'test "$(sha256sum -- {W}/code_r3/apply_heldout_r3.py | cut -d" " -f1)" = {DRIVER_SHA}',
              f'test "$(sha256sum -- {CONFIG} | cut -d" " -f1)" = {CONFIG_SHA}',
              f'mkdir -m 0700 "{P}"', f'mkdir -m 0700 "{P}/runtime"',
              'export OMP_NUM_THREADS=4 MKL_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4',
              f'export TMPDIR="{P}/runtime" HOME="{P}/runtime" CUDA_VISIBLE_DEVICES=""',
              "echo \"start (241 clock): $(date '+%F %T %z')\"",
              "nohup setsid nice -n 19 ionice -c2 -n7 bash -c '",
              '    p="$1"; e="$2"; ulimit -c 0',
              f'    strace -f -qq -yy -e trace=open,openat,openat2 -o "$p/read.trace" \\',
              f'        {PY} -I -B {W}/code_r3/apply_heldout_r3.py {CONFIG} {CONFIG_SHA} "$p" </dev/null >/dev/null 2>&1',
              '    rc=$?',
              '    printf "%s\\n" "$rc" > "$e"',
              f"' _ \"{P}\" \"{E}\" </dev/null >/dev/null 2>&1 &",
              'echo "wrapper pid $!"', 'sleep 3',
              'pgrep -f "apply_heldout_r3.py" -a | head -4 || true',
              f'ls -la "{P}" | awk \'NR>1{{print $1, $5, $9}}\'']

    status = header(f'f_02 status of attempt a{n} (read only)')
    status += ['pgrep -f "apply_heldout_r3.py" -a | head -4 || echo "no apply_heldout_r3.py process"',
               f'if test -f "{E}"; then echo "exit file present, mtime $(stat -c %y "{E}")"; else echo "exit file absent"; fi',
               f'for f in seal_manifest.json PUBLIC.json apply_error.txt; do if test -e "{P}/$f"; then echo "$f: present"; '
               'else echo "$f: absent"; fi; done']

    end = header(f'f_03 end read of attempt a{n} (read only)')
    end += [f'test -f "{E}" || {{ echo "no exit file: not finished"; exit 4; }}',
            'pgrep -f "apply_heldout_r3.py" -a | head -4 || echo "no apply_heldout_r3.py process"',
            f'echo "exit file content: $(cat "{E}")"', f'echo "exit file mtime (end): $(stat -c %y "{E}")"',
            f'echo "private root mtime: $(stat -c %y "{P}")"',
            f'for f in seal_manifest.json PUBLIC.json apply_error.txt; do if test -e "{P}/$f"; then echo "$f: present"; '
            'else echo "$f: absent"; fi; done',
            f'if test -f "{P}/PUBLIC.json"; then echo "PUBLIC.json: $(cat "{P}/PUBLIC.json")"; fi',
            f'if test -f "{P}/seal_manifest.json"; then',
            f'  echo "seal_manifest.json sha256 $(sha256sum -- "{P}/seal_manifest.json" | cut -d" " -f1) bytes '
            f'$(stat -c %s "{P}/seal_manifest.json")"',
            f'  echo "== digest list of the private root (relative names)"',
            f'  (cd "{P}" && find . -type f | LC_ALL=C sort | while read -r f; do '
            'printf "%s %s %s\\n" "$(sha256sum -- "$f" | cut -d" " -f1)" "$(stat -c %s "$f")" "$f"; done)',
            'fi',
            'echo "== forbidden fragments in the open trace (counts only)"']
    end += inline_tool(HERE / 'tools/trace_tokens_01.py', f'"{P}/read.trace"')
    end += [f'if test ! -e "{P}/seal_manifest.json" && test -f "{P}/apply_error.txt"; then',
            '  echo "== apply_error.txt: class and frame lines only"']
    end += inline_tool(HERE / 'tools/error_frames_01.py', f'"{P}/apply_error.txt"')
    end += ['fi']

    out = HERE / 'launch'
    out.mkdir(exist_ok=True)
    for name, lines in ((f'f_00_precheck_a{n}_241_r2.sh', pre), (f'f_01_start_a{n}_241.sh', start),
                        (f'f_02_status_a{n}_241.sh', status), (f'f_03_end_a{n}_241.sh', end)):
        data = ('\n'.join(lines) + '\n').encode('utf-8')
        path = out / name
        if path.exists() and path.read_bytes() != data:
            raise SystemExit(f'{name} exists with other bytes; write a new name instead')
        path.write_bytes(data)
        print(sha(data), name)


if __name__ == '__main__':
    main()
