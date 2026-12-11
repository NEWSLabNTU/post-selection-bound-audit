"""CL602 follow-up to check_start_diff_cl602.py (records/start_diff_01: UNEXPECTED 2, shell line 181 of each arm).  That check stays as it
ran.  This prints line 181 of the arm's and the replay's start_241.sh in full, the tokens that differ, and whether every differing token is
the SHA-256 of a config file the line passes (the arm's job_payload.json / job.json against the replay's generated ones).  Read-only.

usage: python -I -B explain_start_line181_cl602.py"""
import hashlib, shlex, sys

T = 'D:/Codex/2026-10-23/task-5/cl417_exposure_retraining/'
G2 = T + 'checks/20261123_cl602/records/replay_cfg_01/out/241/00000000_04_00.0/'
ARMS = {'mx': (T + 'launch/out_r2/241/00000000_04_00.0/cl417-mx-s20261007-v2/', G2 + 'cl417-mx-s20261007-rp1/'),
        'my': (T + 'launch/out_r2/241/00000000_04_00.0/cl417-my-s20261007-v1/', G2 + 'cl417-my-s20261007-rp1/')}
sha = lambda p: hashlib.sha256(open(p, 'rb').read()).hexdigest()
bad = 0
for arm, (adir, rdir) in ARMS.items():
    x = open(adir + 'start_241.sh', 'rb').read().decode('ascii').split('\n')[180]
    y = open(rdir + 'start_241.sh', 'rb').read().decode('ascii').split('\n')[180]
    print('ARM %s line 181' % arm)
    print('  arm    %s' % x)
    print('  replay %s' % y)
    known = {(sha(adir + f), sha(rdir + f)): f for f in ('job_payload.json', 'job.json')}
    tx, ty = shlex.split(x, posix=False), shlex.split(y, posix=False)
    if len(tx) != len(ty):
        print('  token counts differ: %d / %d' % (len(tx), len(ty)))
        bad += 1
        continue
    for i, (a, b) in enumerate(zip(tx, ty)):
        if a != b:
            what = known.get((a, b))
            print('  token %d | arm %s | replay %s | %s' % (i, a, b, ('SHA-256 of %s (arm file / replay file)' % what) if what else 'NOT a config digest'))
            bad += what is None
print('NOT_EXPLAINED %d' % bad)
sys.exit(0 if bad == 0 else 10)
