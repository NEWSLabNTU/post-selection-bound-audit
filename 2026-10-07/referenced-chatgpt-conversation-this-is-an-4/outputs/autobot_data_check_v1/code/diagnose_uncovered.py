import os,sys,json,csv,hashlib,importlib.util,collections
from pathlib import Path
sys.dont_write_bytecode=True
os.environ.update(CUDA_VISIBLE_DEVICES='',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1')
N=Path('/root/autodl-tmp/autobot_data_check_v1');I=N/'item10'
spec=importlib.util.spec_from_file_location('frozen_compare',I/'compare_frozen.py');c=importlib.util.module_from_spec(spec);spec.loader.exec_module(c)
table={(r['pattern'],r['python_or_dtype']):r for r in csv.DictReader((I/'field_classification.csv').open())}
rows=[];groups={}
def same(a,b):
 if type(a)!=type(b):return False
 if isinstance(a,c.np.ndarray):return a.shape==b.shape and a.dtype==b.dtype and a.tobytes()==b.tobytes()
 try:return bool(a==b)
 except (ValueError,TypeError):return False
for s in c.S:
 ps,pr,pm=c.load_prod(s);rs,rr,rm=c.load_regen(s)
 for root,a,b in [('sn:',ps,rs),('cache:',pr,rr),('cachemeta:',pm,rm)]:
  la=dict(c.leaves(a,root));lb=dict(c.leaves(b,root))
  for path,a in la.items():
   pat=c.pat(path);kind=c.kind(a)
   if (pat,kind) in table:continue
   eq=path in lb and same(a,lb[path]);row=dict(sample=s['key'],pattern=pat,python_or_dtype=kind,path=path,exact_equal_supplementary=eq)
   rows.append(row);g=groups.setdefault((pat,kind),dict(pattern=pat,python_or_dtype=kind,occurrences=0,exact_equal_supplementary=0,example_path=path))
   g['occurrences']+=1;g['exact_equal_supplementary']+=eq
result=dict(note='diagnosis only; frozen field table unchanged; supplemental exact comparison is not a replacement admission criterion',unknown_leaves=len(rows),unknown_pattern_types=len(groups),all_unknown_exact_equal=all(r['exact_equal_supplementary'] for r in rows),patterns=list(groups.values()),field_table_sha256=hashlib.sha256((I/'field_classification.csv').read_bytes()).hexdigest())
(I/'uncovered_diagnosis.json').write_text(json.dumps(result,indent=1,ensure_ascii=False))
with (I/'uncovered_detail.csv').open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
print(json.dumps(result,ensure_ascii=False)[:6000])
