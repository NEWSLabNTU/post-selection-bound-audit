"""CL602 step 0: is launch/make_payload_cl417.py (d7775971...) still the generator of the deployed arm files?  Runs it, with the arguments
that give the out_r2 run identities and directories, into a new folder, and compares every produced file with out_r2's byte for byte.
Writes only under OUT_ROOT (new); reads the bound inputs make_payload_cl417.py itself reads.  Sends nothing.

usage: python -I -B regen_check_cl602.py OUT_ROOT"""
import hashlib, os, subprocess, sys

C = 'D:/Codex/2026-10-23/task-5/cl417_exposure_retraining/'
GEN = C + 'launch/make_payload_cl417.py'
GEN_SHA = 'd7775971ce0aca338cf1967871f3cf506459abd143103f28e9bcc197f4fd485e'
PLACE = C + 'launch/placement_241_r2.json'
PLACE_SHA = '13bf6dc35fa23d776dc578ff9aaeaf8651de5c40666a4cde4750072e84c7b458'
OUT_R2 = C + 'launch/out_r2/241/00000000_04_00.0/'
ARMS = (('mx', 'mx_r2', 'v2', 'cl417-mx-s20261007-v2'), ('my', 'my_r2', 'v1', 'cl417-my-s20261007-v1'))
FILES = ('job_payload.json', 'job.json', 'formal_application.json', 'frozen_roots.json', 'start_241.sh', 'MADE.json')
sha = lambda b: hashlib.sha256(b).hexdigest()
out_root = sys.argv[1]
for p, h in ((GEN, GEN_SHA), (PLACE, PLACE_SHA)):
    with open(p, 'rb') as f:
        if sha(f.read()) != h:
            sys.exit('STOP: %s is not %s' % (p, h))
os.makedirs(out_root)
bad = 0
for arm, arm_dir, version, run_id in ARMS:
    argv = [sys.executable, '-B', GEN, '--arm', arm, '--host', '241', '--arm-dir', arm_dir, '--version', version, '--placement', PLACE,
            '--by-bus', '--bus', '00000000:04:00.0', '--out-root', out_root]
    r = subprocess.run(argv, stdin=subprocess.DEVNULL, capture_output=True, text=True)
    print('RUN %s rc=%d %s' % (run_id, r.returncode, ' '.join(argv[2:])))
    print('  stdout: ' + r.stdout.strip().replace('\n', '\n  stdout: '))
    if r.stderr.strip():
        print('  stderr: ' + r.stderr.strip()[-800:].replace('\n', '\n  stderr: '))
    for name in FILES:
        with open(os.path.join(out_root, '241', '00000000_04_00.0', run_id, name), 'rb') as f:
            got = f.read()
        with open(os.path.join(OUT_R2, run_id, name), 'rb') as f:
            want = f.read()
        same = got == want
        bad += not same
        print('FILE %s %s %s observed=%s expected=%s (out_r2)' % ('EQUAL' if same else 'DIFFERS', run_id, name, sha(got), sha(want)))
print('REGEN %s files_differing=%d' % ('BYTE-EQUAL' if bad == 0 else 'NOT EQUAL', bad))
sys.exit(0 if bad == 0 else 10)
