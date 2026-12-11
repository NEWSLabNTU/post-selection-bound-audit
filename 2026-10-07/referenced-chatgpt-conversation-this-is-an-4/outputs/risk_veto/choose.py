from common import *
def main():
    out=[];curves=[];final={m:{} for m in PLAN['models']}
    for model in PLAN['models']:
        for f in range(5):
            for k in range(4):
                for kind in ['B','risk']:
                    curve=[]
                    for step in PLAN['checkpoints']:
                        values=[];domains=[]
                        for l in range(4):
                            if l==k:continue
                            pair='_'.join(map(str,sorted([k,l])))
                            for seed in PLAN['seeds']:
                                root=RESULT/'deep'/kind/model/str(f)/pair/str(seed);meta=verify(root/'complete.json')
                                assert not set(meta['train_ids'])&set(groups(f)[k]+groups(f)[l])
                                rows=read(root/'metrics.json');rows=[r for r in rows if r['step']==step and r['part']=='val' and r['scene_id'] in groups(f)[l]]
                                assert len(rows)==20;values.extend(r['U' if kind=='B' else 'risk_loss'] for r in rows);domains.extend(r['scene_id'] for r in rows)
                        assert len(values)==180 and not set(domains)&set(groups(f)[k])
                        curve.append(dict(step=step,value=float(np.mean(values))))
                    selected=min(curve,key=lambda x:((-x['value'] if kind=='B' else x['value']),x['step']))['step']
                    out.append(dict(model=model,fold=f,calibration_group=k,kind=kind,step=selected,selection_ids=[sid for j,g in enumerate(groups(f)) if j!=k for sid in g],excluded_calibration_ids=groups(f)[k]));curves.append(dict(model=model,fold=f,calibration_group=k,kind=kind,curve=curve))
            values=[r['step'] for r in out if r['model']==model and r['fold']==f and r['kind']=='risk'];med=float(np.median(values))
            final[model][str(f)]=min(PLAN['checkpoints'],key=lambda t:(abs(t-med),t))
    write(RESULT/'checkpoint_choices.json',dict(choices=out,curves=curves,outer_risk_steps=final,outer_labels_used=False))
    print('ISOLATED_STEPS_LOCKED',len(out),flush=True)
if __name__=='__main__':main()
