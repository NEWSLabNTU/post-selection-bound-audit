from checkdoc24 import *
import datetime
num=P/'dense/numeric_r3'
core=next(num.rglob('cl298_core.py'))
assert h(core)=='a197e7db61ed39fbb4892c5fd5087c33bb7f90d49deda76b003ea8ae34772fc6'
for i,s in [(9714,'e9/event/timing241.sh'),(9715,'e9/fault_admin241.sh'),(9716,None)]:
 m=json.loads(t(log(i,'meta.json')))
 assert m['rc']==0 and h(log(i))==m['stdout_sha256'] and h(P/'hp/install_coord24.sh' if s is None else d/s)==m['request_sha256']
assert h(log(9715))=='03f7569936c9a10f33a35bb8c4f7f65def2d9f638127cab1103837a5c5eb3bcd'
a=json.loads(t(log(9715)))
assert a['session']==h(d/'e9/event/stage241.json') and a['pid']==504880
assert a['fault'][0]=='ResourceStop' and a['fault'][2][-1]==['cl298_core.py','rss_check',65]
assert a['exit'][0]==1 and a['fault'][1]<a['exit'][1]<a['at_ns']
assert all(a['steps'][x]==dict(present=False,done=False) for x in ('budget-close','decision-time','returned'))
assert a['restricted']==dict(count=4,steps=['reserve-2026100'+s for s in '678']+['start'])
ops=['open']+['full-scan']*3+['open','private-consumption','table-validated']*3
assert a['journal']==dict(count=13,steps=sorted(f'{i}-{v}' for i,v in enumerate(ops)))
for line in t(log(9716)).splitlines()[1:]:
 if not line.strip():continue
 name,n,pin=line.split()
 f={'original24.py':w/'operator24/schedule24/original24.py','coordinator24.py':T/'cl1324_hp_origin/parent24/coordinator24.py','wf_commit24.py':P/'hp/wf_commit24.py'}[name]
 assert int(n)==f.stat().st_size and pin==h(f)
print('E9 failed before accepted timing, 13 and 4 markers. Coordinator sources 3/3.')
pcs.update(TIM=log(9714),TIMM=log(9714,'meta.json'),ERR=log(9715),ERRM=log(9715,'meta.json'),CR=core,CAP=num/'k6r3/capture19.py',AUT=P/'dense/authority24_r2.py',BNK=num/'k6r3/bank19.py',CL298=T/'cl298_womd_one_forward_port/DISPATCH_CODEX_WRITE_SPEC_CL298.md',HSN=log(9716),HSM=log(9716,'meta.json'),TC=B/'terminal24.py',ERRP=d/'e9/fault_admin241.sh')
halt="""
**首个零档中断，未获得可用于预算的 t，未进入余下 106 组。** {TIM ERR TC BR}
- 11:11:48.997，首组在拟合的校准表步骤后触发 ResourceStop，11:11:49.992 外层记录 PID 504880 退出 1。{ERR ERRM CR CAP}
- 11:11:50 首次计时查询返回故障但未见外层退出，11:13:04 独立核到真实退出，查询本身的退出 0 不代表 K6 通过。{TIM TIMM ERR ERRM}
- 原端 13 个步骤含三次全扫和三次私表消费、验证，受限区仅见启动和三颗预记，未见组收货、预算决定或正式收尾。{ERR TC ERRP}
- 这次调用在 score_ext 第 177 行、该次 Ridge 拟合前停下，rss_check 第 65 行表明进程常驻内存超过 12 GiB。{CR ERR CAP}
- 回执未给精确峰值、具体种子与视图，也不能认定整机内存耗尽、数值错误或正控信号不足。{CR ERR ERRP}
- 70 GiB 是作业准入要求，旧函数另有进程内检查，我方在发令前漏核了这两处限制的衔接。{AUT CR MEM}
- 保留原号、原验收、切源和本次故障，不重开，不重发，不将合成目标当作真实读数。{O9 ERR FIVE ACT}
"""
