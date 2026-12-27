from append02 import *
name='SUMMARY_CL1324'+sys.argv[1]
audit02()
pcs.update(NBIN=event2/'binary-exits.json',NDET=event2/'detach241.json',NREF=event2/'transfer118.json',
 NTGT=event2/'transfer241.json',NGO=event2/'issue.json',NGR=P/'dense/grant_a02.json',
 NST=log(9722,'meta.json'),NCH=event2/'cached241.json',NTH=event2/'timing241.json')
g=json.loads(t(pcs['NGR']))
det=read02('detach241')
cache=read02('cached241')['cache']
tme=read02('timing241')
dt=tme['decision']
assert not tme['fault']
I=dt['init_seconds'];G=dt['group_seconds'];cost=dt['estimate_seconds'];at=dt['at_ns']
q=stamp02(at+int((132.5*G+7200)*10**9))
condition=dt['choice']=='full107'
def fmt(secs):
 h,r=divmod(round(secs),3600)
 m,s=divmod(r,60)
 return f'{h} 小时 {m} 分 {s} 秒'
reading=f"""
- 241 在 11:31:26 确认连接，独立接管时间为 {stamp02(det['at'])}，PID {det['pid']}。{{NST NGO NDET NVER}}
- 三颗按原序各交一次，本机仅转发密文，双向结束及两个通道退出 0，118 正常结束。{{NBIN NREF NTGT NVER}}
- 初始化完成于 {stamp02(cache['at_ns'])}，I 为 {I:.3f} 秒，进程峰值 {cache['peak_kib']:,} KiB，约 {cache['peak_kib']/2**20:.3f} GiB。{{NCH NOP NVER}}
- {stamp02(at)} 已收首个完整零档，G 为 {G:.3f} 秒，合计 {I+G:.3f} 秒，进程峰值 {dt['peak_kib']:,} KiB，约 {dt['peak_kib']/2**20:.3f} GiB。{{NTH NOP NVER NBUD}}
- 107 组预算为 {cost:,} 秒，即 {fmt(cost)}，授权截至 {stamp02(g['expires_ns'])}，按组实耗仍可提前停止。{{NTH NBUD NGR NVER}}
"""
if condition:
 status=f"241 按条件接续余下 106 组，首组后按预算计算预计到 {q}，这是含余量的时间估算，最终验收未定。{{NTH NBUD NVER}}"
 decision="""## 现在需要负责人决定的事项 {ONEW F}
暂无新申请。合成正控全部完成且通过科学验收后，才合送 T1 正式读取及对应私表用途。{ONEW F O9}
"""
else:
 pcs.update(NEX=event2/'exit241.json')
 ex=read02('exit241')
 assert ex['budget']['groups']==1 and ex['budget']['choice']=='stop' and ex['budget']['budget']==dt['receipt']
 x=ex['exit'];assert x['rc']==0 and x['pid']==det['pid']
 status=f"""241 决定止于首组，没有启动另外 106 组。外层于 {stamp02(x['when'])} 记录退出 0，进程全程峰值 {x['maxrss_kib']:,} KiB，约 {x['maxrss_kib']/2**20:.3f} GiB，含准备及等待的子进程墙钟为 {x['elapsed_ns']/1e9:.3f} 秒。{{NTH NEX NTER NVER}}
这只证明完整首组已计时，K6 没有获得认证，不能据此进入 T1。{{NEX NTH NSER ONEW}}"""
 decision="""## 现在需要负责人决定的事项 {ONEW F}
保留实测和原号，不自动重开，不申请 T1。{ONEW NEX F}
"""
headline=f"""**本轮新增正式模型读数为零。** {{F TAB Q2 NTH WA HS}}
DenseTNT 已完成三颗转运、联合验收、B4、B5 和统一 B 切源。a02 初始化 {I:.3f} 秒，完整首组 {G:.3f} 秒。{{A FOUR FIVE ACT NCH NTH ONEW}}
{status}
"""
content=tag(headline+'\n'+body+halt+method+reading+'\n'+status+'\n'+diagnostics+second+compat+'\n'+mainrows()+decision)
build(name,'五模型实收及论文表',content,pcs)
gate(name)
