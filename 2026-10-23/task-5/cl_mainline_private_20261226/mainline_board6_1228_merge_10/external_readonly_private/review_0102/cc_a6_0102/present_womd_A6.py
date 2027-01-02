from pathlib import Path
import sys,json,math,hashlib
def band(r):
    q=r['A95']
    p=format(r['point'],'+.3f')
    return p+(f' [{math.floor(1000*q[0])/1000:.3f}, {math.ceil(1000*q[1])/1000:.3f}]' if q is not None else ' [未定义]')
path=Path(sys.argv[1])
x=json.loads(path.read_text(encoding='utf8'))
name=x['cell']
s=[]; add=s.append
def table(rows):
    add('| 比较，mm | 06 | 07 | 08 | 合并 |')
    add('|---|---:|---:|---:|---:|')
    for label,v in rows:
        add('| '+label+' | '+' | '.join(band(v[k]) for k in ['20261006','20261007','20261008','average'])+' |')
    add('')
add('# '+name+' WOMD · A6 读后补充（私件）\n')
add(f"原 {x['windows']:,} 个场景，三颗等权，{x['draws']:,} 次共用场景抽号。默认全场景平均，组外记零，场景配对 95% 带的端点向外取整。另列 {x['eligible']:,} 个可换场景的结果。只用原评分、无标签步长和车速。\n")
add('## 原生菜单上的换出名次\n')
w=x['strata']
add('R 沿用 S 的出手窗和换出名次，均匀换入。C 保留换入、均匀换出。A 同时均匀挑两侧。各名次对照保留 S 的门。\n')
add(f"可换窗的合法换出名次数为 {w['legal_rank_counts'][0]}，不能再细分。按换入候选数三档，切点 {w['cuts']} 归下组，再按速度 0.5、5 m/s 分三档，切点归上组。组合分层为读后描述。每颗每折沿用 CC 小组合并法，31 窗、2 个独立单位，独立单位改用场景。重抽时重新估计频率，留出的场景及其副本一起排除。\n")
for kind,title in [('rep','换出后均匀换入'),('del','同槽位只删不换')]:
    add('### '+title+'\n')
    v=x['ladder'][kind];rx=x['rank_exchange'][kind]
    lab=[('自身名次','R'),('名次均匀','A'),('自身 − 均匀','R-A'),('折内频率 − 均匀','global-A'),('自身 − 折内含自身','R-global'),('自身 − 折内留一场景','R-global_loo'),('自身 − 同候选档留一场景','R-var1'),('自身 − 同候选档及车速档留一场景','R-var12')]
    rows=[(k,v[g]['all']) for k,g in lab]+[('自身 − 跨折频率',rx['R_minus_pooled'])]
    if kind=='rep':rows.append(('R − C',x['R_minus_C']['native']['row']))
    table(rows)
    add('可换场景口径\n')
    table([(k,v[g]['replaceable']) for k,g in lab[:3]+lab[5:]])
add('## 实际策略与修正\n')
add('以 C_eval 为校准起点。只在 S 和修正的收益都非零时计算同号率。收益为零不保证轨迹相同。\n')
add('| 对手 | 同号数 / 双非零数 | 双非零占 S 出手 | S 出手且对手收益为零时 S 的全场景贡献，mm |\n|---|---:|---:|---:|')
for key in ('N6','CG(F0)'):
    c=x['S_against'][key]['pooled']
    t=c['table']; both=c['windows_both_nonzero']; total=sum(sum(d.values()) for d in t.values())
    same=sum(t[k][k] for k in ('positive','negative'))
    w0=x['S_where_arm_is_still'][key]['contribution']['S-C-med']['average']
    add(f'| {key} | {same} / {both} ({same/both:.1%}) | {both/total:.1%} | {band(w0)} |')
add('\n| 全场景合并 | 正 / 零 / 负（颗窗） | 非零四分位，mm | 正端前 1% / 10% | 负端前 1% / 10% |\n|---|---:|---:|---:|---:|')
for key in ('S-C-med','S-N6','S-CG(F0)','N6-C-med'):
    r=x['distribution'][key]['pooled']
    num=' / '.join(str(r['windows'][a]) for a in ('positive','zero','negative'))
    q=' / '.join(format(u,'+.3f') for u in r['nonzero'].values())
    tails=[' / '.join(f"{r[side][v]['share']:.1%}" for v in ('1%','10%')) for side in ('positive_end','negative_end')]
    add(f'| {key} | {num} | {q} | '+ ' | '.join(tails)+' |')
add('\n按 S 步长对同窗其余合法替换步长中位数之比，在每颗出手窗内分五等份，包含选对和选错的窗。\n')
add('| 由小到大 | S − C_eval | S − N6 | S − CG(F0) |\n|---|---:|---:|---:|')
for k,r in x['groups']['five'].items():
    add('| '+k+' | '+' | '.join(band(r['contribution'][l]['average']) for l in ('S-C-med','S-N6','S-CG(F0)'))+' |')
add('\n仅由幅度给出的必亏下界占 S 对 C_eval 的毛亏损 '+format(x['envelope']['certain_share']['average'],'.2%')+'。这是事后下界。\n')
add('## 复算依据\n')
add('原域请求沿用 B_r6 评分输入，调用 CC z1_a6_r2 的计算段与 z6_ladder 的分层、留一和合并函数，使用 WOMD 原抽号。速度来源见 b2_item4b_01.py 第 6–15、583–617 行。速度切点见 cl240_core.py 第 18、34 行。没有调用 nuPlan 的车日抽样。\n')
add('未引入另一张校准全菜单或删除步长。未接外部 nuPlan 交付表 A6-d/e，未引用两列随机重抽核对。分层结果不等于部署收益。\n')
source=path.with_name(name+'_A6_0102.withheld-request')
add('原域请求件为 '+source.name+'，SHA-256 为 '+hashlib.sha256(source.read_bytes()).hexdigest()+'。详细汇总和退出记录与本文同目录。')
path.with_suffix('.md').write_text('\n'.join(s)+'\n',encoding='utf8')
print(name,'report saved')
