"""CL800 check (local, before sending): decodes the base32 payload of remote/s800_step2_deploy_r2.sh exactly as the
heredoc delivers it and compares every tar member with its local source file (SHA-256); also runs the wrapper's DENY/RM
patterns over the whole script (via scan_deny's import of ssh_log.py).
usage: python -I -B verify_payload_step2.py T5_ROOT DRIVER_REAL_JSON SCRIPT"""
import base64
import hashlib
import importlib.util
import io
import os
import sys
import tarfile

sys.stdout.reconfigure(encoding='utf-8')
T5, cfgp, script = sys.argv[1:4]
A2 = os.path.join(T5, 'cl739_v1_3_and_stage0_dispatch', 'v1_3_final2', 'attempt2')
SRC = {'V1_3_PACKAGE_CL739_final2.tar': os.path.join(A2, 'V1_3_PACKAGE_CL739_final2.tar'),
       'UNLOCK_CL739_PLANTED_v1.json': os.path.join(T5, 'cl800_cl739_real_run_dispatch', 'UNLOCK_CL739_PLANTED_v1.json'),
       'FREEZE_RECORD_v1_3_r3.md': os.path.join(A2, 'FREEZE_RECORD_v1_3_r3.md'),
       'driver_real.json': cfgp,
       'V1_3_FINAL2_FILE_SHA.txt': os.path.join(A2, 'V1_3_FINAL2_FILE_SHA.txt')}
bad = 0


def check(name, obs, exp):
    global bad
    ok = obs == exp
    bad += not ok
    print('CHECK %s observed=%s expected=%s %s' % (name, obs, exp, 'PASS' if ok else 'FAIL'))


lines = open(script, encoding='utf-8').read().split('\n')
a = lines.index("base32 -d <<'B64EOF' | tar -x -C $D") + 1
b = lines.index('B64EOF', a)
data = base64.b32decode(''.join(lines[a:b]))
t = tarfile.open(fileobj=io.BytesIO(data))
got = {m.name: hashlib.sha256(t.extractfile(m).read()).hexdigest() for m in t.getmembers() if m.isfile()}
check('payload_members', sorted(got), sorted(SRC))
for n, p in SRC.items():
    check('payload %s' % n, got.get(n), hashlib.sha256(open(p, 'rb').read()).hexdigest())
spec = importlib.util.spec_from_file_location('ssh_log_patterns', os.path.join(T5, 'cl131_post_seed2_tools', 'phase_b', 'ssh_log.py'))
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
text = '\n'.join(lines)
check('wrapper_DENY_matches', [x.group(0) for x in m.DENY.finditer(text)], [])
check('wrapper_RM_matches', [x.group(0)[:40] for x in m.RM.finditer(text)], [])
print('RESULT=%s' % ('PASS' if not bad else 'FAIL'))
sys.exit(1 if bad else 0)
