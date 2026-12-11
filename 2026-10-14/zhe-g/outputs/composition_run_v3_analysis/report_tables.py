"""Builds tables 1-5 of REPORT_Q1_composition_control.md from the frozen analysis outputs.

Usage:
    python report_tables.py <analysis_dir> <out_md>

<analysis_dir> is composition_run_v3_analysis/server/analysis (holding SF_main, SF_swap, WF_main, WF_swap).
Only reads cells.csv and M1.csv. Formatting only; no statistic is recomputed.
"""
import sys
import csv, json
from pathlib import Path
A=Path(sys.argv[1])
PARTS=['SF_main','SF_swap','WF_main','WF_swap']; PN={'SF_main':'SF 主','SF_swap':'SF 互换','WF_main':'WF 主','WF_swap':'WF 互换'}
MN={'top1':'Top-1 ADE','minADE6':'minADE@6'}
cells={p:list(csv.DictReader(open(A/p/'cells.csv'))) for p in PARTS}
M1={p:list(csv.DictReader(open(A/p/'M1.csv'))) for p in PARTS}
def get(p,m,fam,cell,w,q,src=None):
    src=src or cells
    r=[c for c in src[p] if c['metric']==m and c['family']==fam and c['cell']==cell and c['weighting']==w and c['quantity']==q]
    assert len(r)==1,(p,m,fam,cell,w,q); return r[0]
def mets(p): return ['top1'] if p.startswith('SF') else ['top1','minADE6']
def n(x,d=2):
    if x in ('',None): return '—'
    return f'{float(x):.{d}f}'
def pct(x,d=2):
    if x in ('',None): return '—'
    return f'{100*float(x):.{d}f}%'
def ci(r,d=3,scale=1.0,keys=('ci_low','ci_high'),suf=''):
    lo,hi=r[keys[0]],r[keys[1]]
    if lo in ('',None): return '（无区间）'
    return f'[{float(lo)*scale:.{d}f}{suf}, {float(hi)*scale:.{d}f}{suf}]'
out=[]
# Table 1 main
out.append('#### 表 1　主口径与副口径：事后收益、差额与比值\n')
out.append('| 份 | 指标 | 加权 | 窗口/recording | B_real (mm) | B_donor (mm) | ΔB (mm) [95% 自助区间] | ΔB / 基线 ADE | ρ_don [95% 自助区间] | ρ 的 t 区间 | ρ 的 recording 重抽区间 | G_c / G_eff / 最大组占比（ρ） |')
out.append('|---|---|---|---|---:|---:|---|---|---|---|---|---|')
for p in PARTS:
    for m in mets(p):
        for w,wn in [('recording','recording 等权（主）'),('window','窗口等权（副）')]:
            br=get(p,m,'main','all',w,'B_real'); bd=get(p,m,'main','all',w,'B_donor'); db=get(p,m,'main','all',w,'Delta_B'); dr=get(p,m,'main','all',w,'Delta_B_relative'); rho=get(p,m,'main','all',w,'rho_donor')
            out.append(f"| {PN[p]} | {MN[m]} | {wn} | {rho['n_windows']}/{rho['n_recordings']} | {n(br['point'],1)} | {n(bd['point'],1)} | {n(db['point'],2)} {ci(db,2)} | {pct(dr['point'],3)} {ci(dr,3,100,suf='%')} | {n(rho['point'],4)} {ci(rho,4)} | {ci(rho,4,keys=('t_ci_low','t_ci_high'))} | {ci(rho,4,keys=('recording_boot_ci_low','recording_boot_ci_high'))} | {rho['G_c']} / {n(rho['G_eff'],1)} / {pct(rho['max_group_share'],1)} |")
out.append('\n注：ΔB > 0、ρ_don < 1 表示本场景候选的事后收益更大。区间均为以供体库 D 为条件的描述性区间。基线 ADE（recording 等权）：SF 主 512.7 mm、SF 互换 537.9 mm、WF 主 930.8 mm（minADE@6 432.8 mm）、WF 互换 992.3 mm（minADE@6 458.1 mm）。\n')
# Table 2 G1 fixedM
out.append('#### 表 2　其他搜索次数口径（recording 等权）：ρ_don [95% 自助区间]，括号外为合格窗口数\n')
out.append('| 份 | 指标 | G1（全部配对动作取最大） | M = 8 | M = 16 | M = 32 | M = 64 |')
out.append('|---|---|---|---|---|---|---|')
for p in PARTS:
    for m in mets(p):
        row=[]
        for fam,cell in [('G1','all'),('fixedM','8'),('fixedM','16'),('fixedM','32'),('fixedM','64')]:
            r=get(p,m,fam,cell,'recording','rho_donor'); row.append(f"{n(r['point'],3)} {ci(r,3)}，{r['n_windows']}")
        out.append(f"| {PN[p]} | {MN[m]} | "+' | '.join(row)+' |')
