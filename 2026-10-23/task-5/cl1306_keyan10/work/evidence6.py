from context6 import *
import re,json
K=3*36854*5845
plans=[('observation','n_seeds','root_free','renegade_free','planning_reserve_root','planning_reserve_renegade','roundup_per_disk','manifest_and_scratch_per_disk','B2_prediction_and_other','cap_root_rows_per_seed','cap_renegade_rows_per_seed','payload_B1','margin_before_whole_window_partition','interpretation')]
for k,i in [('SV07',15),('SV17',20)]:
 f,g=(int(row(k,j).split()[3]) for j in (i,i+1))
 for n in (3,2):
    rounding=n*5858*4095
    aux=512000000;train=K+250000000
    u=f-30000000000-rounding-aux;v=g-15000000000-rounding-aux-train
    need=3299254*n*5845
    plans.append((k+' '+row(k,1).split()[0],n,f,g,30000000000,15000000000,rounding,aux,train,u//(5845*n),v//(5845*n),need,u+v-need,'resample, not a reservation'))
    print(k,n,plans[-1][-3:-1],(plans[-1][9],plans[-1][10]))
tab('dense/SPACE.tsv',plans)
entries=[('scope','source','line','sha256','status','effect')]
for name,k,l,t,e in [
('工程','OB00','7–25,435–440','负责人方向','去除自设硬门。原签与未验证条件分列'),
('独立服务','OB00','26–39,52–62','负责人方向','无现成服务，不建平台，不用负责人个人设备方案。撤回 CL1305 首项'),
('H 及配对','AA00','117–130','承继','三颗同次 CPU 前置、独立计次与受限输出'),
('H 对接','HH40','12,14','ZA01 已接受','原端分工不变。无独立受理凭据不办实件'),
('Q6','H16','1–6','已定','分票分记，不授首次创建或开启'),
('241 B','CC18','41–43','已定，未改','独立持久签收及 O4 首成锁定'),
('候选修正','OB81','7–13','沿用勘误','撤销原候选对 DenseTNT 对数分数的概率和要求，不改变数据和口径'),
('真实操作','AA00','705–723','原范围','原作业延续，不新增权限'),
('本轮交付','OB00','445–449,481','负责人直接指示','交负责人本人，不向总表会话或其他会话发送')]:
 entries.append((name,str(identify(k).relative_to(T)),l,sha(identify(k)),t,e))
tab('DECISIONS_CL1306.tsv',entries)
# Input evidence: quote the governing wording, no payloads, raw identifiers or log bodies.
q=[('code','source','sha256','line','wording')]
for k,ranges in [('OB00',[(30,39),(62,62),(85,89),(101,103),(443,449),(481,481)]),('H16',[(1,6)]),('OB03',[(14,19)]),('A54',[(14,16),(22,25)]),('HH40',[(12,14)]),('AA00',[(119,130),(267,267),(281,281),(289,289),(705,723)]),('CC18',[(41,43)]),('CC19',[(417,417)]),('B05',[(2,8)]),('B09',[(41,45)]),('B10',[(32,35)]),('B06',[(84,93),(195,196),(340,347)]),('N25',[(3,6)]),('OB81',[(7,13)]),('CC20',[(565,574)]),('CC21',[(47,50)])]:
 p=identify(k);body=doc(k);h=sha(p)
 for a,b in ranges:
    for n in range(a,b+1):
        if body[n-1].strip():q.append((k,str(p.relative_to(T)),h,n,body[n-1].replace('\t',' ')))
tab('TRACE_CL1306.tsv',q)
print('decisions',len(entries)-1,'quotes',len(q)-1)
for k in ['OB00','OB08','OB09','SV09','SV10','OB98','CC27','CC28','CC29','OB48','CC25','WT08','OB70','OB45']:
 print(k,sha(identify(k)))
