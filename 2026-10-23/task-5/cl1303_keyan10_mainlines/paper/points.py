"""CL1303. Existing releasable aggregates only. No sample reconstruction or new interval."""
from pathlib import Path
import sys,math,statistics,json
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'work'))
from context3 import data,identify,sha,doc,row,tab
mu=statistics.mean
ids=['2026100'+i for i in '678']
checks=[('对账','左','右','绝对差')]
def same(k,a,b):
    assert math.isfinite(a) and math.isfinite(b) and abs(a-b)<1e-10,k
    checks.append((k,a,b,abs(a-b)))
def write(n,t):tab('paper/'+n+'.tsv',t)
a=data('I17')
w=json.loads(row('I18',5))
n=data('I20')['tables']
o=data('I26')
r=data('I27')
d=data('I28')
assert a['census']['passing']==list(map(int,ids)) and a['thresholds']['n']==5858 and w['pool']['passing']==3
assert all(sha(identify(i))==doc(j)[1].split()[-1] and doc(j)[-1]=='RESULT: PASS' for i,j in [('I19','I23'),('S15','S16')])
W='WOMD'
H='nuPlan held-out'
C0,N0,S0='C-med - S0','N6 - S0','S - S0'
g=['N6-C-med','S-N6','S-C-med']
e=a['endpoints']
t=a['arms_pooled']
b=[('域','系统','读数','mm','带1','下1','上1','带2','下2','上2','登记状态或与0位置','原始键')]
def ab(y):
    return [y[j] for j in ['low','high']]
def record(k,q,y,ref):
    assert y['cluster']['usable'] and y['day']['usable']
    p=y['point']
    lo,hi=ab(y['day'])
    l,h=ab(y['cluster'])
    b.append([H,k,q,p,'名义98.75%日',lo,hi,'名义98.75%聚类',l,h,'0位置(日/聚) '+' / '.join('下' if mn>0 else '上' if mx<0 else '内' for mn,mx in [(lo,hi),(l,h)]),ref])
    return p
for k,y in [('C-eval-S0',t['C-eval-S0']),*e.items()]:
    b.append([W,'pool',k,y['point'],'95%',*y['A95'],'AF原旁列' if 'AF' in y else '—',*y.get('AF',['—','—']),y.get('state','描述')+'/'+y.get('AF_state','—'),'I17:255,524-588'])
for k in ids+['average']:
    for q in g:record(k,q,n[q][k],'I20:1 tables')
    for q,y in d['bands'].items():record(k,q,y[k],'I28:1 bands')
c=t['C-eval-S0']['point']
y,x,z=[e[m]['point'] for m in ['W4','W2','W1']]
same('W4',y,t['N6-C-eval']['point'])
same('W1',z,t['S(F0)-C-eval']['point'])
same('W1=W4+W2',z,y+x)
header=['模型','域','通过','支持与权重','C','c=C−S0','y=N6−C','x=S−N6','N6−S0','S−S0','z=S−C','(c+y)/(c+z)','y/z','c/(c+z)','y/(c+z)','x/(c+z)','x/z','Δ','不确定性与来源']
main=[header]
per=[['系统']+header[1:]]
def mainrow(label,q,sup,cal,vals,delta,note):
    c,y,x,n0,s0,z=vals
    same(label+' N0',c+y,n0)
    same(label+' S0',n0+x,s0)
    same(label+' C',s0-c,z)
    assert s0>0 and z>0
    return [label,q,3 if label=='AutoBot' else 1,sup,cal,*vals,n0/s0,y/z,c/s0,y/s0,x/s0,x/z,delta,note]
main.append(mainrow('AutoBot',W,'5858 scenarios, within-scenario system mean','C-eval',[c,y,x,c+y,c+z,z],a['thresholds']['delta_W_mm'],'I17:255,524–588,1923. c描述95%，W4/W2/W1见BANDS。总量独推及比例仅点'))
for k in ids+['average']:
    ys,xs,zs=[n[t0][k]['point'] for t0 in g]
    if k=='average':
        for arm in g:same(arm,n[arm][k]['point'],mu(n[arm][i]['point'] for i in ids))
        vals=o[k]
        for m in vals:same(m,vals[m],mu(o['systems'][i][m]['value'] for i in ids))
    else:
        vals={m:j['value'] for m,j in o['systems'][k].items()}
        assert all((j['windows'],j['recordings'],j['days'])==(4817,243,243) for j in o['systems'][k].values())
    (main if k=='average' else per).append(mainrow('AutoBot' if k=='average' else k,H,'4817 windows / 243 recordings / 243 days, nested equal','C-med',[vals[C0],ys,xs,vals[N0],vals[S0],zs],n[g[0]][k]['interpretation'][1]['reference'],'I20:1 tables + I26:1 O11。O11总量与比例仅点，其余见BANDS'))
for model in ['Wayformer','MTR','DenseTNT','NDPNet']:
    for site in [W,H]:main.append([model,site]+['NA']*(len(header)-3)+['范围占位。须有效同支持正式汇总，不表示已承诺运行'])
dist=[['域','系统','对比','分组依据','S出手A数','G数','π','σ','全体净','出手部分净贡献','组G净贡献','A去G贡献','A外贡献','V','全体正部下界','全体负部绝对量下界','备注']]
rates=[['域','系统','对比','出手定义','出手数','总体','原始率','登记权重出手率','原始零率下界','加权零率下界','组内条件均值mm','条件均值分子','原始/加权中位数可定性']]
def rate(site,k,arm,s,m,p,net,mask='自身',other=None):
    zero=max(data('S21')['L0_windows']/m if site==H else 0,1-s/m-(other['raw_rate'] if other else 0))
    wz=max(0,1-p-(other['day_equal_rate'] if other else 0))
    rates.append([site,k,arm,mask,s,m,s/m,p,zero,wz,net/p,net,'均为0' if min(zero,wz)>.5 else '未定'])
