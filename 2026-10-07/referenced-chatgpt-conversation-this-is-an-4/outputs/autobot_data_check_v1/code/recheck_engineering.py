import os,sys,json,csv,hashlib,shutil,difflib,subprocess
from pathlib import Path
N=Path('/root/autodl-tmp/autobot_data_check_v1');I=N/'item10';PRE=Path('/root/autodl-tmp/autobot_prep_v1');OUT=I/'recheck_all10'
assert not OUT.exists();OUT.mkdir()
full=json.loads((I/'crossmachine_samples_full.json').read_text());samples=full['samples'];assert len(samples)==10
for s in full['original_samples']:
 dest=I/'prod_export/sn'/s['role']/s['unit'];dest.mkdir(parents=True,exist_ok=True)
 shutil.copy2(PRE/'item4/prod_export/sn'/s['role']/s['unit']/s['export_file'],dest/s['export_file'])
 name=f"{s['role']}__{s['unit']}__{s['sn_id']}.pkl";shutil.copy2(PRE/'item4/prod_export/cache'/name,I/'prod_export/cache'/name)
 dest=I/'regen/sn'/s['role']/s['unit'];dest.mkdir(parents=True,exist_ok=True);shutil.copy2(PRE/'item4/regen/sn'/s['role']/s['unit']/s['export_file'],dest/s['export_file'])
 dest=I/'regen/cache'/s['unit']/s['role'];assert not dest.exists();shutil.copytree(PRE/'item4/regen/cache'/s['unit']/s['role'],dest)
 # Original four regenerated indices keep their original, read-only H5 references.
(OUT/'crossmachine_samples.json').write_text(json.dumps(dict(samples=samples),indent=1))
for name in ['field_classification.csv','field_classification.sha256']:shutil.copy2(I/name,OUT/name)
rules=[
 dict(rule_id='empty_traffic_light_summary',field_pattern='sn:metadata/number_summary/num_traffic_light_each_step/*',required_leaf_path='sn:metadata/number_summary/num_traffic_light_each_step/{}',python_or_dtype='dict',category='c',predicate='both are dictionaries; both key sets empty; strict equality'),
 dict(rule_id='empty_dynamic_map_states',field_pattern='sn:dynamic_map_states/*',required_leaf_path='sn:dynamic_map_states/{}',python_or_dtype='dict',category='c',predicate='both are dictionaries; both key sets empty; strict equality'),
 dict(rule_id='none_speed_limit_mps',field_pattern='sn:map_features/*/speed_limit_mps',required_leaf_path='',python_or_dtype='NoneType',category='c',predicate='at identical map-feature leaf position both values are None; numeric cases use ORIGINAL table')]
