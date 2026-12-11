"""CL602 follow-up to check_start_diff_cl602.py (records/start_diff_01: UNEXPECTED 2, at shell line 181 of each arm).  That check stays as it
ran.  r2 supersedes explain_start_line181_cl602.py, which stays: r1 read FILE line 181, but check_start_diff counts SHELL lines (the file
without its embedded base64 blocks), so r1 compared two identical base64 lines and its 'NOT_EXPLAINED 0' says nothing (records/
start_line181_01, kept as the diagnostic).  r2 finds the line by its content instead: the one line starting 'nohup setsid env -u
ATEN_CPU_CAPABILITY' (it must be exactly one in each file), prints it in full with its file line number, the tokens that differ, and whether
every differing token is the SHA-256 of a config file the line passes (the arm's job_payload.json / job.json against the replay's).  Read-only.

usage: python -I -B explain_start_line181_cl602_r2.py"""
import hashlib, shlex, sys

T = 'D:/Codex/2026-10-23/task-5/cl417_exposure_retraining/'
G2 = T + 'checks/20261123_cl602/records/replay_cfg_01/out/241/00000000_04_00.0/'
ARMS = {'mx': (T + 'launch/out_r2/241/00000000_04_00.0/cl417-mx-s20261007-v2/', G2 + 'cl417-mx-s20261007-rp1/'),
        'my': (T + 'launch/out_r2/241/00000000_04_00.0/cl417-my-s20261007-v1/', G2 + 'cl417-my-s20261007-rp1/')}
PREFIX = 'nohup setsid env -u ATEN_CPU_CAPABILITY'
sha = lambda p: hashlib.sha256(open(p, 'rb').read()).hexdigest()
bad = 0
for arm, (adir, rdir) in ARMS.items():
    found = {}
    for side, d in (('arm', adir), ('replay', rdir)):
        lines = open(d + 'start_241.sh', 'rb').read().decode('ascii').split('\n')
        hits = [(i + 1, ln) for i, ln in enumerate(lines) if ln.startswith(PREFIX)]
        print('ARM %s %s: %d line(s) starting %r at file lines %s' % (arm, side, len(hits), PREFIX, [n for n, _ in hits]))
        found[side] = hits
    if len(found['arm']) != 1 or len(found['replay']) != 1:
        bad += 1
        continue
    x, y = found['arm'][0][1], found['replay'][0][1]
    print('  arm    %s' % x)
    print('  replay %s' % y)
    known = {(sha(adir + f), sha(rdir + f)): f for f in ('job_payload.json', 'job.json')}
    tx, ty = shlex.split(x, posix=False), shlex.split(y, posix=False)
    if len(tx) != len(ty):
        print('  token counts differ: %d / %d' % (len(tx), len(ty)))
        bad += 1
        continue
    diff = 0
    for i, (a, b) in enumerate(zip(tx, ty)):
        if a != b:
            diff += 1
            what = known.get((a, b))
            print('  token %d | arm %s | replay %s | %s' % (i, a, b, ('SHA-256 of %s (arm file / replay file)' % what) if what else 'NOT a config digest'))
            bad += what is None
    print('  differing tokens %d' % diff)
    bad += diff == 0  # the check flagged this line; finding no difference here would mean the wrong line again
print('NOT_EXPLAINED %d' % bad)
sys.exit(0 if bad == 0 else 10)
