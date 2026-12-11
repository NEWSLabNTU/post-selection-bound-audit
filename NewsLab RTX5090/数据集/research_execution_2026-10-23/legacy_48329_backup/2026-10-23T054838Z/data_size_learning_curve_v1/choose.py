"""Step selection sees only cross-fitted inner validation raw recording U."""
from common import *
import numpy as np
def main():
 verify_registration();p=read(ROOT/'plan.json');assert read(ROOT/'inner_complete.json')['passed'];choices=[]
 for name in p['models']:
  for f in range(5):
   for size in p['sizes']:
    des=p['outer_splits'][str(f)]['sizes'][str(size)];curves=[];inner_peaks=[]
    by_step={s:{} for s in p['checkpoints']};by_inner={}
    for k in range(4):
     rows=[]
     for seed in p['seeds']:
      out=ROOT/'results/inner'/name/str(f)/str(size)/str(k)/str(seed);meta=read(out/'complete.json')
      assert set(meta['validation_groups'])==set(des['inner_validation'][k]);assert not set(meta['train_groups'])&set(meta['validation_groups'])
      rows+=read(out/'decisions.json')
     for step in p['checkpoints']:
      scores=[]
      for group in des['inner_validation'][k]:
       rr=[r['U'] for r in rows if r['step']==step and r['group']==group];assert rr;u=float(np.mean(rr));by_step[step][group]=u;scores.append(u)
      by_inner[k,step]=float(np.mean(scores))
     inner_peaks.append(dict(inner=k,groups=len(des['inner_validation'][k]),step=max(p['checkpoints'],key=lambda s:(by_inner[k,s],-s))))
    for step in p['checkpoints']:
     assert set(by_step[step])==set(des['train']);curves.append(dict(step=step,U=float(np.mean(list(by_step[step].values()))),inner_recordings=size))
    winner=max(curves,key=lambda r:(r['U'],-r['step']))
    choices.append(dict(model=name,fold=f,size=size,step=winner['step'],inner_mean_U=winner['U'],curve=curves,diagnostic_inner_argmax=inner_peaks,seeds_averaged=True,outer_test_access=False))
 write(ROOT/'selected_steps.json',dict(choices=choices,outer_test_access=False,unique_primary='inner recording-equal raw mean U'))
 print('CHOSEN',len(choices),'outer-test not read',flush=True)
if __name__=='__main__':main()
