from core import *
def main():
    choices=[];curves=[];final={a:{m:{} for m in PLAN['models']} for a in PLAN['arms']};oldch=read(PREV/'results/checkpoint_choices.json')
    for arm in PLAN['arms']:
        for model in PLAN['models']:
            for f in range(5):
                for k in range(4):
                    if arm=='R0':
                        o=next(x for x in oldch['choices'] if (x['model'],x['fold'],x['calibration_group'],x['kind'])==(model,f,k,'risk'));choices.append(dict(**o,arm=arm));continue
                    curve=[]
                    for step in PLAN['checkpoints']:
                        values=[];ids=[]
                        for l in range(4):
                            if l==k:continue
                            pair='_'.join(map(str,sorted([k,l])))
                            for seed in PLAN['seeds']:
                                p=risksource(arm,'deep',model,f,seed,pair=pair);meta=verify(p/'complete.json');assert not set(meta['train_ids'])&set(groups(f)[k]+groups(f)[l])
                                rr=[r for r in read(p/'metrics.json') if r['step']==step and r['part']=='val' and r['scene_id'] in groups(f)[l]];assert len(rr)==20
                                values.extend(r['risk_loss'] for r in rr);ids.extend(r['scene_id'] for r in rr)
                        assert len(values)==180 and not set(ids)&set(groups(f)[k]);curve.append(dict(step=step,value=float(np.mean(values))))
                    step=min(curve,key=lambda x:(x['value'],x['step']))['step'];choices.append(dict(arm=arm,model=model,fold=f,calibration_group=k,step=step,selection_ids=sorted(set(ids)),excluded_calibration_ids=groups(f)[k]));curves.append(dict(arm=arm,model=model,fold=f,calibration_group=k,curve=curve))
                v=[r['step'] for r in choices if (r['arm'],r['model'],r['fold'])==(arm,model,f)];med=float(np.median(v));final[arm][model][str(f)]=min(PLAN['checkpoints'],key=lambda t:(abs(t-med),t))
                if arm=='R0':assert final[arm][model][str(f)]==oldch['outer_risk_steps'][model][str(f)]
    write(RESULT/'checkpoint_choices.json',dict(choices=choices,curves=curves,outer_steps=final,outer_labels_used=False,contract=contract()));print('STEPS_LOCKED',len(choices),flush=True)
if __name__=='__main__':main()
