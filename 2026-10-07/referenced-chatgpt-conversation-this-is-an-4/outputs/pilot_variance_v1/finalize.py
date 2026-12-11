"""Local pilot report, paired planning sensitivity, no new model access."""
import hashlib,json,math,sys
from pathlib import Path
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'work/stat_deps'))
from scipy.stats import t,nct
R=Path(__file__).resolve().parent
def read(n):return json.loads((R/n).read_text(encoding='utf-8'))
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def simulate(x,delta,n,repeats,seed):
 rng=np.random.default_rng(seed);c=x-x.mean(axis=0);crit=t.ppf(.975,n-1);joint=0;cov=np.zeros(2);marg=np.zeros(2)
 for begin in range(0,repeats,64):
  y=c[rng.integers(0,len(c),size=(min(64,repeats-begin),n))]+delta;mean=y.mean(1);hw=crit*y.std(1,ddof=1)/math.sqrt(n);ok=mean-hw>0
  joint+=ok.all(1).sum();marg+=ok.sum(0);cov+=((mean-hw<=delta)&(mean+hw>=delta)).sum(0)
 return dict(n=n,marginal_power=(marg/repeats).tolist(),joint_power=float(joint/repeats),CI_coverage=(cov/repeats).tolist(),MC_max_SE=math.sqrt(.25/repeats))
