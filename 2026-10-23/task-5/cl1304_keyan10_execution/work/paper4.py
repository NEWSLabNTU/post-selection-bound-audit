from context4 import *
q=data('I20')['tables']
a=[('AutoBot_nuPlan','system','mm','day_lo','day_hi','cluster_lo','cluster_hi','provenance')]
for k in ['S-W-S-system','S-W-S-recording','S-A-S','S-N6']:
 v=q[k];avg=v['average']
 assert abs(math.fsum(v[str(i)]['point']for i in range(20261006,20261009))/3-avg['point'])<1e-12
 for j,r in v.items():
    assert r['status']=='defined' and r['integrity_error'] is None
    a.append((k,j,r['point'],r['day']['low'],r['day']['high'],r['cluster']['low'],r['cluster']['high'],'I20 L1 tables; nominal 98.75%, unvalidated for these contrasts'))
tab('paper/CONTROL.tsv',a)
lines2=[r.split('\t')for r in doc("S02")]
for z in lines2[1:3]:
 c,y,x,ny,allgain,post,ratio,dirratio=map(float,z[5:13])
 assert max(abs(c+y-ny),abs(ny+x-allgain),abs(post-y-x),abs(ny/allgain-ratio),abs(y/post-dirratio))<1e-12
assert abs(q['S-N6']['average']['point']-float(lines2[2][7]))<1e-12
d=float(lines2[2][17])
assert avg['point']>d and all(0<avg[w]['low']<d<avg[w]['high'] for w in ['day','cluster'])
tab('paper/TABLE.tsv',[lines2[0]+['scope_CL1304']]+[z+['optional' if z[0] in ('NDPNet','DenseTNT') and z[1].startswith('nuPlan') else 'mainline'] for z in lines2[1:]])
assert sum(1 for z in readtsv(R/'paper/TABLE.tsv')if z['scope_CL1304']=='mainline')==8
env=[r.split('\t')for r in doc('I45')]
assert env[9][0].endswith('WOMD')
env[9][1:5]=['AutoBot 06/07/08 241，前向物理卡0/0/1，后处理241','原生产进程 Torch 未查到，复放版本禁倒填','highest，原进程其他开关据实留缺','128 实际尾批，5858 场景内先合颗']
env[9][6]+='，WW09 L2/10/18，WW10 L12'
env[9][7]='不重评；原生产版本待证'
tab('paper/ENV.tsv',env)
tab('paper/AB_WOMD_ARMS.tsv',[doc('WW09')[0].split('\t')+['source','floor_mm_only']]+[row('WW09',i+j).split('\t')+['WW09:'+str(i+j), 'production / no inferred floor' if not j else row('MM09',3+2*m-(j==2)).split('\t')[6]] for m,i in enumerate([2,10,18])for j in range(3)])
print(len(a),len(env))
