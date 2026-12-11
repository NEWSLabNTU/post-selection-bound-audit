"""CL739 supp 13 step 0: dispatch digest, receipt, C01-C08, the gate's line claims C06/C07/C14, and that the staged
attempt-2 tree equals the final2 tar members byte for byte.  Prints observed vs expected; exit 1 on any mismatch.
usage: python -I -B check_s13_inputs.py T5_ROOT"""
import hashlib
import os
import sys
import tarfile

sys.stdout.reconfigure(encoding='utf-8')
T5 = sys.argv[1]
D = os.path.join(T5, 'cl739_v1_3_and_stage0_dispatch')
A2 = os.path.join(D, 'v1_3_final2', 'attempt2')
bad = 0


def sha(p):
    return hashlib.sha256(open(p, 'rb').read()).hexdigest()


def check(name, obs, exp):
    global bad
    ok = obs == exp
    bad += not ok
    print('CHECK %s observed=%s expected=%s %s' % (name, obs, exp, 'PASS' if ok else 'FAIL'))


disp = os.path.join(T5, 'cl787_cl739_gate_supp12', 'PROMPT_CL739_r2_SUPPLEMENT_13_RECORD_R3.md')
check('dispatch_sha', sha(disp), '37172d01251ee48529919cece3f70962db4f5276f3a2e81b58ac8aa9dbf5e3ba')
rc = open(os.path.join(T5, 'cl787_cl739_gate_supp12', 'CLAIMS_PROMPT_CL739_r2_SUPPLEMENT_13_RECORD_R3.txt'),
          encoding='utf-8').read().strip().split('\n')
check('receipt_last_line', rc[-1].strip(), 'RESULT: PASS')
check('receipt_records_received_sha', any('37172d01251ee48529919cece3f70962db4f5276f3a2e81b58ac8aa9dbf5e3ba' in x
                                          for x in rc if x.startswith('draft sha256')), True)
claims = [x for x in open(disp, encoding='utf-8').read().split('```claims')[1].split('```')[0].strip().split('\n')]
check('n_claims', len(claims), 8)
for c in claims:
    cid, kind, path, val = [s.strip() for s in c.split('|')]
    p = os.path.join(T5, path.replace('T5\\', '').replace('\\', os.sep))
    check('%s_%s' % (cid, kind), sha(p), val)
GATE_LINES = [('C06', 'cl162/s07_watchdog.py', 65, 'published.wait(KILL_WAIT_S / 2)'),
              ('C07', 'cl162/run_planted.py', 285, 'os.replace(tmp, path)'),
              ('C14', 'cl162/run_planted.py', 462, 'section3_phase(a, dev, derived')]
for cid, rel, n, sub in GATE_LINES:
    line = open(os.path.join(A2, 'v1_3_final2', 'code', rel), encoding='utf-8').read().split('\n')[n - 1]
    check('gate_%s_%s:%d' % (cid, rel, n), sub in line, True)
tar = tarfile.open(os.path.join(A2, 'V1_3_PACKAGE_CL739_final2.tar'))
mem = [m for m in tar.getmembers() if m.isfile()]
check('tar_n_files', len(mem), 49)
diff = []
for m in mem:
    rel = m.name.split('/', 1)[1] if m.name.startswith('code/') else m.name
    p = os.path.join(A2, 'v1_3_final2', 'code', rel.replace('/', os.sep))
    if not os.path.isfile(p) or open(p, 'rb').read() != tar.extractfile(m).read():
        diff.append(m.name)
check('tree_equals_tar_members', diff, [])
print('first members:', [m.name for m in mem[:3]])
print('RESULT=%s' % ('PASS' if not bad else 'FAIL'))
sys.exit(1 if bad else 0)
