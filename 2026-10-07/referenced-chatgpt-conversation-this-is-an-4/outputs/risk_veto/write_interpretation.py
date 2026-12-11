from common import *
import csv
def main():
    s=read(RESULT/'tables/summary.json');d=read(RESULT/'tables/risk_learning_diagnostics.json');p=read(RESULT/'tables/supplement.json')
    rows=list(csv.DictReader((RESULT/'tables/decisions.csv').open(encoding='utf-8')))
    rr=[r for r in rows if r['model']=='WF' and r['arm']=='B' and r['B_executed']=='True' and r['fold']=='2']
    pos=[float(r['risk_value']) for r in rr if float(r['B_U'])<-.5];neg=[float(r['risk_value']) for r in rr if float(r['B_U'])>=-.5]
    local_auc=sum((a>b)+.5*(a==b) for a in pos for b in neg)/(len(pos)*len(neg))
    sf=next(r for r in s['paired'] if r['model']=='SF' and r['first']=='risk_veto' and r['second']=='score_veto')
    diagnostic=dict(WF_cat_Top1_risk_scores=pos,WF_within_fold2_Top1_AUC=local_auc,comparison_is_same_outerfold=True,catastrophic_Top1_unique_scenes=1,models_unchanged=True,rules_unchanged=True)
    write(RESULT/'tables/decision_reliability_diagnostic.json',diagnostic)
    text='\n## 本轮结论与下一步边界\n\n'
    text+=f"SF：risk veto比score veto多执行1个百分点，同时U高{sf['delta_mean_U']*1000:.3f}mm，paired95%CI[{sf['CI95'][0]*1000:.3f},{sf['CI95'][1]*1000:.3f}]mm；保留100%原B有益swaps，catastrophic 5→3。支持SF上的独立risk信息增量，但风险事件只来自两个独立scenes，整体U的CI仍跨0，不能称稳定确认。\n\n"
    text+='WF：主operating point五折均回退B，因此三个arm决策相同，U仍−5.509mm，catastrophic仍2/300。不能把“回退B未做veto”描述成部署risk筛选已经通过。预定主曲线记录实际outer覆盖率差异，WF描述性pooled catastrophic AURC risk=0.03436、score=0.01348(低更好)，仍不支持risk优于单纯score排序。\n\n'
    text+=f"WF严重Top1误选的两个sigmoid risk scores为{pos}，同一outer fold2内Top1 risk AUC={local_auc:.5f}。这是同fold比较，不能只用跨fold原始分数排序解释；已知灾难动作在该fold也被排得很安全。两个观测对应同一个scene，不能当两个独立危险场景作强统计结论。\n\n"
    text+='全action分类：WF defined-only fold/seed mean AUC train=0.89864、OOF=0.72070；scene-equal pooled AUC train=0.91693、OOF=0.41121。两种汇总差异提示跨fold风险分数可比性也有限；不能用pooled AUC单独断言整个WF表示完全没信号。真正B Top1上的OOF pooled AUC=0.00542、同fold=0.02830，榜首危险动作识别更差。WF train B Top1没有catastrophic样本，train Top1 AUC未定义；0.5阈值下全action train recall只有22.56%，不能声称WF已完美记住训练灾难类。0.5仅诊断，不是部署cutoff。\n\n'
    text+='SF全action pooled AUC train=0.99850、OOF=0.99559，Top1 OOF AUC=1.0；仅五个独立scenes含任意catastrophic swap，两个含B catastrophic Top1。WF同样只有五个独立scenes含任意catastrophic swap，B catastrophic Top1只来自一个。更多legal actions提供监督，但没有把独立危险scene数量扩大。\n\n'
    text+='因此本轮未通过cross-backbone增量价值标准。下一方向应检查risk表示、跨scene泛化及少量危险scene的覆盖，不能把当前硬veto失败简化为“阈值还不够严”。训练拟合/风险校准问题也尚未完全排除，不立即宣称必须换架构。高coverage预定网格90%→100%较粗，但WF危险Top1在同fold亦几乎最安全，单纯补95%/99%阈值不足以解释这个识别错误；任何后续网格/损失改变应重新预注册，不能从本轮OOF曲线挑最优点宣称成功。最终方案需要未参与开发的新scenes确认。\n'
    with (ROOT/'实验结果.md').open('a',encoding='utf-8') as h:h.write(text)
    print('INTERPRETATION_WRITTEN',flush=True)
if __name__=='__main__':main()
