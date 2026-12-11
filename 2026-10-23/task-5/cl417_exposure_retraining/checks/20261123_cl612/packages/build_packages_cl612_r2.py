"""r2 (supersedes build_packages_cl612.py, which stays with its record packages_01): one change, it calls make_payload_cl612_r2.py
(revision r3).  Read make_payload_cl612_r2.py for make_payload_cl612.py below.

CL612 section 3.3: generate the four run folders of the package with make_payload_cl612.py, each with the registered builder's own
arguments for 241 (placement_241_r2.json, bus 00000000:04:00.0, by bus), changed only in arm folder, version and, for the start checks,
--smoke --smoke-tag:
  v3      --entry revision --arm mx --arm-dir mx_r3 --version v3                       -> cl417-mx-s20261007-v3
  M_Y     --entry revision --arm my --arm-dir my_r3 --version v3                       -> cl417-my-s20261007-v3
  b2, b3  --entry rev11    --arm my --arm-dir my_r3 --version v3 --smoke --smoke-tag bN -> cl417-my-smokebN-s20261007-v3
Writes only under OUT_ROOT (new).  Prints each run's output.

usage: python -I -B build_packages_cl612.py OUT_ROOT REVISION_TRAIN_ENTRY_SHA256"""
import os, subprocess, sys

G = os.path.dirname(os.path.abspath(__file__))
C = 'D:/Codex/2026-10-23/task-5/cl417_exposure_retraining/'
PLACE = C + 'launch/placement_241_r2.json'
out_root, te_sha = sys.argv[1:3]
os.makedirs(out_root)
RUNS = (('revision', ['--arm', 'mx', '--arm-dir', 'mx_r3', '--version', 'v3']),
        ('revision', ['--arm', 'my', '--arm-dir', 'my_r3', '--version', 'v3']),
        ('rev11', ['--arm', 'my', '--arm-dir', 'my_r3', '--version', 'v3', '--smoke', '--smoke-tag', 'b2']),
        ('rev11', ['--arm', 'my', '--arm-dir', 'my_r3', '--version', 'v3', '--smoke', '--smoke-tag', 'b3']))
bad = 0
for entry, args in RUNS:
    argv = [sys.executable, '-I', '-B', os.path.join(G, 'make_payload_cl612_r2.py'), '--entry', entry]  # r2
    if entry == 'revision':
        argv += ['--train-entry-sha256', te_sha]
    argv += args + ['--host', '241', '--placement', PLACE, '--by-bus', '--bus', '00000000:04:00.0', '--out-root', out_root]
    r = subprocess.run(argv, stdin=subprocess.DEVNULL, capture_output=True, text=True)
    print('RUN rc=%d %s' % (r.returncode, ' '.join(argv[4:])))
    print('  ' + r.stdout.strip().replace('\n', '\n  '))
    if r.stderr.strip():
        print('  stderr: ' + r.stderr.strip()[-1500:].replace('\n', '\n  stderr: '))
    bad += r.returncode != 0
print('PACKAGES %s failures=%d' % ('BUILT' if bad == 0 else 'NOT BUILT', bad))
sys.exit(0 if bad == 0 else 10)
