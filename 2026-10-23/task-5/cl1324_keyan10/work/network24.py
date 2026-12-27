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
pcs.update(PREV=P/'SUMMARY_CL1324_r2.md',OWNER=P/'OWNER_E9_A02.txt',CA=event/'cached241.json',DE=event/'detach241.json',TM=event/'timing241.sh',INT=log(9726,'request.txt'),LIV=log(9727),LVM=log(9727,'meta.json'),OUT=log(9728),OUTM=log(9728,'meta.json'),VFY=B/'network24.py',RUNNER=event.parent/'worker24.py',BUDGET=n2/'budget21_r2.py',SERIES=n2/'k6r3/series19.py',SCHED=B/'rv78_24.txt',GRANT=P/'dense/grant_a02.json')
part="""
## 复联核对，12 月 18 日台北时间 {OWNER PREV}
- 11:34:25，241 独立接管 a02。11:41:41 初始化完成，I 为 615.419642186 秒，至此进程峰值 10.008 GiB。{PREV CA DE}
- #9726 仅核到请求文件，与原脚本换行归一后相同，原查询的退出状态未知，未重放。{INT TM VFY}
- 12:26:57，#9727 核到原进程 531296 在运行，常驻内存 16.757 GiB，当时累计峰值 19.560 GiB。{LIV LVM VFY}
- 13:38:19，#9728 的前台等待达到 4,200 秒上限，未见决定、预算收口、正常返回、外层退出或终态故障记录。{OUT OUTM}
- 本次行政查询退出 0 只说明查询本身完成，首个零档须等独算及组回执才完成计时。{OUT OUTM SERIES BUDGET}
"""
