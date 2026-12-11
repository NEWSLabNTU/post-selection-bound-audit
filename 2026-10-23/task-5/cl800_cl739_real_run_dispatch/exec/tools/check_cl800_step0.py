"""CL800 step 0 (own check): dispatch digest, its CLAIMS receipt, every claim C01-C23, and the cross-bindings the run
relies on (unlock keys vs the bound files, the package copies, the signature record, the final2 tar members vs C11,
the annex r6 line claims the monitoring rule uses).  Prints observed vs expected; exit 1 on any mismatch.
Reads no label array and no gain file (the CL231 reference files are only hashed, in step 1's comparer).
usage: python -I -B check_cl800_step0.py T5_ROOT"""
import hashlib
import json
import os
import sys
import tarfile

sys.stdout.reconfigure(encoding='utf-8')
T5 = sys.argv[1]
DD = os.path.join(T5, 'cl800_cl739_real_run_dispatch')
A2 = os.path.join(T5, 'cl739_v1_3_and_stage0_dispatch', 'v1_3_final2', 'attempt2')
DISPATCH_SHA = '3428ad0d7f126164df68eff4739f80cd349966e7344759fb0410a74e74066951'
bad = 0


def sha(p):
    return hashlib.sha256(open(p, 'rb').read()).hexdigest()


def tp(path):
    return os.path.join(T5, path.replace('T5\\', '', 1).replace('\\', os.sep))


def check(name, obs, exp):
    global bad
    ok = obs == exp
    bad += not ok
    print('CHECK %s observed=%s expected=%s %s' % (name, obs, exp, 'PASS' if ok else 'FAIL'))


disp = os.path.join(DD, 'PROMPT_CL800_CL739_REAL_RUN_r2.md')
check('dispatch_sha', sha(disp), DISPATCH_SHA)
rc = open(os.path.join(DD, 'CLAIMS_PROMPT_CL800_CL739_REAL_RUN_r2.txt'), encoding='utf-8').read().strip().split('\n')
check('receipt_last_line', rc[-1].strip(), 'RESULT: PASS')
check('receipt_draft_sha', [x.split()[-1] for x in rc if x.startswith('draft sha256 after fill')], [DISPATCH_SHA])
check('receipt_flags_line', [x.strip() for x in rc if x.startswith('flags:')], ['flags: 0'])
check('receipt_all_claims_MATCH', sum(1 for x in rc if x.startswith('C') and x.rstrip().endswith('| MATCH')), 22)

claims = {}
for c in open(disp, encoding='utf-8').read().split('```claims')[1].split('```')[0].strip().split('\n'):
    parts = [s.strip() for s in c.split('|')]
    claims[parts[0]] = parts
check('n_claims', len(claims), 22)
for cid, parts in claims.items():
    kind, path = parts[1], parts[2]
    if kind in ('sha', 'exec'):
        check('%s_%s' % (cid, kind), sha(tp(path)), parts[3])
    elif kind == 'line':
        n, sub = int(parts[3]), parts[4].split('contains', 1)[1].strip().strip('"')
        line = open(tp(path), encoding='utf-8').read().split('\n')[n - 1]
        check('%s_line%d_contains' % (cid, n), sub in line, True)
    else:
        check('%s_kind' % cid, kind, 'sha|exec|line')

# ---- the unlock against the files it binds
u = json.load(open(tp(claims['C12'][2]), encoding='utf-8'))
check('unlock_format', u.get('format'), 'cl739-planted-derivation-unlock-v1')
check('unlock_accept_real_labels', u.get('accept_real_labels'), True)
check('unlock_addendum05', u.get('addendum05_sha256'), sha(tp(claims['C09'][2])))
check('unlock_freeze_record', u.get('freeze_record_v1_3_sha256'), sha(tp(claims['C05'][2])))
check('unlock_feasibility', u.get('feasibility_record_sha256'), sha(tp(claims['C13'][2])))
check('unlock_addendum07', u.get('addendum07_sha256'), sha(tp(claims['C03'][2])))
first = json.load(open(os.path.join(T5, 'cl231_policy_stage_real_run', 'REAL_LABEL_UNLOCK_v1.json'), encoding='utf-8'))
check('unlock_label_header_eq_CL231_unlock', u.get('label_header_sha256'), first['label_header_sha256'])
check('unlock_slice_headers_eq_CL231_unlock', u.get('slice_header_sha256'), first['slice_header_sha256'])

# ---- final2 package: 49 members equal C11, package copies equal the bound files
listed = {}
for ln in open(tp(claims['C11'][2]), encoding='utf-8'):
    h, name = ln.rstrip('\n').split('  ', 1)
    listed[name] = h
