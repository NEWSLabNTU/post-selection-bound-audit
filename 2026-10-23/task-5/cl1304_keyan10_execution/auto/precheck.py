"""Existing administrative receipts only. From T5 use python -B cl1304_keyan10_execution/auto/precheck.py"""
from pathlib import Path
import sys,re
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'work'))
from context4 import *
rows=[('对象','原责任及动作','实际历史证据','可复用范围','当前缺项')]
for j in range(3):
    k='HH'+str(13+j);s=str(20261006+j)
    fit=row(k,15).split()
    assert fit[1]=='s'+s+'.bin:' and fit[4:]==['bytes','236889','mode','400','owner','thsxw']
    assert fit[3]==row('A21',14+4*j).split()[-1]
    assert doc(k)[12:14]==['RESTORE OK','copy steps rc 0'] and row(k,16)=='DIGEST MATCH receipt handoff_sha256'
    rows.append((s+' 终拟合参数','CL449原封；留出线7b派给留出套用连接。CL999A补04为最后可证的授权复制；原件复原，副本仅套用驱动可读',k+' L9–16，HH01 L14–24，HH12 L5–10，HH02 L9–17。副本236889 B，0400，旧原件000。12月14日A21 L'+str(14+4*j)+'摘要再相合 '+fit[3],'只核现有行政件。原程序 I09 L64–128，K06 L13–25。后续CL253借用不转任','未证明本日仍存或可读。限拟签复制件，无权动原封或改权限'))
rows.extend([
('原缓存和单动作账','留出H5前提依留出线7b CL999D建于241，交留出线7b。CL253持CL1183一次准备权限','HH16 L5–12，HH17 L5,46–83。A21 L11–25,42–47，HH23 L31–34，HH21 L19。三份账及同一缓存','A25 L77–120，HH30 L249–269。旧载入器含闭域守卫，按原工具和签定白名单复用无标签函数','需获准一次只读，核原头/索引/片、动作、历史张量。不能重新构建或从H5读'),
('独立名单','上述CL999D同时生成window_attributes.csv。留出套用连接按真实配置核旧属性与缓存','HH17 L56–60,83,122；HH28 L22 495319 B，'+row('HH28',22).split()[-1]+'。HH29 L61–77,171–186,217–226','外端自读获准CSV并独立按UTF8键排序。子端经缓存与a1共同件核，分别对到4,817窗、243录制及车日，城市另核。并非独立抽样','同源不同输入路径。缺本次权限、现场独立父和实际回执。不是新拉一份名单'),
('原单换及N6','留出套用连接一次a1正式套用，交留出线7b；CL253复原未接权','HH18 L5,10,27；A49 L5–11；A21 L26–38，HH22 L23–24','A31 L44–54,112–130核S与N6。保管域仅取common、三颗system及绑定清单所需投影。无需v0L整包和供体图','A32 L168–200整体会多开。禁止照搬。限原出手、出手键和最终坐标，禁重起a1'),
('原多换','CL1183收件为交CL1178的多对象执行端，CL253承接离线接口。原组合封存于241，未见二次转移','HH04 L7,23–31、HH32 L12，A27 L5–14。MANIFEST '+row('A27',6).split()[2],'A31 L203–226及K14 L69–110。只核三颗前缀、增益、出手、原实际组合首选轨迹、最终输出及键。旧储存不能复原六路概率','只核已取得行政凭据，包内容及目录均未探查。取消随机对照及无关臂读取'),
('当前权限','CL1220与CL1264限原执行端离线准备。CL1294未放行。CL1304第665–725行新动作仅登记','HH05 L8–12，HH06 L3–8，HH07 L8–12，HH24 L7–11，HH08 L8,13–23；AA00 L95–130,665–725','身份核验与现场实际角色分开，PC管理员、执行账户、原会话均不自动成为独立签收方','先定保管分工，实际开件、计次、投影、前向、正式评分按各自授权。禁止自行补开')])
tab('auto/H_TRACE.tsv',rows)
n=3*3139908
old=sum(int(row('A21',i).split()[-1]) for i in [13,17,21]);cache=int(row('A21',25).split()[-1])
assert old==69445445520 and cache==3985589386
available=int(next(x for x in doc('SS01') if x.startswith('Mem:')).split()[-1])
a1=sum(int(row('A21',i).split()[-1]) for i in [27,34,35,36])
prior=sum(int(row('A27',i).split()[4]) for i in [11,12,13])+3*236889+a1
packed=n*(6*60*5*4+6*4+2+1+2+4)
sides=n*64
menus=3139908*30*2*8
pmax=14451*12081
cells=14451*5*5*30*2*8
compact=packed+sides+cache
pinned=prior+max(3*menus,2*menus+cells+pmax)
t=[('分项','十进制字节','GB','推导和适用范围')]
def add(k,x,q):t.append((k,x,round(x/1e9,6),q))
add('241可用量',available,'SS01 free -b 当时值，不是保留量')
add('原账三份',old,'A21 13/17/21。盘上文件字节')
add('缓存一份',cache,'A21 25。HH30 L249 np.savez未压缩，头和侧件仍有解析开销')
add('旧三份缓存情景',old+3*cache,'非RSS。若完整读入，额外复制解码数组还会重复占用')
add('共用只读缓存情景',old+cache,'不重复复制理论节省两份缓存。实际需一份不可写共享后备、独立句柄与禁止写回')
add('原数值列',packed,'A25 L81–106、HH31 L65–67。每行7233 B，含完整float32轨迹/概率、int16首选与动作列')
add('两串摘要紧凑编码',sides,'逐行2×32 B，原侧件须先核，再无损转回原小写hex。避免每行永久保留两个字符串。含摘要不可再加旧账全量')
add('组合、a1与拟合原包盘量代理',prior,'A21 L27/34–36、A27 L11–13、HH13–15 L15。压缩比未知，不能代替投影峰值')
add('三颗并行H菜单',3*menus,'K15 L40–42,109–127与K14 L87–119，首选float64的30×2；CPU检查后不再持有菜单')
add('单颗O/U菜单',2*menus,'逐颗串行GPU的两套，禁止与3套H菜单同算常驻')
add('全部最终轨迹裸坐标',cells,'5版本×5臂×14451×60个float64。含缺O的保守满额')
add('三颗通信总字节上界',pmax,'含头尾，流量并非必须常驻。以下预算容一份冗余')
add('紧凑方案已知部分及代理',compact+pinned,'原数值列+紧凑摘要+单缓存+原包代理+max(三H，两O/U+全部末坐标+传输冗余)。不含未测项')
add('未测项最多可分配的算术空间',available-compact-pinned,'未扣保留量。可用量变化即失效。原进程RSS、模型解码、CPU/GPU工作区、CUDA、沙箱与库、解压窗口、特征、私有归约、父复算、其他任务均未知')
add('若全量另存盘字节及数值解码',old+cache+packed,'确定不可按本快照共存。按窗取片，校验后释放原始缓冲，不能留双份')
tab('auto/CAPACITY.tsv',t)
print(*[t[i][:3] for i in [1,4,5,6,8,9,10,-3,-2,-1]],sep='\n')
