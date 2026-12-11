from engine import *
def main():
    assert read(RESULT/'audit/final_audit.json')['passed'];s=read(RESULT/'tables/summary.json');p=s['plan']
    txt='# SF/WF scene-level listwise + tail-risk objective：严格nested实验\n\n'
    by=lambda objective,model:next(x for x in s['models'] if x['objective']==objective and x['model']==model)
    aw=by('A','WF');bw=by('B','WF');cw=by('C','WF')
    rankpair=next(x for x in s['paired'] if x['model']=='WF' and x['treatment']=='B' and x['control']=='A')
    txt+='**本轮B/C均未通过预定双模型标准，但B对WF的榜首排名有明确正信号。** WF oracle percentile从%.2f降至%.2f，配对差为%+.2f个百分点（95%% CI [%+.2f,%+.2f]）；总体U却被灾难负尾拖成负值。C的当前固定风险配置未解决这一矛盾。\n\n'%(aw['oracle_percentile'],bw['oracle_percentile'],rankpair['oracle_delta'],rankpair['oracle_delta_CI95'][0],rankpair['oracle_delta_CI95'][1])
    txt+='A=原2BCE+RankNet；B=CE(softmax(D/0.05m),softmax([0,score]))；C=B+20/m × Σp(a)φ((-D(a))+)；φ(x)=x²/(0.1m+x)，导数连续且≤1。no-op utility/logit均固定0，argmax同分选no-op，与原maxscore>0规则一致。三组都在同一新服务器环境重跑；仅objective变化，不混入旧CPU结果。\n\n'
    txt+='原184D/SiLU MLP、AdamW lr0.001/WD0.0001/clip5、native K18/19、frozen独立gains、候选pool和split保持。A仍512随机pairs/scene/update，B/C使用完整action list；全部scene等权，不按各scene缩放gain。复用已修复的motion donor隔离缓存，4200份X均逐字节还原验证，未重新训练前端或backbone。\n\n'
    txt+='每objective×backbone×outer fold独立4-fold inner CV按3seed平均的raw mean U选择50/100/250/500/1000；360条连续inner轨迹，锁定30步数后从头做90次80-scene refit，最终才读取outer-test gain。温度、lambda、risk scale固定；trimmed/tail不参与选步。\n\n'
    txt+='| Backbone | Objective | U (mm) | 95% CI (mm) | ADE改善 | Oracle percentile↓ | Capture | Worst5% U (mm) | Cat<-0.5m | Positive seeds/folds |\n|---|---|---:|---|---:|---:|---:|---:|---:|---|\n'
    for x in s['models']:
        txt+='| %s | %s | %+.3f | [%+.3f,%+.3f] | %+.3f%% | %.2f | %.2f%% | %+.3f | %.2f%% | %d/3 · %d/5 |\n'%(x['model'],x['objective'],x['mean_U']*1000,x['U_CI95'][0]*1000,x['U_CI95'][1]*1000,x['relative_improvement_pct'],x['oracle_percentile'],x['capture_pct'],x['worst5pct_U']*1000,100*x['catastrophic_rate_0p5'],x['positive_seeds'],x['positive_folds'])
    txt+='\n配对比较（同scene先平均三seed）：\n\n| Backbone | Comparison | ΔU (mm) | Paired95% CI (mm) | Improved/neutral/worsened scenes | Oracle percentile Δ↓ |\n|---|---|---:|---|---|---:|\n'
    for x in s['paired']:
        txt+='| %s | %s−%s | %+.3f | [%+.3f,%+.3f] | %d/%d/%d | %+.2f |\n'%(x['model'],x['treatment'],x['control'],x['delta_U']*1000,x['paired_CI95'][0]*1000,x['paired_CI95'][1]*1000,x['improved_scenes'],x['neutral_scenes'],x['worsened_scenes'],x['oracle_delta'])
    txt+='\nWF预定义极端scene敏感性（全100仍是主表，未据此调参）：\n\n| Objective | 全100 U (mm) | 极端scene U (mm) | 其它99 U (mm) |\n|---|---:|---:|---:|\n'
    for x in s['WF_extreme']:txt+='| %s | %+.3f | %+.3f | %+.3f |\n'%(x['objective'],x['all100_U']*1000,x['extreme_scene_U']*1000,x['other99_U']*1000)
    txt+='\n预定成功条件：SF相对本轮A的paired CI下界>−2mm；WF mean-U CI下界>0，3/3seed及至少4/5fold正，其它99 meanΔU>0，oracle-percentile CI上界<50%，cat<-0.5m率与worst5%均不差于A。不是用“不显著下降”代替非劣检验。\n\n'
    for x in s['predeclared_verdict']:txt+='- %s：%s。未通过项：%s。\n'%(x['objective'],'通过全部预定条件' if x['passed'] else '未通过双模型条件',', '.join(k for k,v in x['criteria'].items() if not v) or '无')
    txt+='\n训练与OOF诊断（train为各outer-train重复出现记录的均值，仅诊断，不视为独立样本）：\n\n| Backbone | Objective | Train U (mm) | OOF U (mm) | Train oracle percentile↓ | OOF oracle percentile↓ |\n|---|---|---:|---:|---:|---:|\n'
    for x in s['models']:txt+='| %s | %s | %+.3f | %+.3f | %.2f | %.2f |\n'%(x['model'],x['objective'],x['train_U']*1000,x['mean_U']*1000,x['train_oracle_percentile'],x['oracle_percentile'])
    ex={x['objective']:x for x in s['WF_extreme']}
    txt+='\nWF其它99scenes：A=%+.3fmm，B=%+.3fmm，C=%+.3fmm。B相对A的其它99均值差为%+.3fmm，但其paired CI仍覆盖0，不能宣称已证明广泛utility改善；oracle-rank提升的paired CI则确实不覆盖0。预定义极端scene从A的%+.3fmm恶化到B的%+.3fmm及C的%+.3fmm，始终保留于主表。\n'%(ex['A']['other99_U']*1000,ex['B']['other99_U']*1000,ex['C']['other99_U']*1000,rankpair['other99_delta']*1000,ex['A']['extreme_scene_U']*1000,ex['B']['extreme_scene_U']*1000,ex['C']['extreme_scene_U']*1000)
    txt+='\nC使WF catastrophic-action recall(D<−0.5m)从B的%.2f%%恢复到%.2f%%，但catastrophic selection仍为%.2f%%；这说明负样本识别改善不等于最高分决策安全。C同时把WF oracle percentile从%.2f推回%.2f，C−B的oracle差CI为正。SF的B/C也均未通过−2mm非劣检验；paired mean-U CI覆盖0，不能把点估计下降表述成已证明显著损害。\n'%(100*bw['catastrophic_recall_0p5'],100*cw['catastrophic_recall_0p5'],100*cw['catastrophic_rate_0p5'],bw['oracle_percentile'],cw['oracle_percentile'])
    txt+='\n结论限定于本轮固定温度/λ/c与当前184D/MLP：listwise能改善WF oracle-action排名，当前soft expected-downside penalty未泛化到灾难Top-1选择。不能据此否定所有listwise或risk-aware objectives，也不能直接证明必须换架构。后续应围绕B暴露的风险泛化与最高分选择可靠性，先检查危险动作在train/OOF上的分数及风险项效应；保持双模型验证，不按这轮OOF数值继续调参。\n'
    txt+='\n完整top1 regret=G1−U、matched-random E、noop frequency/无beneficial时正确拒绝/有beneficial时错失、catastrophic recall、fold/seed稳定性、全部选步曲线与逐scene数据见results/tables与selected_steps.json。Recall以score≤0识别catastrophic actions，按有对应负样本的scene平均。Oracle percentile沿用原定义：G1>1e−5 scenes内最佳swap榜首百分位（gain并列1e−5取均值），不把no-op混入这一历史比较指标。\n\n'
    txt+='CI是5000次scene bootstrap，先平均3seeds，条件于已拟合模型；paired CI复用同scene差。softmax概率用于训练，主指标全部按硬argmax；风险项是软惩罚，不提供未见场景的安全保证。全部100scenes（含6个native pool成员差异scene）保留。Val100已反复用于开发，本轮仍是探索性结果，不能替代新数据确认或推导universal relevance。\n'
    (ROOT/'实验结果.md').write_text(txt,encoding='utf-8');print('REPORT_WRITTEN',flush=True)
if __name__=='__main__':main()
