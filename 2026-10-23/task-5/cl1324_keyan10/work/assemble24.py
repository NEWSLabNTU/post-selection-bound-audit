from append02 import *
name='DELIVERY_CL1324'+sys.argv[1]
audit02()
pcs.update(NBIN=event2/'binary-exits.json',NDET=event2/'detach241.json',NREF=event2/'transfer118.json',
 NTGT=event2/'transfer241.json',NGO=event2/'issue.json',NGR=P/'dense/grant_a02.json',
 NST=log(9722,'meta.json'),NCH=event2/'cached241.json',NTS=event2/'timing241.sh',NLOG=log(9725))
assert not (event2/'timing241.json').exists()
det=read02('detach241')
cache=read02('cached241')['cache']
I=cache['init_seconds']
assert det['pid']==531296 and stamp02(det['at']).endswith('11:34:25')
assert stamp02(cache['at_ns']).endswith('11:41:41') and cache['peak_kib']==10494640
assert I==615.419642186
reading="""
- 241 在 11:31:26 确认连接，11:34:25 由 PID 531296 独立接管。{NST NGO NDET NVER}
- 三颗按原序各交一次，本机仅转发密文，双向结束及两个通道退出 0，118 正常结束。{NBIN NREF NTGT NVER}
- 11:41:41 已收初始化回执，I 为 615.419642186 秒，进程峰值 10,494,640 KiB，约 10.008 GiB。{NCH NLOG NOP NVER}
- 暂未收到完整首组 G 和全程峰值。理论上 G 至多约 1,235.84 秒才可能通过，尚须核实际剩余期限，不用等候时间代填。{NCH NTS NBUD NGR}
- 241 由独立 tmux 托管，电脑中断连接只可能影响行政回执的接收。复联后只核原号留下的决定、退出和峰值，保留中断记录，不重发。{NTER NOP NDET NTS ONEW}
"""
decision="""
## 现在需要负责人决定的事项 {ONEW F}
暂无新申请，离线无需人工确认。未取得合成正控完整验收前不申请 T1，预算不够或异常时保留原号并停。{ONEW NOP NBUD F}
"""
headline="""**本轮新增正式模型读数为零**。{F TAB Q2 NCH WA HS}
DenseTNT 已完成三颗转运、联合验收、B4、B5 和统一 B 切源。{A FOUR FIVE ACT}
a02 已由 241 独立接管，初始化 615.420 秒，至缓存就绪进程峰值 10.008 GiB，首组决定待收。{NCH NDET NTS ONEW}
"""
if (B/'update139.py').exists():exec(t(B/'update139.py'))
exec(t(B/'refresh24.py'))
content=tag(headline+'\n'+body+halt+method+reading+'\n'+diagnostics+second+compat+'\n'+mainrows()+decision)
build(name,'五模型实收及论文表',content,pcs)
gate(name)
