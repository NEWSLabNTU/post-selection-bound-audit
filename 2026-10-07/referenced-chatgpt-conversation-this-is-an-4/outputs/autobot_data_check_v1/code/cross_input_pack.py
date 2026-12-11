import json,shutil,tarfile,hashlib
from pathlib import Path
N=Path('/root/autodl-tmp/autobot_data_check_v1');P=Path('/root/autodl-tmp/autobot_prepare_v1');S=json.loads((N/'item10/crossmachine_samples.json').read_text())['samples']
for name,role in [('TRAIN_CANDIDATES.json','train'),('VALIDATION_WINDOWS.json','validation')]:
 src=json.loads((P/'manifests'/name).read_text());t={s['anchor_token'] for s in S if s['role']==role};src['windows']=[w for w in src['windows'] if w['anchor_token'] in t];assert len(src['windows'])==len(t);(N/'source'/name).write_text(json.dumps(src,indent=1))
for a,b in [('manifests/FILES.json','source/FILES.json'),('source/id_lists.json','source/id_lists.json'),('source/frozen_lists/mini_split.csv','source/mini_split.csv')]:shutil.copy2(P/a,N/b)
with tarfile.open(N/'cross_inputs.tgz','w:gz') as t:
 for k in ['source/FILES.json','source/id_lists.json','source/TRAIN_CANDIDATES.json','source/VALIDATION_WINDOWS.json','source/mini_split.csv','source/cache_config.yaml','item10/crossmachine_samples.json','item10/crossmachine_samples_full.json','item10/prod_export']:
  t.add(N/k,arcname=k)
print('CROSS_PACK', (N/'cross_inputs.tgz').stat().st_size,hashlib.sha256((N/'cross_inputs.tgz').read_bytes()).hexdigest())
