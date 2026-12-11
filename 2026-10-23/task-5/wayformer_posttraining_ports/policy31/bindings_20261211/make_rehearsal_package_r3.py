"""Build the single stage-and-rehearse script; writes only original binding directory."""
import base64
import hashlib
import io
from pathlib import Path
import sys
import tarfile

base=Path(sys.argv[1])
plan=Path(sys.argv[2])
p_sha=sys.argv[3]
if hashlib.sha256(plan.read_bytes()).hexdigest()!=p_sha:
    raise ValueError('frozen plan digest mismatch')
ports=base/'wayformer_posttraining_ports'
p=ports/'policy31'
b=p/'bindings_20261211'
mapping={}
for f in ('__init__.py','assemble.py','common.py','contract.py','convert.py','features_v1.py',
          'labels.py','native_scores.py','one_window_smoke.py','report.py','run_pipeline.py','core.py'):
    mapping['policy31/'+f]=p/f
for f in ('__init__.py','core.py','label_variants.py','run_pipeline.py'):
    mapping['policy31/variants_v12/'+f]=p/'variants_v12'/f
for f in ('bound_launch_r3.py','make_bound_fixture_r3.py','FORMAL_PROFILE_CANDIDATE.json'):
    mapping['policy31/bindings_20261211/'+f]=b/f
mapping['score_store.py']=ports/'score_store.py'
for f in ('__init__.py','adapter.py','ledger.py','history.py','storage.py','scoring.py','radii.py'):
    mapping['wfledger/'+f]=base/'cl471_wayformer_training/cl787_stage_a/wfledger'/f
for f in ('development_v2_matched_recordings.csv','stat_inference.py'):
    mapping['inputs/'+f]=base/'cl224_policy_label_variants/v1_2/code/inputs'/f
mapping['ACCEPTANCE_PLAN.md']=plan
items={n:f.read_bytes() for n,f in sorted(mapping.items())}
key_hashes={
    'policy31/bindings_20261211/bound_launch_r3.py':'ed731f361d13f37b346603f7ccb099e4ee546810b49f117851aba5d226181797',
    'policy31/bindings_20261211/make_bound_fixture_r3.py':'29c811fddaa0616376eb8c2a05aaa7996a6c32f9888c14db3e4e8580af8fa802',
    'policy31/bindings_20261211/FORMAL_PROFILE_CANDIDATE.json':'d576452a7cad5de61ebfc5860a0052b1716a1d1ff23ca68f2887d0f72aba1cd0',
}
for n,h in key_hashes.items():
    if hashlib.sha256(items[n]).hexdigest()!=h:
        raise ValueError('runtime byte binding mismatch: '+n)
manifest=''.join(f'{hashlib.sha256(blob).hexdigest()}  {n}\n' for n,blob in items.items()).encode()
items['RUNTIME_SHA256.txt']=manifest
buf=io.BytesIO()
with tarfile.open(fileobj=buf,mode='w:gz') as t:
    for n, blob in items.items():
        hdr=tarfile.TarInfo(n); hdr.size=len(blob); hdr.mode=0o644
        t.addfile(hdr,io.BytesIO(blob))
payload=base64.b64encode(buf.getvalue()).decode()
s='''set -eu
umask 077
root="$HOME/cl788/wayformer_nuplan_policy31_rehearsal_20261211_cl1010_a01"
py=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
test -x "$py"
mkdir "$root"
mkdir "$root/runtime"
printf %s 'PAYLOAD' | base64 -d | tar xz -C "$root/runtime"
cd "$root/runtime"
sha256sum -c RUNTIME_SHA256.txt
test "$(sha256sum ACCEPTANCE_PLAN.md | cut -d' ' -f1)" = 'PLAN_SHA'
export CUDA_VISIBLE_DEVICES='' OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 PYTHONPATH="$root/runtime"
date -Iseconds
"$py" -B -c 'import sys, numpy, torch; print("WF31_RUNTIME_VERSIONS", sys.version.split()[0],numpy.__version__,torch.__version__)'
sha256sum "$(readlink -f "$py")" RUNTIME_SHA256.txt ACCEPTANCE_PLAN.md
nice -n 15 ionice -c 2 -n 7 "$py" -B -m policy31.bindings_20261211.make_bound_fixture_r3 "$root" "$root/runtime/policy31/bindings_20261211/FORMAL_PROFILE_CANDIDATE.json"
date -Iseconds
printf 'WF31_CL1010_REHEARSAL_COMPLETE\\n'
'''.replace('PAYLOAD',payload).replace('PLAN_SHA',p_sha)
for name,data in (('CL1010_RUNTIME_SHA256.txt',manifest),('stage_and_run_wf31_cl1010_241.sh',s.encode())):
    f=b/name
    f.write_bytes(data)
    print(hashlib.sha256(data).hexdigest(),str(f))
