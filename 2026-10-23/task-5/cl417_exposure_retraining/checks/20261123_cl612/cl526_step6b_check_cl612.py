"""CL612 section 6 / question 3 (review records/review_01, packages F4): what CL526 added to the M_Y start script, and that the new M_Y
package does not carry it.  Prints, from the files themselves: package_my/SCRIPT_SHA256.json (watch4's pins); the SHA-256 of
package_my/start_241_my_cl526.sh (must equal watch4's M_Y pin) and of the registered out_r2 M_Y start script (the base of DIFF_start_my_to_cl526.diff
and of P2); the SHA-256 of the new M_Y start script (out_r3); and in each of the three, the number of lines naming CL526, the line
'=== 6b CL526' and the rebuild folder rebuild_cl526_01.  Read-only.

usage: python -I -B cl526_step6b_check_cl612.py"""
import hashlib, json, sys

C = 'D:/Codex/2026-10-23/task-5/cl417_exposure_retraining/'
PINS = C + 'package_my/SCRIPT_SHA256.json'
FILES = {'watch4 M_Y (CL526)': C + 'package_my/start_241_my_cl526.sh',
         'out_r2 M_Y (registered)': C + 'launch/out_r2/241/00000000_04_00.0/cl417-my-s20261007-v1/start_241.sh',
         'new M_Y (out_r3)': C + 'checks/20261123_cl612/packages/out_r3/241/00000000_04_00.0/cl417-my-s20261007-v3/start_241.sh'}
sha = lambda b: hashlib.sha256(b).hexdigest()
pins_raw = open(PINS, 'rb').read()
pins = json.loads(pins_raw)
print('PINS %s sha256 %s' % (PINS, sha(pins_raw)))
for k, v in sorted(pins.items()):
    print('  PIN %s %s' % (v, k))
want = pins['00000000_04_00.0/cl417-my-s20261007-v1/start_241.sh']
ok = True
for label, path in FILES.items():
    data = open(path, 'rb').read()
    text = data.decode('ascii')
    lines = text.split('\n')
    counts = dict((needle, sum(1 for ln in lines if needle in ln)) for needle in ('CL526', '=== 6b CL526', 'rebuild_cl526_01', 'cpu_probe'))
    print('FILE %s | %s | sha256 %s | lines %d | %s' % (label, path, sha(data), len(lines), json.dumps(counts, sort_keys=True)))
    if label.startswith('watch4'):
        ok &= sha(data) == want
        print('  CHECK watch4 M_Y pin | observed=%s | expected=%s | %s' % (sha(data), want, 'ok' if sha(data) == want else 'MISMATCH'))
    if label.startswith('new'):
        ok &= counts['=== 6b CL526'] == 0
        print('  CHECK new M_Y has no step 6b | observed=%d | expected=0 (CL612 question 3) | %s' % (counts['=== 6b CL526'], 'ok' if counts['=== 6b CL526'] == 0 else 'MISMATCH'))
print('CL526_STEP6B %s' % ('as stated' if ok else 'NOT as stated'))
sys.exit(0 if ok else 10)
