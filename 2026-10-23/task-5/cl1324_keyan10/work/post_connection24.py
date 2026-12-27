from reconnect_a02 import audit,ev,ident,local,load_admin,event
from checkdoc24 import *
audit()
a=load_admin(9727,'a02_reconcile241.sh')
b=load_admin(9728,'a02_final241.sh')
assert h(log(9726,'request.txt'))=='66f78bd6822519e11076924dd3529560ffe0a24ac3158d39c548c6ea00fd3892'
assert t(log(9726,'request.txt'))==t(event/'timing241.sh')
assert a['pins']['session']==ident(ev('stage241')) and a['pins']['go']==ident(ev('issue'))
assert all(a['pins'][k]==v for k,v in b['pins'].items()) and a['pid']==b['pid']==531296
assert a['pins']['cpu-independent']==ident(ev('detach241')) and a['cache']==ev('cached241')['cache']
assert a['live']['state']=='R' and a['live']['kib']==dict(VmRSS=17571136,VmHWM=20510436)
assert b['status']=='unconfirmed' and not b['pending'] and 'decision-time' in b['absent']
assert h(log(9728))=='b8cd377d3328347919ecb2831eacfbd291010106737c40c3fba09c779eb3a3fe'
assert h(log(9727))=='c3b4d02d9469c1962e1cfa13564e4cab734224b55c1b051f6757834039e18313'
n2=P/'dense/numeric_a02_r2'
pcs.update(PREV=P/'SUMMARY_CL1324_r2.md',OWNER=P/'OWNER_E9_A02.txt',CA=event/'cached241.json',DE=event/'detach241.json',TM=event/'timing241.sh',INT=log(9726,'request.txt'),LIV=log(9727),LVM=log(9727,'meta.json'),OUT=log(9728),OUTM=log(9728,'meta.json'),VFY=B/'post_connection24.py',RUNNER=event.parent/'worker24.py',BUDGET=n2/'budget21_r2.py',SERIES=n2/'k6r3/series19.py',SCHED=B/'rv78_24.txt',GRANT=P/'dense/grant_a02.json')
part="""
## 复联核对，12 月 18 日台北时间 {OWNER PREV}
- 11:34:25，241 独立接管 a02{DE}。11:41:41 初始化完成，I 为 615.419642186 秒，至此进程峰值 10.008 GiB。{PREV CA DE}
- #9726 仅核到请求文件，与原脚本换行归一后相同，原查询的退出状态未知，未重放。{INT TM VFY}
- 12:26:57，#9727 核到原进程 531296 在运行，常驻内存 16.757 GiB，当时累计峰值 19.560 GiB。{LIV LVM VFY}
- 13:38:19，#9728 的前台等待达到 4,200 秒上限，未见决定、预算收口、正常返回、外层退出或终态故障记录。{OUT OUTM}
- 本次行政查询退出 0 只说明查询本身完成，首个零档须等独算及组回执才完成计时。{OUT OUTM SERIES BUDGET}
"""
z=load_admin(9729,'a02_resources241.sh')
assert z['pins']==b['pins'] and z['pid']==b['pid'] and z['outer_pid']==b['outer_pid']
assert z['status']=='observed' and h(log(9729))=='6e160cb65c906fef0194c7352f4cf2322f98fcbbeddf764ee47ab9ec0f6541d0'
p,q2=z['samples']
assert all(x['state']=='R' and x['start_ticks']==p['start_ticks'] and x['effective_available_B']-x['after_WF_reserve_B']==24*2**30 for x in (p,q2))
cpu=(q2['utime_ticks']+q2['stime_ticks']-p['utime_ticks']-p['stime_ticks'])/z['clock_hz']
span=(q2['tick_ns']-p['tick_ns'])/1e9
assert span==z['interval_s'] and cpu==53.34 and p['at_ns']>b['at_ns']
assert (q2['kib']['VmHWM'],q2['kib']['VmRSS'])==(20620820,17810028)
cap=(172800-7200-a['cache']['init_seconds'])/133.5
assert 1235.839<cap<1235.840
pcs.update(NEW=log(9729),NEWM=log(9729,'meta.json'),CHK=B/'post_connection24.py',CALA=d/'a02_resources241.sh',EXA=d/'a02_final241.sh',LIVEA=d/'a02_reconcile241.sh')
name='STATUS_CL1324_E9_A02'+sys.argv[1]
body=f"""
**原号仍有 CPU 活动，完整首组 G、预算决定和最终峰值待收**。 {{NEW OUT CHK}}
本次只核验原号的行政记录及资源，未重发作业、重交私表或接触真实评分。{{LIVEA EXA CALA ONEW}}
""".replace('{LIVEA EXA CALA ONEW}','{LIVEA EXA CALA OWNER}')+part+f"""
## 进程与资源 {{NEW NEWM CALA}}
- 13:39:51 至 13:39:58，进程 531296 和父进程 531294 与原会话相符。{{NEW NEWM CHK LIV}}
- 两次状态均为 R，在 {span:.3f} 秒内用掉 {cpu:.2f} 个 CPU 秒，平均约 {cpu/span:.2f} 个逻辑核。{{NEW CHK CALA}}
- 第二次常驻内存 {q2['kib']['VmRSS']/2**20:.3f} GiB，进程累计峰值 {q2['kib']['VmHWM']:,} KiB，约 {q2['kib']['VmHWM']/2**20:.3f} GiB。{{NEW CHK}}
- 同时有效可用内存约 {q2['effective_available_B']/2**30:.3f} GiB，扣除 Wayformer 24 GiB 后约 {q2['after_WF_reserve_B']/2**30:.3f} GiB，后续 K6 需求仍要计入，维持 HP07 峰值错开。{{NEW CHK OWNER SCHED}}
- 活跃程度无法换算为完成比例，进程峰值也不包含另行封存的三份未映射缓存。{{NEW PREV CALA}}

## 预算与下一步 {{OWNER BUDGET}}
按 ceil(I + 133.5G) + 7,200 秒及 48 小时上限，G 理论上限约 {cap:.2f} 秒，另受剩余有效期及资源约束。{{CA BUDGET OWNER GRANT CHK}}
缓存就绪到 13:38:19 已过 {(b['at_ns']-a['cache']['at_ns'])/1e9:,.1f} 秒，按此时长已难在预算内完成全部 107 组，不能用墙钟间隔替代 G 或原端决定。{{OUT CA SERIES BUDGET}}
原端保留独算、组回执、预算决定与退出记录，按实际状态接收，不自动重开。{{RUNNER SERIES OWNER}}

## 现在需要负责人决定的事项 {{OWNER F}}
暂无，保留原号与资源安排，未取得完整正控验收前不发 T1。{{OWNER PREV}}
"""
build(name,'DenseTNT E9 a02 复联记录',body,pcs)
gate(name)
