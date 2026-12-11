"""Verify fresh-recording isolation and partial frozen-backbone labels, postfit only."""
from core import *
from collections import Counter

def main():
    data=ROOT/'development';p=read(data/'plan.json');excluded=read(data/'exclusion_inventory.json');sf=read(data/'SF_extraction.json');wf=read(data/'WF_extraction.json');front=read(data/'feature_audit.json')
    assert p['old_panel_sha256']==excluded['old100']['source_sha256']
    blocked={g for v in excluded.values() for g in v['groups']};dev=set(p['development_groups']);reserve=set(p['reserved_confirmation_groups'])
    assert not dev&reserve and not (dev|reserve)&blocked and len(dev|reserve)==p['fresh_parent_groups']
    assert sf['complete'] and wf['complete'] and front['passed']
    good=[r for r in wf['rows'] if r['status']=='passed'];entries={e['scene_id']:e for e in sf['entries']};assert len(good)==6
    assert len({r['group'] for r in good})==len(good)
    queried_total={};summary=[]
    for model in PLAN['models']:
        report=read(data/(model+'_screening.json'));assert report['complete'] and report['GPU'] and not report['confirmation_used'];total=0
        for r in good:
            sid=r['scene_id'];assert entries[sid]['group']==r['group'] and r['group'] in dev
            out=data/'gains'/model/(sid+'.npz');meta=read(out.with_suffix('.json'));assert sha(out)==meta['sha256']
            a=npz(out);idx=a['action_indices'];d=a['D'];j0=float(a['J0']);assert np.allclose(d,j0-a['Jswap'],atol=1e-12,rtol=0) and len(idx)==len(set(idx.tolist()))
            k=OLD['K'][model];n=r['SF_N'] if model=='SF' else r['N'];count=k*(n-k);assert ((idx>=0)&(idx<count)).all();assert len(a['out_tokens'])==k and len(a['in_tokens'])==n-k
            lookup=dict(zip(idx.tolist(),d.tolist()));policies=meta['selected_policies'];assert len(policies)==15
            assert {(v['fold'],v['seed']) for v in policies}=={(f,s) for f in range(5) for s in PLAN['seeds']}
            wanted=set()
            for row in policies:
                scorefile=data/'B_scores'/model/str(row['fold'])/str(row['seed'])/(sid+'.npz');score=npz(scorefile)['scores'];proof=read(scorefile.with_suffix('.json'))
                assert sha(scorefile)==proof['score_sha256'] and sid not in proof['training_ids'] and set(proof['training_ids'])==set(PANEL['splits'][str(row['fold'])]['outer_train'])
                top=int(score.argmax()) if len(score) and score.max()>0 else None;near=np.argsort(-score,kind='stable')[:max(1,int(np.ceil(.1*count)))] if count else np.array([],int)
                assert top==row['Top1_index'] and near.tolist()==row['near_indices'];wanted.update(near.tolist())
                if top is not None:wanted.add(top)
                value=0. if top is None else lookup[top];assert abs(value-row['D'])<1e-12 and row['catastrophic']==(value<-.5)
                assert row['near_cat_actions']==sum(lookup[int(t)]<-.5 for t in near)
            assert set(idx.tolist())==wanted;total+=len(idx)
            check=meta['sanity'];assert check['same_K'] and check['ordering_restored'] and check['GPU_peak_allocated_bytes']>0
            for key in ['baseline_repeat_error','reversed_membership_error','native_baseline_prediction_error']:assert check[key]<=1e-5
        queried_total[model]=total
        danger=[r for r in report['rows'] if r['catastrophic']]
        summary.append(dict(model=model,queried_actions=total,unique_selected_cat_scenes=len({r['scene_id'] for r in danger}),selected_cat_policy_observations=len(danger),selected_cat_gain_range_m=[min(r['D'] for r in danger),max(r['D'] for r in danger)] if danger else None))
    for row in front['proof']:
        assert row['group'] in dev and not row['future_GT_in_features'] and row['scene_id'] not in row['donor_train_ids']
        assert set(row['donor_train_ids'])==set(PANEL['splits'][str(row['fold'])]['outer_train'])
        assert sha(data/'features'/row['model']/str(row['fold'])/(row['scene_id']+'.npz'))==row['feature_sha256']
    audit=dict(passed=True,new_development_recordings=len(good),inventory_available_fresh_recordings=p['fresh_parent_groups'],reserved_confirmation_recordings=len(reserve),eligible_development_recordings=len(dev),extraction_attempt_statuses=dict(Counter(r['status'] for r in sf['attempts'])),full_parent_exclusion_checked=True,new_confirmation_consumed=False,additional_training_scenes_this_round=0,queried_actions=queried_total,models=summary,all_15_policies_frozen=True,goal20_dangerous_recordings_met=False,stopping_reason='precommitted metadata/technical acquisition budget exhausted',native_pools_preserved=True,partial_labels_not_oracle_headroom=True)
    write(data/'final_audit.json',audit)
    text='# 新危险开发场景获取审计\n\n此次只构建后续开发材料，不加入Val100主对照，不作为自然分布confirmation。D为trajectory prediction ADE变化，不是驾驶安全风险。\n\n'
    text+=f"原始数据有{p['available_parent_groups']}个parent recordings；排除旧100、已观察confirmation和已声明backbone训练recordings后剩{p['fresh_parent_groups']}个。按预先锁定的metadata哈希次序保留{len(reserve)}个未来confirmation recordings，其余{len(dev)}个作开发候选；最多每recording查询10个技术候选，77次尝试最终得到6个双模型可用独立scene。未按gain替换场景。\n\n"
    text+='|模型|实际查询swap数|catastrophic Top1独立scene|catastrophic policy观测|D范围(m)|\n|---|---:|---:|---:|---|\n'
    for r in summary:text+=f"|{r['model']}|{r['queried_actions']}|{r['unique_selected_cat_scenes']}|{r['selected_cat_policy_observations']}|{r['selected_cat_gain_range_m']}|\n"
    text+='\nSF/WF的6个场景候选成员集合相同，但保留各自native K和原生tensor/order。所有新标签由各自冻结predictor在GPU独立计算；重复/no-op/native baseline误差均≤1e−5。只查询15个冻结B策略的nearTop10%及执行Top1的并集；未查询动作是缺失标签，不能当0，也不能报告完整G1。\n\n危险开发数据不足：未达到20个独立selected-dangerous recordings。WF新增1个，SF新增0个；15次WF危险policy观测都来自同一recording。它可以用于未来新版本开发，尚不足以支持跨scene风险泛化结论。预留3个recordings只保留metadata，没有抽取、推理或读其labels；这也不足以构成充分的最终confirmation研究。\n'
    (ROOT/'新危险开发集审计.md').write_text(text,encoding='utf-8')
    with (ROOT/'实验结果.md').open('a',encoding='utf-8') as h:h.write('\n新增危险开发集：6个独立新scene，SF新增0个catastrophic Top1 scene、WF新增1个（15个冻结B策略均选到，ADE恶化约1.47–1.52m）。未混入本轮训练/主表；未达到20个危险recordings目标。详情见新危险开发集审计.md。\n')
    print('DEVELOPMENT_FINAL_AUDIT_PASS',queried_total,flush=True)

if __name__=='__main__':main()
