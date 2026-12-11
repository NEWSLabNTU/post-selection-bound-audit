"""Posthoc scene-contribution audit, never an alternative primary endpoint."""
from common import *
import csv
def main():
    rows=list(csv.DictReader((RESULT/'tables/decisions.csv').open(encoding='utf-8')));by={}
    for r in rows:by.setdefault((r['model'],r['arm'],r['scene_id']),[]).append(float(r['U']))
    delta={sid:float(np.mean(by[('SF','risk_veto',sid)])-np.mean(by[('SF','B',sid)])) for mod,arm,sid in by if mod=='SF' and arm=='B'}
    ordered=sorted(delta.items(),key=lambda r:r[1],reverse=True);net=sum(delta.values());top=ordered[0]
    data=dict(posthoc_descriptive=True,not_used_for_thresholds=True,primary_still_all100=True,top_scene_id=top[0],top_scene_delta_U=top[1],top_scene_share_of_net_gain=top[1]/net,other99_mean_delta_U=sum(v for k,v in delta.items() if k!=top[0])/99,nonzero_contribution_scenes=sum(abs(v)>1e-12 for v in delta.values()),per_scene=[dict(scene_id=k,delta_U=v) for k,v in ordered])
    write(RESULT/'tables/SF_veto_concentration.json',data)
    with (ROOT/'实验结果.md').open('a',encoding='utf-8') as h:
        h.write(f"\n## SF增量的scene集中度（事后描述性审计）\n\nSF risk−B只有{data['nonzero_contribution_scenes']}个scene产生非零增量；{top[0]}贡献净增量的{data['top_scene_share_of_net_gain']*100:.2f}%。去掉该scene后的其余99平均ΔU仅{data['other99_mean_delta_U']*1000:+.3f}mm。因此SF正向结果同样主要依赖少量scene，不能据此称广泛、稳定改善；主结果仍保留全部100，禁止用这个事后剔除结果选阈值或替换主表。\n")
    print('SF_CONCENTRATION_AUDIT_COMPLETE',flush=True)
if __name__=='__main__':main()
