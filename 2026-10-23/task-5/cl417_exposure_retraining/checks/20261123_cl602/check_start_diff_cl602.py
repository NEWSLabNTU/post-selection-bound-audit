"""CL602 section 3 ("the difference list is produced by script and contains names and directories only"), for the start scripts, which
gen_replay_configs_cl602.py compared only as whole files.  For each arm: split the arm's start_241.sh (launch/out_r2, the pinned one) and
the replay's into shell lines and embedded files (base64 -d > "$DDIR/<name>" <<'B64_EOF' ... B64_EOF), then
  shell lines   pairwise: equal, or equal once the arm's names and directories are replaced by the replay's (class N), or the DEPLOY_WANT
                digest line of one of the four config files whose content differs only by those names (class D); anything else UNEXPECTED;
  embedded      the same names in the same order; each code file byte-identical; each of the four config files decodes to exactly the
                replay's generated file (whose leaf differences gen_replay_configs_cl602.py lists: names and directories only).
Read-only; prints every differing line.

usage: python -I -B check_start_diff_cl602.py"""
import base64, hashlib, sys

T = 'D:/Codex/2026-10-23/task-5/cl417_exposure_retraining/'
G2 = T + 'checks/20261123_cl602/records/replay_cfg_01/out/241/00000000_04_00.0/'
ARMS = {'mx': (T + 'launch/out_r2/241/00000000_04_00.0/cl417-mx-s20261007-v2/', G2 + 'cl417-mx-s20261007-rp1/',
               [('/home/thsxw/cl417_exposure/mx_r2/', '/home/thsxw/cl417_exposure/mx_rp1/'), ('cl417-mx-s20261007-v2', 'cl417-mx-s20261007-rp1')]),
        'my': (T + 'launch/out_r2/241/00000000_04_00.0/cl417-my-s20261007-v1/', G2 + 'cl417-my-s20261007-rp1/',
               [('/home/thsxw/cl417_exposure/my_r2/', '/home/thsxw/cl417_exposure/my_rp1/'), ('cl417-my-s20261007-v1', 'cl417-my-s20261007-rp1')])}
CONFIGS = ('frozen/formal_application.json', 'frozen/frozen_roots.json', 'job/job.json', 'job/job_payload.json')
GEN = {'frozen/formal_application.json': 'formal_application.json', 'frozen/frozen_roots.json': 'frozen_roots.json', 'job/job.json': 'job.json',
       'job/job_payload.json': 'job_payload.json'}
sha = lambda b: hashlib.sha256(b).hexdigest()


def split(path):
    shell, blobs, cur, name = [], [], None, None
    for line in open(path, 'rb').read().decode('ascii').split('\n'):
        if cur is not None:
            if line == 'B64_EOF':
                blobs.append((name, base64.b64decode(''.join(cur))))
                cur = None
            else:
                cur.append(line)
            continue
        if line.startswith('base64 -d > "$DDIR/') and line.endswith("\" <<'B64_EOF'"):
            name = line[len('base64 -d > "$DDIR/'):-len("\" <<'B64_EOF'")]
            cur = []
        shell.append(line)
    return shell, blobs


unexpected = 0
for arm, (adir, rdir, repl) in ARMS.items():
    a_shell, a_blobs = split(adir + 'start_241.sh')
    r_shell, r_blobs = split(rdir + 'start_241.sh')
    print('ARM %s arm_start sha256=%s replay_start sha256=%s shell_lines %d/%d embedded %d/%d' % (
        arm, sha(open(adir + 'start_241.sh', 'rb').read()), sha(open(rdir + 'start_241.sh', 'rb').read()), len(a_shell), len(r_shell),
        len(a_blobs), len(r_blobs)))
    if len(a_shell) != len(r_shell):
        print('  UNEXPECTED shell line counts differ')
        unexpected += 1
    counts = {'equal': 0, 'N': 0, 'D': 0}
    for i, (x, y) in enumerate(zip(a_shell, r_shell), 1):
        if x == y:
            counts['equal'] += 1
            continue
        z = x
        for old, new in repl:
            z = z.replace(old, new)
        if z == y:
            counts['N'] += 1
            print('  N shell %d | arm %s | replay %s' % (i, x[:160], y[:160]))
        elif any(x.endswith('  ' + c) and y.endswith('  ' + c) and len(x) == len(y) == 66 + len(c) for c in CONFIGS):
            counts['D'] += 1
            print('  D shell %d | arm %s | replay %s | digest of a config file in DEPLOY_WANT' % (i, x[:120], y[:120]))
        else:
            unexpected += 1
            print('  UNEXPECTED shell %d | arm %s | replay %s' % (i, x[:200], y[:200]))
    print('  shell: %s' % counts)
    if [n for n, _ in a_blobs] != [n for n, _ in r_blobs]:
        print('  UNEXPECTED embedded names differ')
        unexpected += 1
    for (n, a), (_, r) in zip(a_blobs, r_blobs):
        if n in CONFIGS:
            gen = open(rdir + GEN[n], 'rb').read()
            ok = r == gen
            print('  EMBEDDED %s config: replay blob = generated %s (%s) %s' % (n, GEN[n], sha(gen)[:16], 'yes' if ok else 'NO'))
            unexpected += not ok
        else:
            ok = a == r
            print('  EMBEDDED %s code: byte-identical %s sha256=%s' % (n, 'yes' if ok else 'NO', sha(r)))
            unexpected += not ok
print('UNEXPECTED %d' % unexpected)
sys.exit(0 if unexpected == 0 else 10)
