"""Future first-read provider. Receives authenticated in-memory originals only.
No file path, unpickling, service, default binding, or case disclosure here.
"""
import numpy as np
from .receipts import need, SEEDS
from .eligibility_and_descriptive import Census, checked_bits

class NativeProvider:
    def __init__(self,authority,seed,unopened):
        need(seed in SEEDS and unopened.state=='opening' and unopened.seed==seed)
        self.a,self.s,self.obj=authority,seed,unopened
        self.state='new'

    def scan(self,seed,prenative):
        need(self.state=='new' and seed==self.s and len(prenative)==5867)
        self.state='consumed'
        # Authenticated existing Wayformer native dataset, quiet in-process.
        # Authority admits one same-worker source traversal, no exception replay.
        ds,records=self.a.claim_native_truth_once(seed,self.obj,prenative)
        need(ds.starting_frame==0)
        final=[]; total=0; census=Census(prenative)
        for i,record in enumerate(records):
            need(i<len(prenative))
            row=prenative[i]
            sid=row['scenario_id']; ego=row['sdc_id']
            need(record['superset_index']==i and record['sid']==sid and record['sdc_id']==ego)
            y=None
            if not row['cached']:
                # Actual issuer projects only the original SDC validity, within this authorized scan.
                # No exception replay, future trajectory or prelabel WF9-based assumption.
                need(set(record)=={'sid','sdc_id','superset_index','valid'})
                v=record['valid']
            else:
                need(set(record)=={'sid','sdc_id','superset_index','scene'})
                scene=record['scene']
                need(scene['id']==sid and str(scene['metadata']['sdc_id'])==ego)
                v=scene['tracks'][ego]['state']['valid']
            valid=checked_bits(v)
            if row['cached'] and valid.all():
                final.append(sid)
                sample,=ds.process(ds.preprocess(scene))
                need(str(sample['scenario_id'])==sid and str(sample['center_objects_id'])==ego)
                gt=np.asarray(sample['center_gt_trajs'])
                mask=np.asarray(sample['center_gt_trajs_mask'])
                need(gt.ndim==2 and gt.shape[0]>=30 and gt.shape[1]>=2 and mask.ndim==1)
                need(np.array_equal(mask[:30],valid))
                y=np.array(gt[:30,:2],dtype=np.float64,copy=True)
                need(np.isfinite(y).all())
                del scene,sample,gt,mask
            census.observe(i,sid,valid,y is not None)
            total+=1
            yield sid,valid,y
        self.eligibility=census.finish(lambda rec:self.a.keep_private_eligibility_once(seed,self.obj,rec))
        need(total==5867 and len(final)==5858)
        self.final=tuple(final)
        self.state='scanned'

    def annotations(self,ids):
        need(self.state=='scanned' and tuple(ids)==self.final)
        self.state='closed'
        # Authenticated original causal labels plus original per-track join multiplicities.
        # Finite union across labelers. Missing annotation stays absent.
        import re
        records,counts=self.a.claim_annotations_once(self.s,self.obj,self.final)
        keep=set(ids)
        pool={}
        for rec in records:
            sid=rec.scenario_id
            need(bool(sid))
            if sid not in keep:continue
            parseable,bad=pool.setdefault(sid,(set(),set()))
            for lab in rec.labeler_results:
                for raw in lab.causal_agent_ids:
                    if re.fullmatch('[0-9]+',raw.strip()):parseable.add(str(int(raw.strip())))
                    else:bad.add(raw)
        out={}
        for sid,(parsed,bad) in pool.items():
            count=counts[sid]
            selected={v for v in parsed if count.get(v,0)==1}
            out[sid]=dict(selected=selected,unresolved=len(parsed)-len(selected)+len(bad))
        return out
