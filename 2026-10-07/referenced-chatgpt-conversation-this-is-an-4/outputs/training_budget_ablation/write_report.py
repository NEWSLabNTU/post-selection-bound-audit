"""Describe every predeclared checkpoint; never choose the best OOF model."""
from bootstrap import *
import numpy as np
def mm(x):return '%+.2f'%(1000*x)
def ci(x):return '[%+.2f, %+.2f]'%(x[0]*1000,x[1]*1000)
def main():
    plan=read(HERE/'plan.json');root=Path(plan['run_root']);s=read(root/'tables/summary.json')
    def cell(name,part,step):return next(x for x in s['curves'] if x['model']==name and x['part']==part and x['step']==step)
    text='''# SF/WF：training-budget learning-curve diagnosis

本轮已完成 **30条连续训练轨迹、150个预定checkpoints**，全部本机CPU，未调用GPU或predictor forward。原100scenes、native SF K18/WF K19、184D、SiLU MLP、2BCE+RankNet、AdamW、固定lr=0.001、WD、clip、512pairs、seeds、split、LayerNorm及no-op决策全部保持不变。

每条轨迹从原初始化连续训练到1000updates，中途只保存50/100/250/500/1000。不存在五次独立重训，**没有根据OOF选最佳checkpoint**，也没有提前停止或改变lr/schedule。1000只是预定终点，并非宣称最佳模型。

100updates的全部30权重与3000份train/OOF scene scores逐位复现上一轮本机baseline；fold0/seed20261006的两个1000-step终点也逐位复现上一轮train-only probe。连续optimizer/RNG/loss-trace审计通过。

## 研究结论

**训练内欠优化确有证据，但并未证明增加预算能稳定解决WF的OOF问题。** WF全fold/seed平均train U在100→1000由−0.62变为+62.31mm，paired ΔCI=[+21.04,+125.13]mm；OOF由−17.66变为+2.68mm，paired ΔCI=[−10.07,+70.89]mm。WF终点仅2/3 seeds正收益，U的CI仍跨零。

WF整体OOF的+20.33mm增幅中，预先跟踪极端scene贡献+21.67mm；其余99scene的mean U从+14.60降至+13.25mm。主结果始终保留该scene，影响分析只说明改善未广泛传递，不能用这个scene决定整体成功。

**当前更优先的剩余问题是泛化与榜首动作可靠性。** WF的train oracle percentile从40.34改善到31.09，OOF从48.10变为49.82，接近随机参考50；train–OOF U gap从17.03增至59.63mm。OOF灾难action recall(D<−0.5m)从65.08%降至23.58%，虽然实际灾难selected-scene rate由1%降至0.33%；这两个口径不可混为一谈。

SF终点OOF与100updates近乎相同（+5.79→+5.82mm）；曲线在250/500较高，1000回落，显示延长训练的收益非单调。WF 500→1000的train仍进步+9.46mm，而OOF仅+2.39mm且paired CI跨零；不能宣布优化已完全平台，也没有证据支持继续盲增steps。

下一阶段应区分regularization/inner-validation stopping与top-action generalization/objective，而非直接新增feature或把1000steps当已验证通用方案。若选择stopping point，必须另做outer-train内的inner validation。本轮未执行任何这些改动，也未按OOF最大值选模型。

本轮train为全部15模型的平衡平均，旧probe的−19.61→+66.27mm仅是fold0/seed20261006，不能直接作为全实验train平均。

## Train–OOF utility曲线

U>0优于native distance Top-K。Train先对同一scene的4个in-sample folds×3seeds平均；OOF对3seeds平均。两者最终均以原100个唯一scenes平均，不把1200次train曝光当独立样本。

| Backbone | Updates | Train U (mm) | OOF U (mm) | Gap (mm) | OOF ADE改善 | OOF U95% CI (mm) | OOF正收益seeds/folds |
|---|---:|---:|---:|---:|---:|---|---|
'''
    for name in plan['models']:
        for step in plan['checkpoints']:
            tr=cell(name,'train',step);oo=cell(name,'test',step)
            text+='| %s | %d | %s | %s | %s | %+.2f%% | %s | %d/3 · %d/5 |\n'%(name,step,mm(tr['mean_U']),mm(oo['mean_U']),mm(tr['mean_U']-oo['mean_U']),oo['relative_ADE_improvement_pct'],ci(oo['U_CI95']),oo['positive_seeds'],oo['positive_folds'])
    text+='\n## 固定contrast与研究判断\n\n| Backbone | Part | Contrast | ΔU (mm) | Paired95% CI (mm) |\n|---|---|---|---:|---|\n'
    for x in s['contrasts']:
        text+='| %s | %s | %d→%d | %s | %s |\n'%(x['model'],'Train' if x['part']=='train' else 'OOF',x['before'],x['after'],mm(x['delta_U']),ci(x['paired_delta_CI95']))
    text+='\n5000次bootstrap均以同scene配对，条件于已拟合模型。五个checkpoint曲线用于诊断，不能按OOF最大值选最终模型；此Val100已用于开发，不属于独立外部验证。\n\n'
    for name in plan['models']:
        a=cell(name,'train',100);b=cell(name,'train',1000);o=cell(name,'test',100);q=cell(name,'test',1000)
        text+='**%s固定100→1000对比**：train ΔU=%s mm，OOF ΔU=%s mm；train–OOF gap由%s变为%s mm。\n\n'%(name,mm(b['mean_U']-a['mean_U']),mm(q['mean_U']-o['mean_U']),mm(a['mean_U']-o['mean_U']),mm(b['mean_U']-q['mean_U']))
    text+='## Oracle rank、beneficial与catastrophic recall\n\nOracle percentile低为好；无正oracle headroom时未定义。Recall=P(score≤0|D<−t)，此表为action-weighted比例，scene-equal版见CSV。\n\n| Backbone | Step | Part | Oracle percentile↓ | Beneficial | Recall D<−0.1 | Recall D<−0.5 | Cat选择 D<−0.5 |\n|---|---:|---|---:|---:|---:|---:|---:|\n'
    for name in plan['models']:
        for step in plan['checkpoints']:
            for part in ('train','test'):
                x=cell(name,part,step)
                text+='| %s | %d | %s | %.2f | %.2f%% | %.2f%% | %.2f%% | %.2f%% |\n'%(name,step,'Train' if part=='train' else 'OOF',x['oracle_percentile'],x['beneficial_ratio']*100,x['cat_action_recall_0p1']*100,x['cat_action_recall_0p5']*100,x['cat_selection_rate_0p5']*100)
    text+='\n## Worst-tail\n\n对100个scene先跨model versions平均U，再取最差5/10个；所有no-op和无合法swap场景保留。\n\n| Backbone | Step | Train worst5% (mm) | OOF worst5% (mm) | Train worst10% (mm) | OOF worst10% (mm) |\n|---|---:|---:|---:|---:|---:|\n'
    for name in plan['models']:
        for step in plan['checkpoints']:
            tr=cell(name,'train',step);oo=cell(name,'test',step)
            text+='| %s | %d | %s | %s | %s | %s |\n'%(name,step,mm(tr['worst5pct_U']),mm(oo['worst5pct_U']),mm(tr['worst10pct_U']),mm(oo['worst10pct_U']))
    text+='\n## WF极端scene：保留在主结果中的影响诊断\n\n不据此决定整体结论。该scene的12个train与3个OOF版本均保留；不从主指标中移除。\n\n| Step | Train scene U (mm) | Train灾难选择/12 | OOF scene U (mm) | OOF灾难选择/3 |\n|---|---:|---:|---:|---:|\n'
    import csv
    with (root/'tables/WF_extreme_scene.csv').open(encoding='utf-8-sig') as f:ext=list(csv.DictReader(f))
    for step in plan['checkpoints']:
        a=[x for x in ext if int(x['step'])==step and x['part']=='train'];b=[x for x in ext if int(x['step'])==step and x['part']=='test']
        text+='| %d | %s | %d/12 | %s | %d/3 |\n'%(step,mm(np.mean([float(x['U']) for x in a])),sum(float(x['U'])<-.5 for x in a),mm(np.mean([float(x['U']) for x in b])),sum(float(x['U'])<-.5 for x in b))
    text+='\n## 图与数据\n\n- [SF/WF完整离线学习曲线](results/figures/learning_curves.html)：utility（含scene CI）、oracle rank、两个catastrophic recall和worst5/10%六类曲线。\n- [全部20组统计](results/tables/learning_curves.csv)、[逐seed](results/tables/per_seed.csv)、[逐fold](results/tables/per_fold.csv)。\n- [配对contrasts](results/tables/contrasts.csv)、[train–OOF gap](results/tables/train_OOF_gap.csv)、[逐scene version](results/tables/per_scene_version.csv)、[唯一scene平均](results/tables/per_scene_averaged.csv)。\n- [固定100→1000 scene影响审计](results/tables/fixed100_1000_scene_influence.csv)：全部100scene主结论保留，other99仅是影响诊断。\n- [最终协议审计](results/audit/final_protocol_audit.json)；results/trajectories/包含150份training_state、optimizer/RNG、scores、decisions和loss traces。\n\n图中只连接五个预定测量点，不表示中间updates已测量OOF。离线浏览不需要网络，可在图工具栏导出SVG。没有OOF checkpoint selection或最终胜出模型。浏览器预览被安全检查拒绝（本地地址访问未获许可），因此未做浏览器视觉核验；24条measurement traces已逐值核验对应summary，未绕过权限限制。\n'
    (HERE/'实验结果.md').write_text(text,encoding='utf-8');print('LEARNING_CURVE_CHINESE_REPORT_COMPLETE',flush=True)

if __name__=='__main__':main()
