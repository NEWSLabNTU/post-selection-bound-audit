"""r3 (supersedes r2: subprocess "bash" resolved to the Windows/WSL bash, rc 127; the bash executable is now argument 3; r2 superseded r1: Path.write_text has no newline argument before Python 3.10). Local test of tools/wrap_admission.py (own tool). Runs only stand-ins: NVML/nvidia-smi are replaced by stubs.

Checks: (1) the embedded admission Python compiles; (2) a WAIT verdict (stub exit 4) ends the gated call with rc 4 and the
launch body never runs; (3) an OK verdict (stub exit 0) runs the launch body; (4) the tool refuses a launch script that
contains its delimiter, and an admission file whose bytes differ.
Usage: test_wrap_admission_r3.py <admission_read_142.sh> <scratch_dir> <bash_executable>
"""
from pathlib import Path
import subprocess, sys

TOOL = Path(__file__).with_name('wrap_admission.py')
adm, scratch, BASH = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3]
scratch.mkdir(parents=True, exist_ok=False)
text = adm.read_text(encoding='utf-8')
results = []

def check(name, ok, detail=''):
    results.append((name, ok)); print(('PASS ' if ok else 'FAIL ') + name, detail, flush=True)

start = text.index("<<'CL807_SUPP01_A1'\n") + len("<<'CL807_SUPP01_A1'\n")
body = text[start:text.index('CL807_SUPP01_A1\n', start)]
try:
    compile(body, 'admission', 'exec'); check('admission python compiles', True)
except SyntaxError as e:
    check('admission python compiles', False, repr(e))

dummy = scratch / 'dummy_launch.sh'
dummy.write_bytes(b"#!/usr/bin/env bash\nset -eu\necho LAUNCHED_BODY\n")
gated = scratch / 'dummy_gated.sh'
r = subprocess.run([sys.executable, '-I', '-B', str(TOOL), 'launch', str(adm), str(dummy), str(gated)], capture_output=True, text=True)
check('gated launch written', r.returncode == 0, r.stdout.strip() + r.stderr.strip()[-300:])
g = gated.read_text(encoding='utf-8')
check('gated starts with the admission bytes', g.startswith(text))

for verdict, rc_expected, launched in ((4, 4, False), (0, 0, True)):
    stub = g.replace('/usr/bin/python3 -I -S -B -', "bash -c 'cat >/dev/null; echo A1_VERDICT STUB; exit %d'" % verdict, 1)
    stub = stub.replace('nvidia-smi -L\n', 'true\n', 1)
    p = scratch / ('stub_%d.sh' % verdict)
    with p.open('w', encoding='utf-8', newline='\n') as fh: fh.write(stub)
    out = subprocess.run([BASH, str(p)], capture_output=True, text=True)
    check('stub exit %d -> rc %d, launched=%s' % (verdict, rc_expected, launched),
          out.returncode == rc_expected and (('LAUNCHED_BODY' in out.stdout) == launched), 'rc=%s stdout=%r' % (out.returncode, out.stdout[-200:]))

bad = scratch / 'bad_launch.sh'
bad.write_bytes(b"#!/usr/bin/env bash\necho x\nCL807_SUPP01_LAUNCH_EOF\n")
r = subprocess.run([sys.executable, '-I', '-B', str(TOOL), 'launch', str(adm), str(bad), str(scratch / 'bad_out.sh')], capture_output=True, text=True)
check('refuses a launch containing the delimiter', r.returncode != 0 and not (scratch / 'bad_out.sh').exists(), r.stderr.strip()[-120:])
adm2 = scratch / 'admission_changed.sh'
with adm2.open('w', encoding='utf-8', newline='\n') as fh: fh.write(text.replace('MINIMUM = 30064771072', 'MINIMUM = 30064771071'))
r = subprocess.run([sys.executable, '-I', '-B', str(TOOL), 'launch', str(adm2), str(dummy), str(scratch / 'bad_out2.sh')], capture_output=True, text=True)
check('refuses changed admission bytes', r.returncode != 0 and not (scratch / 'bad_out2.sh').exists(), r.stderr.strip()[-120:])

n_ok = sum(ok for _, ok in results)
print('SUMMARY %d/%d' % (n_ok, len(results)))
sys.exit(0 if n_ok == len(results) else 1)
