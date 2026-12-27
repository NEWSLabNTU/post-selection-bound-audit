set -eu
cd /home/thsxw/mtr_formal_241/cl1138_gpu1
python3 -IB - <<'PY'
import json,pathlib,hashlib
P=pathlib.Path
for s,rt,cf in [('08','s08/rt08','config_s08_a0004.json'),('06','rt06','config_s06_a0016.json')]:
 r=P(rt)
 v={k:y['value'] for k,y in json.loads((r/cf).read_bytes())['fields'].items()}
 for key in ('bound_source_sha256','bound_import_sha256'):
    m=v[key];print(key,len(m),list(m.items())[:1] if isinstance(m,dict) else str(m)[:120])
 print('source types',set(P(n).suffix for n in v['bound_source_sha256']))
 print('imports',list(v['bound_import_sha256'])[:5])
 print('env',list(v['required_process_env']))
 print('dir', (r/'shared/src').resolve(),r.resolve())
 print('pins',hashlib.sha256(next(r.glob('*.tensor_digests.json')).read_bytes()).hexdigest(),hashlib.sha256((r/'shared/code/cl131_post_seed2_tools/tools/cl131/__init__.py').read_bytes()).hexdigest())
 print('entry', [p.name for p in (r/'shared/entry_evo').glob('*.py') if p.name not in v['entry_code_sha256']])
 t=json.loads((r/'full_inputs/INPUT.json').read_bytes())['windows']
 for k in ([5660,5304,5037] if s=='08' else [1162]):
    meta=t[k]['meta']
    print(k,len(meta['cand_ids']),meta['center_objects_type'],meta['dataset_name'],meta['window_id'])
PY
