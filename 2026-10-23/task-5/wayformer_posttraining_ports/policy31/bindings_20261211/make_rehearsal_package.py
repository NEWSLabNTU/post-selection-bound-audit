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
for f in ('bound_launch.py','make_bound_fixture.py','FORMAL_PROFILE_CANDIDATE.json'):
    mapping['policy31/bindings_20261211/'+f]=b/f
mapping['score_store.py']=ports/'score_store.py'
for f in ('__init__.py','adapter.py','ledger.py','history.py','storage.py','scoring.py','radii.py'):
    mapping['wfledger/'+f]=base/'cl471_wayformer_training/cl787_stage_a/wfledger'/f
for f in ('development_v2_matched_recordings.csv','stat_inference.py'):
    mapping['inputs/'+f]=base/'cl224_policy_label_variants/v1_2/code/inputs'/f
mapping['ACCEPTANCE_PLAN.md']=plan
items={n:f.read_bytes() for n,f in sorted(mapping.items())}
key_hashes={
    'policy31/bindings_20261211/bound_launch.py':'bbf006e84f15660d0350b5db791dabbac737026bde9d4aadfa3754e84367e91c',
    'policy31/bindings_20261211/make_bound_fixture.py':'23870cb4087d4c6018150a39f3e51e4244f167dafb4af0f95a9a719ae478c533',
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
root="$HOME/cl788/wayformer_nuplan_policy31_rehearsal_20261211_a01"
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
nice -n 15 ionice -c 2 -n 7 "$py" -B -m policy31.bindings_20261211.make_bound_fixture generate "$root" --formal-candidate "$root/runtime/policy31/bindings_20261211/FORMAL_PROFILE_CANDIDATE.json"
profile="$root/SYNTHETIC_PROFILE.json"
cfg_sha="$(sha256sum "$profile" | cut -d' ' -f1)"
printf 'WF31_PROFILE_BEFORE_CONVERSION %s %s\\n' "$cfg_sha" "$profile"
nice -n 15 ionice -c 2 -n 7 "$py" -B -m policy31.bindings_20261211.bound_launch --profile "$profile" --expect-sha "$cfg_sha" --stage convert
nice -n 15 ionice -c 2 -n 7 "$py" -B -m policy31.bindings_20261211.bound_launch --profile "$profile" --expect-sha "$cfg_sha" --stage fit
nice -n 15 ionice -c 2 -n 7 "$py" -B -m policy31.bindings_20261211.make_bound_fixture negative "$root"
sha256sum "$root/synthetic_outputs/CONVERSION_RECEIPT.json" "$root/synthetic_outputs/fits/FIT_COMPARISON_RECEIPT.json"
date -Iseconds
printf 'WF31_SYNTHETIC_241_COMPLETE\\n'
'''.replace('PAYLOAD',payload).replace('PLAN_SHA',p_sha)
for name,data in (('REHEARSAL_RUNTIME_SHA256.txt',manifest),('stage_and_run_wf31_rehearsal_241.sh',s.encode())):
    f=b/name
    f.write_bytes(data)
    print(hashlib.sha256(data).hexdigest(),str(f))
