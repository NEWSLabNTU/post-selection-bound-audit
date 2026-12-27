"""Build remote/deploy_0708_01.sh: install the acceptance tree, control directories, chain program on 142; digest checks;
parse every config without a GPU; chain rehearsal with stand-ins; acceptance rehearsal on the stored whole-card outputs.
Starts no GPU work and arms nothing.  usage: python -B build_deploy.py"""
import base64
import hashlib
import io
import json
import sys
import tarfile
from pathlib import Path

E = Path(__file__).resolve().parents[1]
X = E.parent
OLD = X / 'records/nuplan_142_short_20261202_a'
CFG = X / 'nuplan_mig08_acceptance_20261206/configs/r2'
sha = lambda b: hashlib.sha256(b).hexdigest()
acc, ctl, chain = {}, {}, {}
arms = json.loads((E / 'configs/mig08/ARMS.json').read_bytes())
sums = {}
for arm in arms:
    for n in ('s2_bound.json', 'registration.json', 'indices.json'):
        acc[arm + '/' + n] = (E / 'configs/mig08' / arm / n).read_bytes()
    doc = json.loads(acc[arm + '/s2_bound.json'])
    for n, d in doc['fields']['entry_code_sha256']['value'].items():
        sums[arm + '/entry/' + n] = d
acc['s1/check_attention_s1_real.py'] = (OLD / 's1/check_attention_s1_real.py').read_bytes()
acc['s2/run_womd_s2_241_r2.py'] = (OLD / 's2/run_womd_s2_241_r2.py').read_bytes()
acc['s2/attribute_native_backward.py'] = (E / 'tools/attribute_native_backward_mig.py').read_bytes()
acc['tools/accept_mig08.py'] = (E / 'tools/accept_mig08.py').read_bytes()
acc['tools/compare_acceptance.py'] = (X / 'compare_acceptance.py').read_bytes()
sums.update({k: sha(v) for k, v in acc.items()})
acc['SUMS.sha256'] = ''.join('%s  %s\n' % (sums[k], k) for k in sorted(sums)).encode()
for ss in ('07', '08'):
    d = 'cl829-mtr-nuplan-s202610%s/' % ss
    for n in ('MTR_NUPLAN_S202610%s_CANDIDATE.json', 'application_s%s_a0001.json', 'registration_s%s.json'):
        ctl[d + n % ss] = (CFG / (n % ss)).read_bytes()
    ctl[d + 'launch_%s_a0001.py' % ss] = (E / ('launchers/launch_%s_a0001.py' % ss)).read_bytes()
chain['chain_mtr.py'] = (E / 'package_r1/chain_mtr.py').read_bytes()
chain['rehearse_chain.py'] = (E / 'tools/rehearse_chain.py').read_bytes()
chain['parse_142.py'] = (E / 'tools/parse_142.py').read_bytes()


def tar(files):
    b = io.BytesIO()
    with tarfile.open(fileobj=b, mode='w:gz') as t:
        for n in sorted(files):
            i = tarfile.TarInfo(n)
            i.size, i.mode = len(files[n]), 0o644
            t.addfile(i, io.BytesIO(files[n]))
    s = base64.b64encode(b.getvalue()).decode()
    return '\n'.join(s[k:k + 76] for k in range(0, len(s), 76))


R = '/tmp3/thsxw_mtr_formal'
L = ['nvidia-smi', 'set -eu', 'umask 022', 'R=' + R, 'A=$R/mig08_acceptance_20261206', 'O=$R/nuplan_short_20261202_a', 'N=/home/thsxw/labdrive_home/mtr_formal/nuplan',
     'PY=/home/thsxw/cl464/venv310/bin/python', 'date -Is', 'df -B1 --output=avail /tmp3 | tail -1',
     'for d in "$A" "$R/mtr0708_chain" "$R/control/cl829-mtr-nuplan-s20261007" "$R/control/cl829-mtr-nuplan-s20261008" "$R/mtr0708_chain_rehearsal" "$R/mig08_accept_rehearsal"; do test ! -e "$d"; done',
     'mkdir -m 755 "$A" "$R/mtr0708_chain" "$R/mig08_accept_rehearsal"',
     "base64 -d <<'B64' | tar -xzf - -C \"$A\"", tar(acc), 'B64', "base64 -d <<'B64' | tar -xzf - -C \"$R/control\"", tar(ctl), 'B64', "base64 -d <<'B64' | tar -xzf - -C \"$R/mtr0708_chain\"", tar(chain), 'B64',
     'for a in s1 s2; do cp -r "$O/s1/entry" "$A/$a/entry"; done', 'for a in ref_a ref_b native_a native_b timing_non_strict; do cp -r "$O/ref_a/entry" "$A/$a/entry"; done',
     'find "$A" -name __pycache__ | head -3',
     'for a in s1 s2 ref_a ref_b native_a native_b timing_non_strict; do mkdir -p "$A/$a/control"; done',
     '(cd "$A" && sha256sum -c --quiet SUMS.sha256 && echo SUMS_OK $(wc -l < SUMS.sha256))']
