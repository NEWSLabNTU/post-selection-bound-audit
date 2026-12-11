nvidia-smi
set -eu
export CUDA_VISIBLE_DEVICES=''
nice -n 19 python3 -B - <<'PY'
import base64,hashlib,json,pathlib
root=pathlib.Path('/mnt/evo/thsxw/womd_probe')
stats=[json.loads(p.read_text()) for p in sorted((root/'converted').glob('*/conversion_stats.json'))]
print('RESULT_JSON '+json.dumps(dict(name='conversion_summary.json',value=stats)))
for name in ['candidate_summary.json','label_join_summary.json','scenario_mapping_gate.json','selected_truncation_summary.json','tensor_crosscheck_summary.json']:
    p=root/'stage0'/name
    if p.exists(): print('RESULT_JSON '+json.dumps(dict(name=name,value=json.loads(p.read_text()))))
details=[]
paths=list((root/'converted').glob('*/raw_identity.jsonl'))
paths+=list((root/'converted').glob('*/conversion_failures.jsonl'))
paths+=[root/'stage0'/name for name in ['windows.jsonl','crosscheck_200.json','crosscheck_200_tensors.json','label_join_details.json','selected_truncation_windows.json']]
for p in sorted(paths):
    if not p.exists(): continue
    h=hashlib.sha256()
    with p.open('rb') as f:
        for block in iter(lambda:f.read(8388608),b''): h.update(block)
    details.append(dict(path=str(p),bytes=p.stat().st_size,sha256=h.hexdigest()))
print('RESULT_JSON '+json.dumps(dict(name='remote_detail_hashes.json',value=details)))
PY
