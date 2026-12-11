"""Frozen backbone labels for development only, never risk training or confirmation."""
from pathlib import Path
import os,sys,json,argparse,math
ROOT=Path(__file__).absolute().parent;DATA=ROOT/'development';sys.path.insert(0,str(ROOT/'dev_vendor'))
os.environ.setdefault('CUBLAS_WORKSPACE_CONFIG',':4096:8')
import numpy as np,torch
from cross_backbone.adapters import SkillFormerAdapter,WayformerAdapter
from cross_backbone.common import read,write,load_npz,save_npz,sha
def main(model):
    assert torch.cuda.is_available();torch.set_num_threads(2);torch.use_deterministic_algorithms(True);torch.backends.cuda.matmul.allow_tf32=False;torch.backends.cudnn.allow_tf32=False
    p=read(DATA/'plan.json');spec=dict(p['models'][model]);spec['project_root']=str(ROOT/'direct_wayformer') if model=='WF' else spec['project_root'];spec['checkpoint']=str(ROOT/'direct_wayformer/output/wayformer.1/version_0/checkpoints/last.ckpt') if model=='WF' else spec['checkpoint'];assert sha(spec['checkpoint'])==spec['checkpoint_sha256'];os.chdir(spec['project_root'])
    adapter=(SkillFormerAdapter if model=='SF' else WayformerAdapter)(spec,'cuda:0',20261006);entries={e['scene_id']:e for e in read(DATA/'SF_extraction.json')['entries']};good=[r for r in read(DATA/'WF_extraction.json')['rows'] if r['status']=='passed'];records=[];sanity=[]
    for r in good:
        sid=r['scene_id'];e=entries[sid];assert e['group'] in p['development_groups'] and e['group'] not in p['reserved_confirmation_groups'];out=DATA/'gains'/model/(sid+'.npz');done=out.with_suffix('.json')
        if done.exists():meta=read(done);assert sha(out)==meta['sha256'];records.extend(meta['selected_policies']);sanity.append(meta['sanity']);continue
        a=load_npz(DATA/'SF'/e['group']/sid/'inputs.npz') if model=='SF' else load_npz(DATA/'WF'/(sid+'.npz'));tokens=r['SF_tokens'] if model=='SF' else r['native_tokens'];k=adapter.get_K();n=len(tokens);count=k*(n-k);wanted=set();policies=[]
        for f in range(5):
            for seed in [20261006,20261007,20261008]:
                score=load_npz(DATA/'B_scores'/model/str(f)/str(seed)/(sid+'.npz'))['scores'];assert len(score)==count;top=int(score.argmax()) if count and score.max()>0 else None;near=np.argsort(-score,kind='stable')[:max(1,int(math.ceil(.1*count)))] if count else np.array([],int);wanted.update(int(x) for x in near)
                if top is not None:wanted.add(top)
                policies.append(dict(model=model,scene_id=sid,group=e['group'],fold=f,seed=seed,Top1_index=top,B_executed=top is not None,near_indices=near.tolist()))
        scene=dict(entry=e,arrays=a,metadata=dict(agent_tokens=tokens,native_order=tokens));baseline=tuple(tokens[:k]);j0=adapter.evaluate_subset(scene,baseline)['J'];rep=adapter.evaluate_subset(scene,baseline)['J'];assert abs(j0-rep)<=1e-5
        rev=adapter.evaluate_subset(scene,tuple(reversed(baseline)))['J'];assert abs(j0-rev)<=1e-5 # native ordering restored from membership
        native_pred=adapter.predict_native_baseline(scene) if model=='WF' else adapter.predict_subset(scene,baseline)
        pred=adapter.predict_subset(scene,baseline);assert np.max(np.abs(native_pred-pred))<=1e-5
        indices=sorted(wanted);js=[]
        for start in range(0,len(indices),32 if model=='WF' else 1):
            ix=indices[start:start+(32 if model=='WF' else 1)];ss=[]
            for index in ix:
                o,col=divmod(index,n-k);ranks=sorted(set(range(k))-{o}|{k+col});assert len(ranks)==len(set(ranks))==k;ss.append(tuple(tokens[t] for t in ranks))
            batch=adapter.evaluate_subsets(scene,ss)
            if start==0 and ss:
                single=adapter.evaluate_subset(scene,ss[0])['J'];assert abs(single-float(batch[0]))<=1e-5
            js.extend(float(x) for x in batch)
        ds=np.asarray(j0)-np.asarray(js);lookup={i:float(d) for i,d in zip(indices,ds)}
        for row in policies:
            row['D']=0. if row['Top1_index'] is None else lookup[row['Top1_index']];row['catastrophic']=row['D']<-.5;row['near_cat_actions']=sum(lookup[x]<-.5 for x in row['near_indices']);row['J0']=j0
        save_npz(out,action_indices=np.asarray(indices,np.int64),D=ds,J0=np.asarray(j0),Jswap=np.asarray(js),out_tokens=np.asarray(tokens[:k]),in_tokens=np.asarray(tokens[k:]));check=dict(scene_id=sid,baseline_repeat_error=abs(j0-rep),reversed_membership_error=abs(j0-rev),native_baseline_prediction_error=float(np.max(np.abs(native_pred-pred))),same_K=True,ordering_restored=True,frozen_backbone=True,GPU_peak_allocated_bytes=int(torch.cuda.max_memory_allocated()),queried_actions=len(indices),legal_actions=count,exhaustive=len(indices)==count)
        write(done,dict(sha256=sha(out),checkpoint_sha256=spec['checkpoint_sha256'],selected_policies=policies,sanity=check,independently_generated=True,partial_action_labels=True,new_confirmation_used=False));records.extend(policies);sanity.append(check);write(DATA/(model+'_screening.json'),dict(rows=records,sanity=sanity,complete=False,GPU=True));print('DEV_GPU_SCENE',model,sid,len(indices),flush=True)
    dangerous={r['group'] for r in records if r['catastrophic']};near_danger={r['group'] for r in records if r['near_cat_actions']};write(DATA/(model+'_screening.json'),dict(rows=records,sanity=sanity,complete=True,GPU=True,unique_screened_scenes=len(good),unique_screened_recordings=len(good),unique_selected_dangerous_recordings=len(dangerous),unique_near_top_dangerous_recordings=len(near_danger),dangerous_groups=sorted(dangerous),confirmation_used=False,stopping_reason='available_independent_development_groups_exhausted',not_natural_distribution_performance_confirmation=True,not_exhaustive_oracle_headroom=True));print('DEV_GPU_COMPLETE',model,len(good),len(dangerous),flush=True)
if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('model',choices=['SF','WF']);v=a.parse_args();main(v.model)