for d, files in (('control', ctl), ('mtr0708_chain', chain)):
    L += ["(cd \"$R/%s\" && sha256sum -c - <<'S'" % d] + ['%s  %s' % (sha(v), k) for k, v in sorted(files.items())] + ['S', ')']
L.append('(cd "$R" && sha256sum -c - <<\'S\'\n%s  nuplan_short_20261202_a/entry/train_entry.py\nS\n)' % json.loads(ctl['cl829-mtr-nuplan-s20261008/MTR_NUPLAN_S20261008_CANDIDATE.json'])['fields']['entry_code_sha256']['value']['train_entry.py'])
L += ['export CUDA_VISIBLE_DEVICES= HOME=$R/mig08_accept_rehearsal OMP_NUM_THREADS=4', 'set +e']
for arm in arms:
    L.append('$PY -B "$R/mtr0708_chain/parse_142.py" --kind segment --entry "$A/%s/entry" --config "$A/%s/s2_bound.json" --sha256 %s --make-archive; echo "PARSE_RC %s $?"' % (arm, arm, arms[arm]['config_sha256'], arm))
L.append('mkdir -p "$N/mig08_acceptance_20261206/ref_c"; ls -d "$N"/mig08_acceptance_20261206/*')
for ss in ('07', '08'):
    d = '$R/control/cl829-mtr-nuplan-s202610%s' % ss
    L.append('$PY -B "$R/mtr0708_chain/parse_142.py" --kind train --entry "$O/entry" --config "%s/MTR_NUPLAN_S202610%s_CANDIDATE.json" --sha256 %s --make-archive; echo "PARSE_RC s%s $?"'
             % (d, ss, sha(ctl['cl829-mtr-nuplan-s202610%s/MTR_NUPLAN_S202610%s_CANDIDATE.json' % (ss, ss)]), ss))
L += ['/usr/bin/python3 -I -S -B "$R/mtr0708_chain/rehearse_chain.py" "$R/mtr0708_chain/chain_mtr.py" "$R/mtr0708_chain_rehearsal"; echo "CHAIN_REHEARSAL_RC $?"',
      'for b in none s1_rc identical_e1 identical_e2 resume s2_no_divergence native_b_rc; do X=""; if [ "$b" != none ]; then X="--bad $b"; fi; /usr/bin/python3 -I -S -B "$A/tools/accept_mig08.py" --mode rehearsal --out "$R/mig08_accept_rehearsal/$b" $X > "$R/mig08_accept_rehearsal/$b.stdout" 2> "$R/mig08_accept_rehearsal/$b.stderr"; echo "ACCEPT_REHEARSAL $b rc $? $(/usr/bin/python3 -c "import json,sys; d=json.load(open(sys.argv[1])); print(d[\'result\'], d[\'stopped_at\'], len(d[\'items\']))" "$R/mig08_accept_rehearsal/$b/ACCEPTANCE_RESULT.json")"; done',
      'cat "$R/mig08_accept_rehearsal/none/ACCEPTANCE_RESULT.json"', 'tail -c 600 "$R/mig08_accept_rehearsal/none.stderr"',
      'ls -la "$R/control/cl829-mtr-nuplan-s20261007" "$R/control/cl829-mtr-nuplan-s20261008" "$R/runs"', 'nvidia-smi --query-compute-apps=gpu_uuid,pid --format=csv', 'date -Is', 'echo DEPLOY_0708_DONE']
out = E / 'remote/deploy_0708_01.sh'
if out.exists():
    sys.exit('exists')
d = ('\n'.join(L) + '\n').encode()
out.write_bytes(d)
print(sha(d), 'remote/deploy_0708_01.sh', len(d))
(E / 'records/SUMS_ACCEPT_TREE.txt').write_bytes(acc['SUMS.sha256'])
