"""Second MIG acceptance of MTR nuPlan 08: derive the package from the first one.  Differences, and no others:
  1. folder names mig08_acceptance_20261206 -> mig08_acceptance_20261213 (server and lab drive), chain state in mtr08_chain_r2
  2. prepare_c keeps ref_a's checkpoint replica folder (the line that changed it is deleted)
  3. the chain program takes seed 08 only, so the running seed-07 chain cannot be started twice
  4. rehearse_chain.py without its seed-07 case I
usage: python -B tools/build_r2.py      writes package/ and remote/deploy_r2.sh, refuses to overwrite"""
import base64
import hashlib
import io
import json
import sys
import tarfile
from pathlib import Path

E = Path(__file__).resolve().parents[1]
X = E.parent
P1 = X / 'mtr0708_chains_20261212'
OLDREC = X / 'records/nuplan_142_short_20261202_a'
OLD, NEW = 'mig08_acceptance_20261206', 'mig08_acceptance_20261213'
sha = lambda b: hashlib.sha256(b).hexdigest()


def swap(s, a, b, n=1):
    if s.count(a) != n:
        sys.exit('expected %d of %r, found %d' % (n, a, s.count(a)))
    return s.replace(a, b)


raw = lambda p, d: (_ for _ in ()).throw(SystemExit('input differs: %s' % p)) if sha(Path(p).read_bytes()) != d else Path(p).read_bytes()
accept = raw(P1 / 'tools/accept_mig08.py', '90b6d0cfceb3a78173757897a39ff49be1c17bab227928625c082412020a731f').decode()
accept = swap(accept, "ROOT = Path('/tmp3/thsxw_mtr_formal/%s')" % OLD, "ROOT = Path('/tmp3/thsxw_mtr_formal/%s')" % NEW)
accept = swap(accept, "NAS = '/home/thsxw/labdrive_home/mtr_formal/nuplan/%s'\n" % OLD, '')
accept = swap(accept, "        m['replica'] = dict(m['replica'], path=NAS + '/ref_c')\n", '')
if OLD in accept or 'NAS' in accept:
    sys.exit('old folder name left in the acceptance program')
compile(accept, 'accept', 'exec')
arms = json.loads((P1 / 'configs/mig08/ARMS.json').read_bytes())
acc, sums = {}, {}
for arm in arms:
    b = raw(P1 / 'configs/mig08' / arm / 's2_bound.json', arms[arm]['config_sha256'])
    t = b.decode()
    u = t.replace(OLD, NEW)
    if len(u) != len(t) or OLD in u or json.loads(u.replace(NEW, OLD)) != json.loads(t):
        sys.exit('config changed beyond the folder name: ' + arm)
    doc = json.loads(u)
    acc[arm + '/s2_bound.json'] = u.encode()
    for n in ('registration.json', 'indices.json'):
        acc[arm + '/' + n] = (P1 / 'configs/mig08' / arm / n).read_bytes()
        if OLD.encode() in acc[arm + '/' + n]:
            sys.exit('folder name in ' + arm + '/' + n)
    if sha(acc[arm + '/registration.json']) != doc['mtr']['registration']['sha256'] or sha(acc[arm + '/indices.json']) != doc['fields']['segment']['value']['sample_indices_file']['sha256']:
        sys.exit('binding differs: ' + arm)
    for n, d in doc['fields']['entry_code_sha256']['value'].items():
        sums[arm + '/entry/' + n] = d
acc['s1/check_attention_s1_real.py'] = (OLDREC / 's1/check_attention_s1_real.py').read_bytes()
acc['s2/run_womd_s2_241_r2.py'] = (OLDREC / 's2/run_womd_s2_241_r2.py').read_bytes()
acc['s2/attribute_native_backward.py'] = (P1 / 'tools/attribute_native_backward_mig.py').read_bytes()
acc['tools/compare_acceptance.py'] = (X / 'compare_acceptance.py').read_bytes()
first = dict(reversed(x.split('  ', 1)) for x in (P1 / 'records/SUMS_ACCEPT_TREE.txt').read_text().splitlines())
for k in ('s1/check_attention_s1_real.py', 's2/run_womd_s2_241_r2.py', 's2/attribute_native_backward.py', 'tools/compare_acceptance.py'):
    if sha(acc[k]) != first[k] or OLD.encode() in acc[k]:
        sys.exit('differs from the first package: ' + k)
acc['tools/accept_mig08.py'] = accept.encode()
sums.update({k: sha(v) for k, v in acc.items()})
changed = sorted(k for k in sums if sums[k] != first.get(k))
if set(sums) != set(first) or changed != sorted([a + '/s2_bound.json' for a in arms] + ['tools/accept_mig08.py']):
    sys.exit('unexpected differences from the first tree: %r' % changed)
acc['SUMS.sha256'] = ''.join('%s  %s\n' % (sums[k], k) for k in sorted(sums)).encode()

chain = raw(P1 / 'package_r1/chain_mtr.py', 'bc3016c116f36316310e86c349679e60f71d9933300bd8a96d41997356748eaa').decode()
chain = swap(chain, "state=R + '/mtr0708_chain/state_08'", "state=R + '/mtr08_chain_r2/state_08'")
chain = swap(chain, OLD, NEW, 2)
chain = swap(chain, '90b6d0cfceb3a78173757897a39ff49be1c17bab227928625c082412020a731f', sha(accept.encode()))
chain = swap(chain, "choices=(7, 8), required=True", "choices=(8,), required=True")
compile(chain, 'chain', 'exec')
reh = (P1 / 'tools/rehearse_chain.py').read_text(encoding='utf-8')
a, z = reh.index('# I: seed 07'), reh.index('# J: stop file')
reh = reh[:a] + reh[z:]
compile(reh, 'reh', 'exec')
ch = {'chain_mtr.py': chain.encode(), 'rehearse_chain.py': reh.encode(), 'parse_142.py': (P1 / 'tools/parse_142.py').read_bytes(), 'test_prepare_c.py': (E / 'tools/test_prepare_c.py').read_bytes()}
pk = E / 'package'
pk.mkdir(exist_ok=False)
for base, files in (('acceptance', acc), ('chain', ch)):
    for k, v in files.items():
        p = pk / base / k
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(v)