def group(site,k,arm,gg,act,gs,pi,sg,net,sub,h,v):
    part=[h,sub-h]
    outside='NA'
    if net!='NA':
        outside=net-sub
        part.append(outside)
    if sg!='逐颗':same(site+k+arm+gg,v,h-sg*sub)
    dist.append([site,k,arm,gg,act,gs,pi,sg,net,sub,h,sub-h,outside,v,sum(max(i,0) for i in part),sum(max(-i,0) for i in part),'异掩码，先逐系统分组。A外未知则下界仅用A内'])
for k in ids+['pool']:
    q=w['seeds'][k] if k!='pool' else w[k]
    assert q['violations']==0 and not q['A']['suppressed'] and not q['G']['suppressed']
    for idx,arm in enumerate(['S-C','S-N6']):
        ca=q['A']['contribution'][idx]
        h=q['G']['contribution'][idx]
        v=q['V'][idx]
        for title,item in [('C_A',ca),('V',v)]:
            b.append([W,k,title+' '+arm,item['point'],'描述95%',*item['A95'],'—','—','—','见05正净贡献前置门槛','I18:5'])
        net=ca['point'] if idx==0 else x if k=='pool' else 'NA'
        group(W,k,arm,'D′',q['A']['support'],q['G']['support'],q.get('pi','逐颗'),q.get('sigma','逐颗'),net,ca['point'],h,v['point'])
        if idx==0 and k!='pool':
            rate(W,k,arm,q['A']['support'],5858,q['A']['support']/5858,net)
        if k=='pool':
            same('W pooled G '+arm,h,mu(w['seeds'][s]['G']['contribution'][idx] for s in ids))
            same('W pooled A '+arm,ca['point'],mu(w['seeds'][s]['A']['contribution'][idx]['point'] for s in ids))
same('W A contribution all',z,w['pool']['A']['contribution'][0]['point'])
for k in ids:
    u=d['systems'][k]
    assert not any(u['violations'].values()) and u['A']['windows']==r[k]['S']['acted']
    for name,gg,arm,index in [('V_prime','D′','S-C',2),('V_double','D″','S-N6',1),('V','D′','S-N6',1)]:
        j=u['groups'][name]
        net=n[g[index]][k]['point']
        same(k+name+' A',j['acted_U'],net if index==2 else u['C_x'])
        group(H,k,arm,gg,u['A']['windows'],j['counts']['windows'],j['pi'],j['sigma'],net,j['acted_U'],j['group_U'],j['V'])
    for arm,zarm,index in [('S-C','S',2),('N6-C','N6',0),('S-N6','S',1)]:
        j=r[k][zarm]
        rate(H,k,arm,j['acted'],j['windows'],j['day_equal_rate'],u['C_x'] if index==1 else n[g[index]][k]['point'],zarm,r[k]['N6'] if index==1 else None)
for name,gg,arm,index in [('V_prime','D′','S-C',2),('V_double','D″','S-N6',1),('V','D′','S-N6',1)]:
    j=d['three_system_descriptions'][name]
    q=[d['systems'][k]['groups'][name] for k in ids]
    vals=[mu(v[p] for v in q) for p in ['acted_U','group_U','V']]
    same(name+' G',j['group_U'],vals[1])
    if name!='V':same(name+' V',d['bands'][name]['average']['point'],vals[2])
    group(H,'average',arm,gg,'逐颗','逐颗','逐颗','逐颗',n[g[index]]['average']['point'],*vals)
aux=[['域','汇总','层或菜单','N6-C或ρ','S-N6','注']]
for k,j in data('S17').items():
    z0=j['values']['average']
    aux.append([H,'Q9',k,z0['N6 - C-med'],z0['S - N6'],str(j['kept'])+' S17:1'])
for label,table in [('速度',{s:j['average'] for s,j in data('S18')['bands'].items()})]+[(l,data('S19')[l]['average_same_name_cells']) for l in ('P_diff','actual_J')]:
    for s,j in table.items():
        aux.append([H,label,s,j['N6 - C-med'],j['S - N6'],'S18/19:1 同名格各按本格权重。actual_J按结果分层，仅作描述'])
rho=data('S20')
for h,m in [('H','swap'),('H_nat','native')]:
    rr=mu(rho[k][h]['ratio']['theta'] for k in ids)
    same(h,rr,rho['average_points'][h]['ratio']['theta'])
    rw=a['12a'][m+'|donor']
    same(m,rw['pooled_mean_of_ratios'],mu(i['point'] for i in rw['per_seed'].values()))
    aux.extend([[H,'ρ',m,rr,'—','S20:1 系统点均值。补充平均带禁用'],[W,'ρ',m,rw['pooled_mean_of_ratios'],'—','I17:40,158 逐颗比值均值']])
for f,rows in [('BOTH',main),('BANDS',b),('DETAIL',per),('MEANS',rates),('DISPLACEMENT',dist),('CONCENTRATION',aux),('CHECKS',checks)]:
    write(f,rows)
    print(f,len(rows)-1)
print('max arithmetic discrepancy',max(x[-1] for x in checks[1:]))
