from network24 import *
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
pcs.update(NEW=log(9729),NEWM=log(9729,'meta.json'),CHK=B/'network24_note.py',CALA=d/'a02_resources241.sh',EXA=d/'a02_final241.sh',LIVEA=d/'a02_reconcile241.sh')
name='STATUS_CL1324_E9_A02'+sys.argv[1]
body=f"""
**原号仍有 CPU 活动，完整首组 G、预算决定和最终峰值待收。** {{NEW OUT CHK}}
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
