import json,pickle,hashlib,shutil,difflib,os,sys
from pathlib import Path
N=Path('/root/autodl-tmp/autobot_data_check_v1');I=N/'item10';IN=I/'in';P=Path('/root/autodl-tmp/autobot_prepare_v1');PREP=Path('/root/autodl-tmp/autobot_prep_v1')
for k in ['manifests','source','raw/nuplan-v1.1/mini']:(IN/k).mkdir(parents=True,exist_ok=True)
# All paths changed are harness input/output paths only. Criteria and field table stay unchanged.
for name in ['FILES.json','TRAIN_CANDIDATES.json','VALIDATION_WINDOWS.json']:
 shutil.copy2(N/'source'/name,IN/'manifests'/name)
shutil.copy2(N/'source/id_lists.json',IN/'source/id_lists.json');shutil.copy2(N/'source/cache_config.yaml',IN/'source/config_used.yaml')
sel=json.loads((I/'crossmachine_samples.json').read_text())['samples']
for name,role in [('TRAIN_CANDIDATES.json','train'),('VALIDATION_WINDOWS.json','validation')]:
 p=IN/'manifests'/name;x=json.loads(p.read_text());t={s['anchor_token'] for s in sel if s['role']==role};x['windows']=[w for w in x['windows'] if w['anchor_token'] in t];assert len(x['windows'])==len(t);p.write_text(json.dumps(x))
maps=IN/'raw/maps'
assert not maps.exists();shutil.copytree(PREP/'item4/in/raw/maps',maps)
files=json.loads((IN/'manifests/FILES.json').read_text())['files'];exp={Path(f['relative_path']).name:f['sha256'] for f in files if f['kind']=='mini_db'}
map_checks=[]
for entry in files:
 if entry['kind']!='map' or not entry['relative_path'].endswith(('.gpkg','.json')):continue
 p=IN/'raw'/entry['relative_path'];h=hashlib.sha256()
 with p.open('rb') as f:
  for b in iter(lambda:f.read(8<<20),b''):h.update(b)
 assert h.hexdigest()==entry['sha256'];map_checks.append(dict(path=entry['relative_path'],sha256=h.hexdigest(),equal=True))
assert len(map_checks)==5
(I/'map_source_hashes.json').write_text(json.dumps(map_checks,indent=1))
for db in {s['db'] for s in sel}:
 p=IN/'raw/nuplan-v1.1/mini'/db;h=hashlib.sha256()
 with p.open('rb') as f:
  for b in iter(lambda:f.read(8<<20),b''):h.update(b)
 assert h.hexdigest()==exp[db]
original=(PREP/'item4/item4_compare.py').read_text();out=original.replace("P = Path('/root/autodl-tmp/autobot_prep_v1'); I = P / 'item4'; PE = I / 'prod_export'; RG = I / 'regen'","P = Path('/root/autodl-tmp/autobot_data_check_v1'); I = P / 'item10'; PE = I / 'prod_export'; RG = I / 'regen'")
assert out!=original
# Avoid repeating the prep item3 revised-config measurements, which are already archived.
out=out[:out.index('    # ---- item 3(5):')]+"\nif __name__ == '__main__': phase_compare()\n"
(I/'compare_frozen.py').write_text(out);(I/'compare_pathonly.diff').write_text('\n'.join(difflib.unified_diff(original.splitlines(),out.splitlines()))+'\n')
for name in ['field_classification.csv','field_classification.sha256']:shutil.copy2(N/'source'/name,I/name)
assert hashlib.sha256((I/'field_classification.csv').read_bytes()).hexdigest()==(I/'field_classification.sha256').read_text().strip()
print('CROSS_INPUTS_READY',len(sel),len({s['db'] for s in sel}))