tar = tarfile.open(tp(claims['C10'][2]))
mem = {}
for m in tar.getmembers():
    if m.isfile():
        rel = m.name.split('/', 1)[1] if m.name.startswith('code/') else m.name
        mem[rel] = hashlib.sha256(tar.extractfile(m).read()).hexdigest()
check('tar_n_files', len(mem), 49)
check('tar_members_eq_C11', sorted(k for k in set(mem) | set(listed) if mem.get(k) != listed.get(k)), [])
check('pkg_addendum07_copy', mem.get('inputs/addendum07_bound.md'), u.get('addendum07_sha256'))
check('pkg_addendum05_copy', mem.get('inputs/POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_05.md'), u.get('addendum05_sha256'))
check('pkg_feasibility_copy', mem.get('inputs/FEASIBILITY_RECORD_MACHINE.md'), u.get('feasibility_record_sha256'))
src = tar.extractfile([m for m in tar.getmembers() if m.name.endswith('cl162/planted.py')][0]).read().decode('utf-8')
check('planted_ADDENDUM05_SHA256', "ADDENDUM05_SHA256 = '%s'" % u.get('addendum05_sha256') in src, True)
feas = open(tp(claims['C13'][2]), encoding='utf-8').read().splitlines()
check('feasibility_lines', [x for x in feas if x.startswith('CL739-FAMILY2 ')],
      ['CL739-FAMILY2 G_direct: 不可行', 'CL739-FAMILY2 P_del: 不可行'])

# ---- the signature record names the signed bytes; the push report names the commit
sig = open(tp(claims['C07'][2]), encoding='utf-8').read()
for cid in ('C03', 'C04', 'C05', 'C06', 'C10'):
    check('signature_names_%s' % cid, claims[cid][3] in sig, True)
push = open(tp(claims['C08'][2]), encoding='utf-8').read()
check('push_report_commit', '66077c9525e50321e56360f8f3ed1b820bbe6d12' in push, True)
for cid in ('C03', 'C04', 'C05', 'C06', 'C07'):
    check('push_report_names_%s' % cid, claims[cid][3] in push, True)
check('unlock_basis_names_commit_and_signature',
      ['66077c9525e50321e56360f8f3ed1b820bbe6d12' in u.get('basis', ''), claims['C07'][3] in u.get('basis', '')],
      [True, True])

# ---- the rehearsal config base and the stage-0 output
cfg = json.load(open(tp(claims['C21'][2]), encoding='utf-8'))
check('rehearsal_cfg_mode', cfg.get('mode'), 'rehearsal')
check('rehearsal_cfg_delta', cfg.get('delta'), '3.1852250056378315')
check('rehearsal_cfg_parallel', cfg.get('parallel'), 2)
s0 = json.load(open(tp(claims['C19'][2]), encoding='utf-8'))
check('stage0_draws_eq_cfg', s0.get('retention', {}).get('draws'), cfg.get('stage0_draws'))
check('stage0_retention_sha_eq_cfg', s0.get('retention_gate_sha256'), cfg.get('retention_gate_sha'))
l46 = open(tp(claims['C23'][2]), encoding='utf-8').read().splitlines()[45].split()
check('stage0_object_ids_sha_eq_ssh3259_line46', s0.get('object_ids_sha256'), l46[0])

# ---- annex r6 line claims the monitoring rule relies on (markers, watchdog command line)
annex = open(tp(claims['C06'][2]), encoding='utf-8').read()
for c in annex.split('```claims')[1].split('```')[0].strip().split('\n'):
    parts = [s.strip() for s in c.split('|')]
    if parts[1] == 'line':
        n, sub = int(parts[3]), parts[4].split('contains', 1)[1].strip().strip('"')
        line = open(tp(parts[2]), encoding='utf-8').read().split('\n')[n - 1]
        check('annex_%s_line%d_contains' % (parts[0], n), sub in line, True)
    else:
        check('annex_%s_sha' % parts[0], sha(tp(parts[2])), parts[3])
code = os.path.join(A2, 'v1_3_final2', 'code', 'cl162')
rp = open(os.path.join(code, 'run_planted.py'), encoding='utf-8').read()
check('watchdog_cmdline_form', "[sys.executable, '-I', '-B', S07_WATCHDOG, str(os.getpid()), final" in rp, True)
check('mark_prefix', "print('[cl739] %-40s %9.1f s  maxrss %d kB'" in rp, True)
print('RESULT=%s' % ('PASS' if not bad else 'FAIL'))
sys.exit(1 if bad else 0)