def main(stage):
 v=read(str(stage)+'_SUMMARY.json');p=read('plan.json');reg=read('REGISTRATION.json');rep=read('CODE_REPAIRS.json')
 for n,h in reg['files_SHA256'].items():assert sha(R/n)==rep.get(n,{}).get('current_SHA256',h)
 assert read('OLD_REPLAY.json')['passed'];assert v['N_recordings']==stage and not(stage==20 and v['append20'])
 x=np.array([[r['SF'],r['WF']] for r in v['records']]);rng=np.random.default_rng(4992);rows=[]
 for n in [20,80,303]:rows.append(simulate(x,.01,n,10000,20261012+n))
 conditional={}
 for name in ['SF','WF']:
  a=[r[name+'_conditional_U'] for r in v['records'] if r[name+'_conditional_U'] is not None];conditional[name]=dict(N_recordings=len(a),mean_U_mm=float(np.mean(a)*1000),recording_SD_mm=float(np.std(a,ddof=1)*1000))
 # Normal sizing at bootstrap SD upper, each model90% (union lowerbound80%).
 sizing={}
 for j,name in enumerate(['SF','WF']):
  sd=v['SD_CI95_m'][j][1];lo,hi=3,100000
  while lo<hi:
   n=(lo+hi)//2
   power=nct.sf(t.ppf(.975,n-1),n-1,.01*math.sqrt(n)/sd)
   if power>=.9:hi=n
   else:lo=n+1
  sizing[name]=dict(normal_n90_SD_upper=lo,normal_n90_SD_upper_x1p5=None,normal_n90_SD_upper_x2=None)
  for factor,key in [(1.5,'normal_n90_SD_upper_x1p5'),(2,'normal_n90_SD_upper_x2')]:
   lo,hi=3,100000
   while lo<hi:
    n=(lo+hi)//2
    if nct.sf(t.ppf(.975,n-1),n-1,.01*math.sqrt(n)/(sd*factor))>=.9:hi=n
    else:lo=n+1
   sizing[name][key]=lo
 out=dict(stage=stage,paired_simulations=rows,conditional=conditional,normal_sizing=sizing,sensitivity_scale_factors=[1,1.5,2],primary='all windows recording equal15policy utility mean',planning_effect_m=.01,pilot_is_not_confirmation=True,confirmation_used=False,not_a_refit_variance_certificate=True)
 (R/'PLANNING.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
 lines=['# 开发集冻结旧A：多窗口方差pilot','',f'预注册20→40个开发recordings，本轮按SD上界触发追加，结束于{stage}个，每城市{stage//4}个；同一recording全部固定窗口纳入，先平均15个旧A policy的utility再窗口平均、最后recording等权。+10mm明确为全窗口效应。没有selector/risk/front-end/backbone训练，没有封存集性能或内容访问。','', '|模型|全窗口mean U(mm)，描述性|recording SD(mm)|SD bootstrap95%区间(mm)|正常规划SD判定线(mm)|','|---|---:|---:|---|---:|']
 for j,m in enumerate(['SF','WF']):lines.append(f"|{m}|{v['mean_U_m'][j]*1000:.3f}|{v['SD_m'][j]*1000:.3f}|[{v['SD_CI95_m'][j][0]*1000:.3f},{v['SD_CI95_m'][j][1]*1000:.3f}]|{v['SD_limit_m']*1000:.3f}|")
 lines+=['',f"阶段决策：{v['feasibility']}。追加规则只由SD上界决定，未用meanU挑方法；20若任一上界>53.53mm自动追加预注册20，否则停止20；40不再追加。实际结束阶段{stage}。该判定线按303个最大确认单位、每模型90%正态power计算，不能视为风险保证。",'', '|目标recordings|SF/WF经验模拟power|联合power|SF/WF t区间覆盖率|','|---|---|---:|---|']
 for z in rows:lines.append(f"|{z['n']}|{z['marginal_power'][0]:.1%}/{z['marginal_power'][1]:.1%}|{z['joint_power']:.1%}|{z['CI_coverage'][0]:.1%}/{z['CI_coverage'][1]:.1%}|")
 lines+=['','模拟以本pilot配对recording经验分布为条件，平移真实效应到SF/WF各+10mm，非实际效应估计；10,000次，保留SF/WF相关性。小样本bootstrap不能生成未观测灾难episode，不能据此否定旧重尾、保证总体尾部或保证重训A的方差。SD区间是各阶段的名义bootstrap规划区间，不保证20→40可选停止下的同时/序贯覆盖率；不据此作确认性推断。', '', '## 条件截断补充口径','']
 for m,a in conditional.items():lines.append(f"- {m}：有截断窗口recordings={a['N_recordings']}，条件meanU={a['mean_U_mm']:.3f}mm，条件recording SD={a['recording_SD_mm']:.3f}mm；不能把该口径当成全窗口规划尺度。")
 lines+=['', '## 规模规划，不自动下载','']
 for m,a in sizing.items():lines.append(f"- {m}：SD上界下每模型90%正态power所需n={a['normal_n90_SD_upper']}；若实际refit SD为其1.5／2倍，分别n={a['normal_n90_SD_upper_x1p5']}／{a['normal_n90_SD_upper_x2']}。尺度敏感性只用于规划，不改变任何方法。")
 lines+=['','旧A15policy混合平均与未来3seed全开发refit是不同评估对象；本pilot仅提供更贴近新窗口协议的方差参考。封存20的充分性不能只凭新SD低就宣布成立，最终所需n须结合SD上界、经验尾部覆盖、refit差异及资源限制重新注册。不能把描述性meanU当开发门槛，也不能选择最好的policy/seed。303也是将所有可追加单位用于确认的乐观上限，尚不保证新增城市组成、窗口容量或最终预处理成功数。','', '## 实现与来源审计','', '每模型独立进程；GPU4090跑frozen forward，CPU生成donor-derived184D。池和nativeTopK张量相同；sameK、native no-op、重复和恢复原生ordering均逐可执行窗口检查。184D输入白名单排除labels；未来GT只计算baseline和A选择的distinct swaps utility，未生成exhaustive矩阵。旧缓存检查的6个f0 A policies之184D、scores及actions逐位一致。非截断窗口U=0为预注册same-set结构性设定，没有把这些窗口的原生ADE/变长forward兼容性认证为已完成；未来正式预测指标评价仍需核验。', '', '接入修复记录：旧risk-vendor包优先级、旧地图根目录替换为hash核验的原暂存地图、SDK对NULL prev/next token的.hex异常（nonnull regression相同）、直接场景map_name按官方SDK读取log.map_version。原注册与每版源码、技术失败记录保留；未换窗口、未改观察状态/模型/损失/阈值。', '', '报告CI条件于固定policies；未来确认须按3seed utility均值算recording CI、另列各seed，不能视其包含训练随机性。详细plan/REGISTRATION/CODE_REPAIRS/各window审计与SUMMARY/PLANNING留存。']
 (R/'多窗口方差pilot报告.md').write_text('\n'.join(lines),encoding='utf-8')
 print('PILOT_REPORT_COMPLETE',stage,v['SD_m'],v['SD_CI95_m'],sizing,flush=True)
if __name__=='__main__':main(int(sys.argv[1]))
