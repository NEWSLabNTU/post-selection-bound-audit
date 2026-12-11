"""Revision b of compare_241_r1.py (e4e3046f). Reason: run 01 reported FAIL for run_full_autobot_h5.py with
expected 'no local tools copy' - my script looked only in CL133 tools/, while CL133 keeps that file in
deploy/code/ (18,427 bytes). Change: the local-copy lookup falls back to deploy/code/ when tools/ has no copy.
No item removed, no expected value changed; rerun once on the same saved console output, no resend.
CL968 supplement 01 item 3: compare the 241 readings (ssh_log #5890, saved console copy) with CL133 records.
Reads only saved files; prints observed vs expected per item; exit 1 on any mismatch.
usage: python -I -B compare_241_r1.py <r1_241_console.txt> <cl133 dir> <out file (new)>
Expected values come from CL133 files: evidence/step2/src_sha256.txt, evidence/step2/E_sha256.txt,
deploy/plan_cl133_b1.json (code/guard/E/read-config digests), evidence/step2/build_receipt.json (driver, plan),
evidence/step2/acceptance.json is not used; local tools/*.py digests for files the plan does not bind.
"""
import hashlib, json, os, re, sys

con, c133, out = sys.argv[1], sys.argv[2], sys.argv[3]
if os.path.exists(out):
    print('STOP: output exists'); sys.exit(2)
lines = open(con, encoding='utf-8-sig').read().splitlines()
res, bad = [], 0


def rec(name, obs, exp):
    global bad
    ok = obs == exp
    bad += not ok
    res.append('%s %s | observed: %s | expected: %s' % ('PASS' if ok else 'FAIL', name, obs, exp))


def block(start, stop):
    i = next(k for k, l in enumerate(lines) if l.startswith(start))
    j = next(k for k in range(i + 1, len(lines)) if lines[k].startswith(stop))
    return lines[i + 1:j]


pair = re.compile(r'^([0-9a-f]{64})  (.+)$')
# 1. src tree
obs_src = sorted(m.groups() for m in map(pair.match, block('== src sha256', '[src sha rc')) if m)
exp_src = sorted(m.groups() for m in map(pair.match, open(os.path.join(c133, 'evidence', 'step2', 'src_sha256.txt'), encoding='utf-8').read().splitlines()) if m)
rec('src file count', len(obs_src), len(exp_src))
rec('src (sha, path) set equal', obs_src == exp_src, True)
rec('src entries only on 241', len(set(obs_src) - set(exp_src)), 0)
rec('src entries only in CL133 list', len(set(exp_src) - set(obs_src)), 0)
cnt = [l for l in lines if l.startswith('all files:') or l.startswith('files under __pycache__:')]
rec('src all files (find)', cnt[0] if cnt else None, 'all files: %d' % len(exp_src))
rec('src __pycache__ files', cnt[1] if len(cnt) > 1 else None, 'files under __pycache__: 0')
# 2. E package
obs_e = dict((p, s) for s, p in (m.groups() for m in map(pair.match, block('== E package sha256', '== code dir sha256')) if m))
exp_e = dict((p, s) for s, p in (m.groups() for m in map(pair.match, open(os.path.join(c133, 'evidence', 'step2', 'E_sha256.txt'), encoding='utf-8').read().splitlines()) if m))
rec('E package == E_sha256.txt', obs_e, exp_e)
plan = json.load(open(os.path.join(c133, 'deploy', 'plan_cl133_b1.json'), encoding='utf-8'))
rec('E package == plan e_sha256', obs_e, plan['e_sha256'])
# 3. code dir
obs_c = dict((p, s) for s, p in (m.groups() for m in map(pair.match, block('== code dir sha256', '== inputs + plan sha256')) if m))
receipt = json.load(open(os.path.join(c133, 'evidence', 'step2', 'build_receipt.json'), encoding='utf-8'))
rec('code base_dataset_provenance_cl133.py vs plan', obs_c.get('base_dataset_provenance_cl133.py'), plan['provenance_base_dataset']['sha256'])
rec('code run_full_autobot_h5.py vs plan', obs_c.get('run_full_autobot_h5.py'), plan['cl61_entry']['sha256'])
rec('code cl133_guard.py vs plan', obs_c.get('cl133_guard.py'), plan['guard']['sha256'])
rec('code run_cl133_b1.py vs build_receipt entry', obs_c.get('run_cl133_b1.py'), receipt['entry_sha256'])
for f in sorted(obs_c):
    lp = os.path.join(c133, 'tools', f)
    if not os.path.exists(lp):
        lp = os.path.join(c133, 'deploy', 'code', f)
    exp =hashlib.sha256(open(lp, 'rb').read()).hexdigest() if os.path.exists(lp) else 'no local tools copy'
    rec('code %s vs local copy (%s)' % (f, os.path.relpath(lp, c133)), obs_c[f], exp)
# 4. inputs + plan
obs_i = dict((p, s) for s, p in (m.groups() for m in map(pair.match, block('== inputs + plan sha256', '== src: file counts')) if m))
rec('inputs/autobot_read_config.json vs plan', obs_i.get('inputs/autobot_read_config.json'), plan['read_config']['sha256'])
rec('plan_cl133_b1.json vs build_receipt plan', obs_i.get('plan_cl133_b1.json'), receipt['plan_sha256'])
for f in ('dev-v1_BATCH_RECEIPT.json', 'dev2915.cbound.json'):
    lp = os.path.join(c133, 'deploy', 'inputs', f)
    rec('inputs/%s vs local deploy copy' % f, obs_i.get('inputs/' + f), hashlib.sha256(open(lp, 'rb').read()).hexdigest())
# 5. interpreter
ver = [l for l in lines if l.startswith('numpy ') and 'cpu' not in l]
rec('numpy version (CL133 REPORT 179: numpy 2.2.6)', ver[0].split()[1] if ver else None, '2.2.6')
exe = [l for l in lines if l.startswith('executable ')]
rec('interpreter path vs plan python', exe[0].split(' ', 1)[1] if exe else None, plan['python'])

res.append('items: %d, failures: %d' % (len(res), bad))
open(out, 'w', encoding='utf-8').write('\n'.join(res) + '\n')
print('\n'.join(res))
sys.exit(1 if bad else 0)
