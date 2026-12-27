from checkdoc24 import *
pcs.update(TAB='AUTOBOT_MAIN.tsv',SW='AUTOBOT_SWINGS.tsv',AP=B/'rhpnext24.txt',P24='paper24.py',CP=B/'compile24.py',RO=p23/'paper_routes23.py',HIST=q(30).with_name('REPORT_TABLE_r2.md'),
 DT=rec/'cl1324_bytes',DR=log(9688),DS=rec/'cl1324_r3close',DI=log(9689),FAULT=log(9690),AC='OWNER_ACCEPT24.txt',FIX=d/'receipt_bytes24.py',HOLD=B/'DT24_disposition.txt',PN=rec/'cl1324_pane',INC=B/'incident.txt',
 ETA=B/'forecast24.txt',EC=B/'forecast24_r2.py',FIVE=log(9697),ACT=log(9700),O9='OWNER_E9_24.txt',REQ='REQUEST_DENSE_CL1324.md',RV=B/'rv44_24.txt',TT='dense/t1_receiver24.py',TE=mt/'cl1324_mt/t1_later/LAYOUT.tsv',TR=B/'mt41_24.txt',
 WA=log(9691),WB=log(9701),WC=log(9703),WD=log(9704),WE=log(9705),WF=B/'wf40_24.txt',WP=B/'wf22_24.txt',WH=B/'rhp10_24.txt',OP='PC_OFF_241.txt',HP='OWNER_HP24.txt',HI=log(9684),HS=log(9706),HR=B/'mt43_24.txt',HL=B/'cl47_24.txt',HPLAN=B/'cl28_24.txt',HC=B/'combo24.txt',
 MM=log(9692),MA=mt/'cl1311_mtr139_r2/collect07c1312013.out',MB=mt/'cl1324_mt/handoff139/handoff.out',MC=B/'mt19_24.txt',ME=mt/'cl1324_mt/custody139/CUSTODY_R2.md',MF=B/'mtfirst24.txt',MPLAN=mt/'cl1324_mt/fitted/INTERFACE.md',MEM=log(9698),LIMIT=log(9699),DEP=log(9702),DDEP=rec/'cl1324_deps118')
body="""## 论文读数，三秒首选 ADE，毫米 {TAB SW Q29}
**AutoBot WOMD 的 S 相对 N6 净改善 1.209，原 95% 配对区间为 [−0.573, 3.070]，跨零，维持未定。** {TAB Q30 AP}
同一支持上，冻结校准相对原生改善 6.536，在此基础上，同信息输出修正 N6 改善 15.406，换对象 S 改善 16.615。{TAB HIST}
按同一顺序给出三颗等权或原合格汇总，逐颗点值、两种原带及未列原因见 AUTOBOT_MAIN.tsv，空格未补零，算术和未借用分量区间。{TAB AP CP}
| 域 | B | W3 | B−W3 | W4 | B＋W4 | W2 | W1 | B＋W1 | 依据 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| WOMD | 6.536 | 6.821 | −0.285 | 15.406 | 21.942 | 1.209 | 16.615 | 23.151 | {TAB HIST} |
| nuPlan 既有留出 | 14.264 | 未设 | 未设 | 2.530 | 16.794 | 3.794 | 6.324 | 20.588 | {TAB HIST} |

nuPlan 既有留出 W2 的名义 98.75% 日带 [1.981, 5.607]、聚类带 [1.755, 5.833] 都在零上方，多对象 HP07 仍无新增读数。{TAB HC HS}
**为什么 WOMD 净值这么小** {SW Q31}
| 颗 | 相对 N6 正贡献 | 反向损失 | 平均绝对变化 | 净多改善 | 净少损失 | 相对事后二选一正贡献 | 反向损失 | R | 依据 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
"""
import csv
for a in csv.DictReader(t(P/'AUTOBOT_SWINGS.tsv').splitlines(),delimiter='\t'):
 vals=[float(a[k+'_mm']) for k in ('N6_positive','N6_negative','N6_abs','net_improve','net_avoid','oracle_positive','oracle_negative','R')]
 pp,nn,ab,ni,na,px,nx,r=vals
 assert max(abs(pp+nn-ab),abs(pp-nn-ni-na),abs(pp-nn-float(a['W2_mm'])),abs(px-nx-r))<1e-9
 body+='| '+a['member']+' | '+' | '.join('%.3f'%x for x in vals)+' | {SW Q29 AP} |\n'
body+="""
贡献按全部场景原权重计算，正向 27.819 与反向 26.611 高度抵消，各列独立舍入。{SW Q35}
三颗中各有场景同时胜过校准与 N6，但相对每窗事后取优的平均差均为负，无法据此断言能提前找出这些场景，或优于随机替换。{SW Q31 F}
07 净多改善为负，08 净少损失为负，贡献比例不支持稳定机制结论。{SW Q29}
AUTOBOT_SWINGS.tsv 保留四项、两项反向代价和负值，仅对既有汇总做描述运算，不重开逐窗旧表，不增加重抽或外推到五模型。{CP P24 AP Q29 F}

## DenseTNT WOMD 实收及启用，12 月 18 日台北 {F Q6}
- 07 在 02:41:03 合并旧前缀与补窗验收，08 采用两盘整窗，08:24:00 验收，06 沿原实收，118 保留 60 帧，241 收前 30 帧及原分数和身份。{Q6 F Q11 DS DI}
- 首颗 06 于 09:45:16 开始，09:52:04 发完，145 个数据密文包共 9,678,245,617 B，含控制共 147 包 9,678,246,707 B，241 逻辑 9,676,711,982 B，09:52:59 已独立回读并确认。{DT DR ASS ETA}
- 含发布约 23.746 MB/s，计至签收约 20.885 MB/s，均为十进制。三颗签收一致，约 10:07 双端结束。{EC ETA DS DI ASS DT DR}
- 09:35 原预备超时，未签发，旧子进程退出原因未查明，保留超时证据。{PN HOLD}
- 首次联合提交时，我方中转脚本对四个纳秒整数造成 −41、−101、+9、−21 ns 的舍入，原函数前锁停。{ASS FAULT}
- 依专项批准保留 #9690 和故障锁，用原回执无损核验，未加容差、重传或重读研究件，10:14:28 首次联合验收通过，后续中转改用原始字节。{AC A FIX ASS DS DI}
- 10:17:12 B4 无标签重绑和独算内外退出 0，10:24:56 B5 原证核齐 13/13、三颗齐全，10:38:42 在 241 另行启用统一 B，选源以同源可比性为据。{FOUR FIVE ACT PRELOCK O9}
- 241 10:29:53 可用 122,369,945,600 B，24 个逻辑 CPU，负载 2.29/2.17/2.33，无交换，内存过量分配模式 0。{MEM LIMIT}
- K6 预留 70 GiB，Wayformer 预留 24 GiB，按快照另余约 21.44 GB，随有效余量复核，HP07 峰值错开。{MEM WP HPLAN O9}
- 两端原 Python 环境保留 NumPy 2.2.6，按摘要定位已有系统加密库。故障注入改为与实用重抽行、实际训练排除掩码对照，在同组检查单项改错。{DEP DDEP RV}
"""
