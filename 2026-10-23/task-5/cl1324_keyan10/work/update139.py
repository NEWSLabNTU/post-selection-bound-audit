from datetime import datetime
c=mt/'cl1312_139/c1312014_139.out'
old=mt/'cl1311_mtr139_r2/collect07c1312013.out'
meta=json.loads(t(c.with_suffix('.json')))
assert meta['rc']==0 and h(c)==meta['stdout'] and 'END_FLAGS []' in t(c)
assert 'COUNT certificate 2361 1323889' in t(old)
mark=int(t(c).split('C_COUNT ')[1].split()[0])
assert '2512 1403548' in t(c)
rate=(1403548-1323889)*1e9/(mark-int(t(old).split()[1]))
pctime=datetime.fromisoformat(meta['end']).timestamp()
finish=pctime+(3150786-1403548)/rate
fmt_stamp=lambda v:datetime.fromtimestamp(v).strftime('%m/%d %H:%M')
pcs.update(QNEW=c,QNEWM=c.with_suffix('.json'),QOLD=old,PROG=B/'update139.py')
a=second.index('| 139 MTR')
b=second.index('| 243 NDP',a)
second=second[:a]+f"""| 139 MTR WOMD 07、08，MTR 原端 | 10:14 已交接，38 件核符，停用桌面终收及签发。12:14 见 07 C 2,512 窗、1,403,548 动作，F 两阶段退出 0，未见终态。{{MA MB MC QNEW QNEWM}} | 自 09:43 同机增 79,659 动作，{rate:.3f} 动作/秒，按该段速度约 {fmt_stamp(finish)} 完算。验 07、共性风险和最新 06 事实后，若无共同停因则按资源接 08，同速加 6.605 小时开销约 {fmt_stamp(finish+3150786/rate+6.605*3600)} 收齐。{{QOLD QNEW QNEWM PROG ETA F}} |
"""+second[b:]
print('139',rate,fmt_stamp(finish),fmt_stamp(finish+3150786/rate+6.605*3600))