def tar(files):
    b = io.BytesIO()
    with tarfile.open(fileobj=b, mode='w:gz') as t:
        for n in sorted(files):
            i = tarfile.TarInfo(n)
            i.size, i.mode = len(files[n]), 0o644
            t.addfile(i, io.BytesIO(files[n]))
    s = base64.b64encode(b.getvalue()).decode()
    return '\n'.join(s[k:k + 76] for k in range(0, len(s), 76))


L = ['nvidia-smi', '# installs the second MIG acceptance in new folders, CPU checks and rehearsals only; starts no GPU work, arms nothing, changes nothing that exists',
     'set -eu', 'umask 022', 'R=/tmp3/thsxw_mtr_formal', 'A=$R/' + NEW, 'A1=$R/' + OLD, 'C=$R/mtr08_chain_r2', 'T=$R/mig08_accept_rehearsal_r2', 'O=$R/nuplan_short_20261202_a',
     'N=/home/thsxw/labdrive_home/mtr_formal/nuplan/' + NEW, 'PY=/home/thsxw/cl464/venv310/bin/python', 'date -Is', 'df -B1 --output=avail /tmp3 | tail -1',
     'for d in "$A" "$C" "$T" "$N"; do test ! -e "$d"; done', 'mkdir -m 755 "$A" "$C" "$T"', "base64 -d <<'B64' | tar -xzf - -C \"$A\"", tar(acc), 'B64', "base64 -d <<'B64' | tar -xzf - -C \"$C\"", tar(ch), 'B64',
     'for a in s1 s2; do cp -r "$O/s1/entry" "$A/$a/entry"; done', 'for a in ref_a ref_b native_a native_b timing_non_strict; do cp -r "$O/ref_a/entry" "$A/$a/entry"; done',
     'for a in s1 s2 ref_a ref_b native_a native_b timing_non_strict; do mkdir -p "$A/$a/control"; done', '(cd "$A" && sha256sum -c --quiet SUMS.sha256 && echo SUMS_OK $(wc -l < SUMS.sha256))',
     "(cd \"$C\" && sha256sum -c - <<'S'"] + ['%s  %s' % (sha(v), k) for k, v in sorted(ch.items())] + ['S', ')', 'export CUDA_VISIBLE_DEVICES= HOME=$T OMP_NUM_THREADS=4', 'set +e']
for arm in arms:
    L.append('$PY -B "$C/parse_142.py" --kind segment --entry "$A/%s/entry" --config "$A/%s/s2_bound.json" --sha256 %s --make-archive; echo "PARSE_RC %s $?"' % (arm, arm, sums[arm + '/s2_bound.json'], arm))
L += ['ls -d "$N"/*',
      '$PY -B "$C/test_prepare_c.py" "$A/tools/accept_mig08.py" "$A1/ref_a/entry" "$A1/ref_a/s2_bound.json" "$T/refc_new" --real; echo "REFC_NEW_RC $?"',
      '$PY -B "$C/test_prepare_c.py" "$A1/tools/accept_mig08.py" "$A1/ref_a/entry" "$A1/ref_a/s2_bound.json" "$T/refc_old" --real; echo "REFC_OLD_RC $?"',
      'mkdir "$T/chain"; /usr/bin/python3 -I -S -B "$C/rehearse_chain.py" "$C/chain_mtr.py" "$T/chain/mtr0708_chain_rehearsal"; echo "CHAIN_REHEARSAL_RC $?"',
      'for b in none s1_rc identical_e1 identical_e2 resume s2_no_divergence native_b_rc; do X=""; if [ "$b" != none ]; then X="--bad $b"; fi; /usr/bin/python3 -I -S -B "$A/tools/accept_mig08.py" --mode rehearsal --out "$T/$b" $X > "$T/$b.stdout" 2> "$T/$b.stderr"; echo "ACCEPT_REHEARSAL $b rc $? $(/usr/bin/python3 -c "import json,sys; d=json.load(open(sys.argv[1])); print(d[\'result\'], d[\'stopped_at\'], len(d[\'items\']))" "$T/$b/ACCEPTANCE_RESULT.json")"; done',
      '(cd "$A1" && sha256sum -c --quiet SUMS.sha256 && echo FIRST_TREE_UNCHANGED)', 'test ! -e "$A/state" && echo NO_STATE_YET', 'nvidia-smi --query-compute-apps=gpu_uuid,pid --format=csv,noheader',
      'date -Is', 'echo DEPLOY_R2_DONE']
d = ('\n'.join(L) + '\n').encode()
with open(E / 'remote/deploy_r2.sh', 'xb') as f:
    f.write(d)
print('files in tree', len(sums), 'changed', changed)
for k, v in (('package/acceptance/tools/accept_mig08.py', accept.encode()), ('package/chain/chain_mtr.py', chain.encode()), ('package/chain/rehearse_chain.py', reh.encode()), ('remote/deploy_r2.sh', d)):
    print(sha(v), k, len(v))