# Table 3 M1
out.append('\n#### 表 3　单次动作（M = 1）收益分布，recording 等权（mm；P(D>0) 为比例）\n')
out.append('| 份 | 指标 | 动作数 | 均值 D：本场景 / 供体 | P(D>0)：本场景 / 供体 | 正部均值：本场景 / 供体 | P90：本场景 / 供体 | P99：本场景 / 供体 | 正部均值之差 [区间] | P90 之差 [区间] |')
out.append('|---|---|---:|---|---|---|---|---|---|---|')
for p in PARTS:
    for m in mets(p):
        g=lambda q: get(p,m,'main','all','recording',q,M1)
        out.append(f"| {PN[p]} | {MN[m]} | {g('real_signed')['n_actions']} | {n(g('real_signed')['point'],1)} / {n(g('donor_signed')['point'],1)} | {n(g('real_P_pos')['point'],3)} / {n(g('donor_P_pos')['point'],3)} | {n(g('real_positive_mean')['point'],1)} / {n(g('donor_positive_mean')['point'],1)} | {n(g('real_P90')['point'],1)} / {n(g('donor_P90')['point'],1)} | {n(g('real_P99')['point'],0)} / {n(g('donor_P99')['point'],0)} | {n(g('paired_difference_positive_mean')['point'],2)} {ci(g('paired_difference_positive_mean'),2)} | {n(g('paired_difference_P90')['point'],2)} {ci(g('paired_difference_P90'),2)} |")
# Table 4 type/city/city_type
out.append('\n#### 表 4　按候选类型、城市与城市×类型分组（recording 等权，ρ_don [95% 自助区间]；格内预算 min(64, 格内动作数)）\n')
out.append('| 份 | 指标 | 分组 | 格 | 窗口 | G_c | ρ_don | ΔB / 基线 ADE |')
out.append('|---|---|---|---|---:|---:|---|---|')
for p in PARTS:
    for m in mets(p):
        for fam,fn in [('type','类型'),('city','城市'),('city_type','城市×类型')]:
            labels=sorted({c['cell'] for c in cells[p] if c['family']==fam and c['metric']==m})
            for lab in labels:
                r=get(p,m,fam,lab,'recording','rho_donor'); d=get(p,m,fam,lab,'recording','Delta_B_relative')
                flag=' ⚠' if (p.endswith('swap') and lab=='us-ma-boston|pedestrian') else ''
                out.append(f"| {PN[p]} | {MN[m]} | {fn} | {lab.replace('|','·')}{flag} | {r['n_windows']} | {r['G_c']} | {n(r['point'],3)} {ci(r,3)} | {pct(d['point'],3)} {ci(d,3,100,suf='%')} |")
out.append('\n⚠ 互换分析中 us-ma-boston·行人一层未通过判据 (c)（平均速度 SMD：SF −0.406，WF −0.390），按第十一版标注。窗口或支持组过少、有自助样本不可计算的格不给区间（"无区间"），只作计数参考。\n')
# Table 5 truncation and ranges
out.append('#### 表 5　截断程度（N − K）分组与换出名次、换入十分位分组的范围（recording 等权）\n')
out.append('| 份 | 指标 | 截断程度：ρ_don [区间]，窗口数 | 换出名次各格 ρ 点估计范围（区间不含 1 的格） | 换入十分位各格 ρ 点估计范围（区间不含 1 的格） |')
out.append('|---|---|---|---|---|')
for p in PARTS:
    for m in mets(p):
        tr=[]
        for lab in ['1-5','6-10','11-20','21-40','41+']:
            r=get(p,m,'truncation',lab,'recording','rho_donor'); tr.append(f"{lab}: {n(r['point'],3)} {ci(r,3)}，{r['n_windows']}")
        rng=[]
        for fam in ['out_rank','in_decile']:
            labs=sorted({c['cell'] for c in cells[p] if c['family']==fam and c['metric']==m},key=lambda s:int(s))
            pts=[];ex=[]
            for lab in labs:
                r=get(p,m,fam,lab,'recording','rho_donor')
                if r['point'] in ('',None): continue
                pts.append(float(r['point']))
                if r['ci_low'] not in ('',None) and (float(r['ci_low'])>1 or float(r['ci_high'])<1): ex.append(f"{lab}: {float(r['point']):.3f} {ci(r,3)}")
            rng.append(f"{min(pts):.3f}–{max(pts):.3f}（{len(pts)} 格{'；' + '；'.join(ex) if ex else '；无'}）")
        out.append(f"| {PN[p]} | {MN[m]} | "+'<br>'.join(tr)+f" | {rng[0]} | {rng[1]} |")
Path(sys.argv[2]).write_text('\n'.join(out)+'\n',encoding='utf-8')
print('wrote',sys.argv[2])
