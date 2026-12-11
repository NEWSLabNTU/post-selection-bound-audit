"""Interpret frozen outcomes and calibration limitations; never changes a decision."""
from core import *
import csv

def main():
    table=read(RESULT/'tables/summary.json');diag=read(RESULT/'tables/diagnostics.json');support=read(RESULT/'tables/support_audit.json');th=read(RESULT/'thresholds.json')
    rows=list(csv.DictReader((RESULT/'tables/decisions.csv').open(encoding='utf-8')))
    reference={(r['model'],r['fold'],r['seed'],r['scene_id']):r for r in rows if r['arm']=='R0'}
    changes={a:[r for r in rows if r['arm']==a and (r['executed'],r['U'])!=(reference[(r['model'],r['fold'],r['seed'],r['scene_id'])]['executed'],reference[(r['model'],r['fold'],r['seed'],r['scene_id'])]['U'])] for a in ['R-sham','R1']}
    assert not changes['R-sham'];assert len(changes['R1'])==6 and all(r['model']=='SF' and r['executed']=='False' and float(r['B_U'])>1e-5 for r in changes['R1'])
    reasons=[]
    for op in th['primary']:
        grid=[p for p in th['grid'] if (p['arm'],p['model'],p['fold'])==(op['arm'],op['model'],op['fold'])];base=op['B_inner']
        points=[]
        for p in grid:
            m=p['risk_inner'];eligible=m['mean_U']>=base['mean_U']-PLAN['max_inner_U_loss_m'] and (m['beneficial_retention'] is None or m['beneficial_retention']>=PLAN['min_beneficial_retention'])
            points.append(dict(q=p['target_retention'],eligible=eligible,cat_reduction=base['cat_count']-m['cat_count'],utility_delta=m['mean_U']-base['mean_U'],beneficial_retention=m['beneficial_retention']))
        reasons.append(dict(arm=op['arm'],model=op['model'],fold=op['fold'],B_inner_cat=base['cat_count'],primary_q=op['target_retention'],activation_not_identifiable_without_calibration_cat=base['cat_count']==0,eligible_cat_reducing_points=sum(x['eligible'] and x['cat_reduction']>0 for x in points),points=points))
    summary=[]
    for arm in PLAN['arms']:
        for step in [100,1000]:
            rr=[r for r in support['train_selected_cat_probes'] if (r['model'],r['arm'],r['stage'],r['step'])==('WF',arm,'deep',step)];events=[x for r in rr for x in r['train_cat_rows']]
            summary.append(dict(model='WF',arm=arm,stage='deep',step=step,cat_action_model_observations=len(events),independent_cat_scenes=len({r['scene_id'] for r in events}),raw_logit0_recall=float(np.mean([r['risk_logit']>0 for r in events])),training_only=True,not_deployment_threshold=True))
    selected=[r for r in support['summary'] if r['model']=='WF' and r['stage']=='outer'];r1=next(r for r in selected if r['arm']=='R1');r0=next(r for r in selected if r['arm']=='R0');ratio=r1['mean_selected_cat_loss_mass']/r0['mean_selected_cat_loss_mass']
    write(RESULT/'tables/interpretation.json',dict(calibration_activation=reasons,WF_deep_selected_cat_fitting=summary,WF_R1_selected_cat_mass_ratio_vs_R0=ratio,Rsham_decisions_exactly_identical_to_R0=True,R1_added_veto_rows=changes['R1'],rule_changes=False,independent_new_training_scenes=0,architecture_insufficiency_proven=False,distribution_alignment_hypothesis_globally_disproven=False))
    text='# 结论与设计边界\n\n**本轮R1未优于R0/R-sham，未通过cross-backbone增量标准。** 固定B、184D、MLP和原nested规则；只有scene内action权重不同。当前100场景是反复开发后的探索性面板。\n\n'
    text+='|模型|R0 U(mm)|R-sham U(mm)|R1 U(mm)|R1−R0 配对95%CI(mm)|\n|---|---:|---:|---:|---|\n'
    for model in PLAN['models']:
        values=[next(r['mean_U'] for r in table['main'] if (r['model'],r['arm'])==(model,a)) for a in PLAN['arms']];p=next(r for r in table['paired'] if (r['model'],r['first'],r['second'])==(model,'R1','R0'))
        text+=f"|{model}|{values[0]*1000:+.3f}|{values[1]*1000:+.3f}|{values[2]*1000:+.3f}|[{p['CI95'][0]*1000:+.3f},{p['CI95'][1]*1000:+.3f}]|\n"
    text+='\nSF：R-sham与R0所有决策完全相同。R1多拒绝6个beneficial action-model观测，来自3个独立scene；catastrophic次数仍3，worst5仍−210.645mm。下降约98.97%来自04fb968f062c5d8e__0的一个seed：拒绝了D=+1.251014m的好swap；该scene平均机会损失0.417005m。其余99 scene平均ΔU仅−0.0439mm。因此既没有增量收益，也不能把这一点差称为广泛SF退化。R1对自身score-control的ΔU=+0.748mm，CI[−11.502,+12.401]mm，未建立信息增量证据。\n\n'
    text+='WF：所有arm的主决策均等于B，U=−5.509mm，CI[−60.236,+36.030]mm，catastrophic观测仍2次/1个独立scene，worst5=−603.805mm。配对差的[0,0]来自决策相同，不是总体风险确定为零。四个outer folds的inner calibration根本没有catastrophic B Top1；预注册规则要求降低cat次数，因此这些fold即使某点utility较高也必然回退。剩余fold4有3个cat观测，三arm在最严格25%网格点也全保留这3个危险Top1。这里同时存在activation证据稀疏与风险排序失败，不能仅用主表声称所有selection-aware机制都无效。\n\n'
    text+=f"监督量：R1将WF既有cross-fitted selected-cat的平均loss质量提高{ratio:.3f}倍，证明强调分布确实生效；但独立selected-cat scene仍1，训练集未新增独立事件。all-cat总体loss质量仅从{r0['mean_cat_loss_mass']:.6f}变到{r1['mean_cat_loss_mass']:.6f}。所有action/seed/fold重复不能替代独立危险scene。\n\n"
    text+='拟合诊断：WF deep训练内22个危险Top1 action-model观测、3个独立scene，在100 steps的logit0 recall为R0 22.7%、R-sham 36.4%、R1 72.7%；1000 steps三者均100%。这说明同一184D/MLP可以拟合这批训练内危险动作，R1在较短步数有拟合增益。**但这只是训练探针，logit0不是部署阈值，不能选1000替代已锁定steps。** inner-stopped outer风险模型对训练内所选危险Top1仍未达到完整分类拟合（3观测/1scene三arm的logit0 recall均0）；stopping/目标准则与风险拟合之间的关系尚未排除。\n\n'
    text+='泛化诊断：WF R1 selected-Top1 calibration AUC=0.1868，OOF pooled AUC=0.00722；真正有危险的outer fold2内AUC=0.03774（R0=0.02830）。这些灾难动作仍位于风险排序的安全端。R1全action OOF defined-fold/seed mean AUC=0.7572高于R0的0.7207，但pooled AUC=0.3054更低；不同fold的logit尺度及场景组成不同，不能用macro改善代替实际Top1识别。只1个危险scene的AUC也不能当稳定总体估计。\n\n'
    text+='结论范围：本轮否定的是“当前50% uniform+50% nearTop10%强调，在原校准/停止协议下即可改善部署”的具体实现；没有证明分布对齐方向无价值，也没有证明184D或MLP表达能力不足。下一轮应先增加独立selected-dangerous开发监督、审计代理B20/B40/B60与最终B80的差异，并分离风险拟合/停止与泛化；不应根据这份OOF曲线临时调threshold或直接换大架构。\n\n'
    text+='新增材料：6个独立原生输入scene，SF新增0个、WF新增1个catastrophic Top1 recording（全部15个冻结B策略均选中，D约−1.47至−1.52m）。它未加入本轮训练，尚未达到20个危险recordings目标。预留3个新confirmation recordings只保留metadata，无labels读取/推理。详见新危险开发集审计.md。\n\n'
    text+='代码审计：原冻结source/contract保持不变，R0/B/control共1800决策精确复现，完整cross-fitting、same-K、原ordering和scene等权审计通过。模型数量声明有算术遗漏，实际正确循环为360 deep+240 calibration+60 outer=660风险模型；audit_repair.py仅修正计数断言，原训练代码与错误记录都保留。来源映射见PROTOCOL_CODE_MAP.md，复现见REPRODUCE.md。风险是trajectory prediction ADE harm，不是驾驶安全保证。\n\n以下是完整原始结果与诊断：\n\n---\n\n'
    report=ROOT/'实验结果.md';report.write_text(text+report.read_text(),encoding='utf-8');print('INTERPRETATION_COMPLETE',flush=True)

if __name__=='__main__':main()