with (OUT/'field_classification_addendum.csv').open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=list(rules[0]));w.writeheader();w.writerows(rules)
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
(OUT/'field_classification_addendum.sha256').write_text(sha(OUT/'field_classification_addendum.csv')+'\n')
assert sha(I/'field_classification.csv')==sha(OUT/'field_classification.csv')==(I/'field_classification.sha256').read_text().strip()
freeze=dict(original_table_sha256=sha(I/'field_classification.csv'),addendum_sha256=sha(OUT/'field_classification_addendum.csv'),samples_sha256=sha(OUT/'crossmachine_samples.json'),scope='only three explicit cases; no dtype-wide generalization; original floating tolerances unchanged; unexpected uncovered fields STOP',first_result_kept=str(I/'comparison_summary.json'),engineering_revision=True,protocol_revision=False)
(OUT/'FREEZE_BEFORE_RECHECK.json').write_text(json.dumps(freeze,indent=1))
original=(I/'compare_frozen.py').read_text();out=original.replace("I = P / 'item10'; PE = I / 'prod_export'; RG = I / 'regen'", "I = P / 'item10/recheck_all10'; PE = P / 'item10/prod_export'; RG = P / 'item10/regen'")
assert out!=original
helper='''
def addendum_rule(path, pattern, kind, a, b):
    if path in ('sn:metadata/number_summary/num_traffic_light_each_step/{}', 'sn:dynamic_map_states/{}') and kind == 'dict':
        if type(a) is dict and type(b) is dict and set(a) == set(b) == set():
            return dict(category='c', rule_id=('empty_traffic_light_summary' if path.startswith('sn:metadata/') else 'empty_dynamic_map_states'))
        return None
    if pattern == 'sn:map_features/*/speed_limit_mps' and kind == 'NoneType' and path.startswith('sn:map_features/') and path.endswith('/speed_limit_mps'):
        if a is None and b is None: return dict(category='c', rule_id='none_speed_limit_mps')
    return None
'''
out=out.replace('def phase_compare():',helper+'\ndef phase_compare():')
out=out.replace("table = {(r['pattern'], r['python_or_dtype']): r for r in csv.DictReader((I / 'field_classification.csv').open(encoding='utf-8'))}","table = {(r['pattern'], r['python_or_dtype']): r for r in csv.DictReader((I / 'field_classification.csv').open(encoding='utf-8'))}\n    assert hashlib.sha256((I / 'field_classification_addendum.csv').read_bytes()).hexdigest() == (I / 'field_classification_addendum.sha256').read_text().strip()")
out=out.replace("row = table.get((p, k))", "row = table.get((p, k))\n                if row is None: row = addendum_rule(path, p, k, la[path], lb[path])")
(OUT/'compare_with_addendum.py').write_text(out);(OUT/'comparison_harness.diff').write_text('\n'.join(difflib.unified_diff(original.splitlines(),out.splitlines()))+'\n')
# Preflight scope: any new uncovered leaf STOP, even if numerically equal.
import importlib.util,collections
sp=importlib.util.spec_from_file_location('recheck_module',OUT/'compare_with_addendum.py');c=importlib.util.module_from_spec(sp);sp.loader.exec_module(c)
table={(r['pattern'],r['python_or_dtype']):r for r in csv.DictReader((OUT/'field_classification.csv').open())};details=[];counts=[]
for s in c.S:
 ps,pr,pm=c.load_prod(s);rs,rr,rm=c.load_regen(s);per=collections.Counter()
 for root,a,b in [('sn:',ps,rs),('cache:',pr,rr),('cachemeta:',pm,rm)]:
  la=dict(c.leaves(a,root));lb=dict(c.leaves(b,root));assert set(la)==set(lb)
  for path,a in la.items():
   pattern=c.pat(path);kind=c.kind(a)
   if (pattern,kind) in table:continue
   rule=c.addendum_rule(path,pattern,kind,a,lb[path])
   if rule is None:
    (OUT/'UNEXPECTED_UNCOVERED_STOP.json').write_text(json.dumps(dict(sample=s['key'],city=s['city'],path=path,kind=kind),indent=1));raise RuntimeError('uncovered field outside approved three cases')
   status,*_=c.cmp_leaf(a,lb[path],'c');assert status=='identical'
   per[rule['rule_id']]+=1;details.append(dict(sample=s['key'],role=s['role'],city=s['city'],rule_id=rule['rule_id'],field_path=path,type=kind,result='identical'))
 for r in rules:counts.append(dict(sample=s['key'],role=s['role'],city=s['city'],rule_id=r['rule_id'],count=per[r['rule_id']]))
assert len(details)==4128
for name,rows in [('addendum_comparison_detail.csv',details),('addendum_counts_by_sample.csv',counts)]:
 with (OUT/name).open('w',newline='') as f:w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
city=collections.Counter((d['city'],d['rule_id']) for d in details)
(OUT/'addendum_counts_by_city.json').write_text(json.dumps([dict(city=c,rule_id=r,count=city[(c,r)]) for c in sorted({s['city'] for s in samples}) for r in [r['rule_id'] for r in rules]],indent=1))
env=os.environ.copy();env.update(PYTHONDONTWRITEBYTECODE='1',PYTHONHASHSEED='20261013',CUDA_VISIBLE_DEVICES='',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1')
subprocess.run(['nice','-n','19','/root/miniconda3/envs/autobot_v1/bin/python','-B',str(OUT/'compare_with_addendum.py')],env=env,check=True)
result=json.loads((OUT/'comparison_summary.json').read_text());assert result['verdict_on_verified_samples'] in ['逐位相同','数值等价'];assert len(result['samples'])==10
assert sha(I/'field_classification.csv')==freeze['original_table_sha256']
print('ALL10_RECHECK_PASS',result['verdict_on_verified_samples'],result['compared_leaves'])
