pcs.update(NETA=P/'STATUS_CL1324_E9_A02_r2.md',NETB=P/'CLAIMS_STATUS_CL1324_E9_A02_r2.txt',SAMP=log(9729),ENDQ=log(9728),MNEW=log(9730),MEND=log(9730,'meta.json'),RECAL=B/'refresh24.py')
fullcheck(pcs['NETA'])
assert json.loads(t(pcs['MEND']))['stdout_sha256']==h(pcs['MNEW']) and json.loads(t(pcs['MEND']))['rc']==0
marks=[list(map(int,l.split()[1:])) for l in t(pcs['MNEW']).splitlines() if l.startswith('mark ')]
c=marks[-1]
done=c[2]+2202694-marks[1][2]
assert marks[1][0]==4033 and c[0]==5107 and done==2745998
rates=[(c[2]-j[2])*1e9/(c[1]-j[1]) for j in marks[-3:-1]]
ends=sorted(c[1]/1e9+(3150786-done)/v for v in rates)
def span(x=0,y=0):
 return fmt_stamp(ends[0]+x*3600)+' 至 '+fmt_stamp(ends[1]+(y or x)*3600)
print(rates,span(),span(2),span(2+11/60+30.38,2+11/60+30.48),span(2+11/60+56.88))
a=second.index('| 241 MTR')
b=second.index('| 241 Wayformer',a)
second=second[:a]+f"""| 241 MTR WOMD 06，MTR 原端 | 12/18 13:43，C 连续 5,107/5,858 窗、2,745,998/3,150,786 动作，GPU0 利用率 96%，仍有两个进程。{{MNEW MEND MM EC RECAL}} | 最近 200/50 窗每秒 {rates[0]:.3f}/{rates[1]:.3f} 动作，按这两段速度推算，完算约在 {span()}。假设收尾两小时，约 {span(2)} 才可能交卡，须 F/C 独立回读、退出、全窗和原 32 窗验收。{{MNEW MEND MM EC RECAL F}} |
"""+second[b:]
second=second.replace(next(l for l in second.splitlines() if l.startswith('若只加 11 分钟')),f'从上述交卡时点只加 11 分钟净前向，配对中速约 {span(2+11/60+30.38,2+11/60+30.48)}，慢速约 {span(2+11/60+56.88)}，还要另加 H、装载、回读和等待，未预订时段。{{ETA EC F RECAL MNEW}}')
headline=headline.replace('至缓存就绪进程峰值 10.008 GiB，首组决定待收。{NCH NDET NTS ONEW}','13:39:58 采样进程累计峰值 19.666 GiB，首组决定待收。{NCH NDET NETA SAMP ONEW}')
reading=reading.split('复联后只核')[0]+"""原号未重发。{NTER NOP NDET NTS ONEW NETA}
- 断网前 #9726 仅留请求，退出未知。12:26:57 复联核到原进程仍在运行，未重放原查询。{NETA NETB}
- 13:38:19，#9728 等待 4,200 秒后返回，未见预算决定、正常返回、外层退出或终态故障。缓存完成后已过约 6,998 秒，完整 107 组很可能超出预算，不能据此填写 G 或宣布已停。{NETA ENDQ NBUD NCH}
- 13:39:51 至 13:39:58，#9729 复核原会话、父子进程和命令，7.010 秒用掉 53.34 CPU 秒，约 7.61 核。末次常驻内存 16.985 GiB，累计峰值 20,620,820 KiB，约 19.666 GiB。{NETA SAMP}
- 当时有效可用 67.458 GiB，扣除 Wayformer 预留后 43.458 GiB，尚须覆盖 K6 后续需求。保留资源承诺，HP07 峰值错开。{NETA SAMP ONEW}
"""
decision=decision.replace('暂无新申请，离线无需人工确认。','暂无新申请。原预算按实收自动判定，不放宽、不补签。')
