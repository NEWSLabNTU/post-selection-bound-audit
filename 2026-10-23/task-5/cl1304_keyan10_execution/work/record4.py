from context4 import *
assert sha(identify('AA03'))=='9afe52a08008b8fdb9e7e95238e31d1affdd6eac8c874e571d2bbc1ebf39fc6e'
assert len(readtsv(identify('AA03')))==87
for r in readtsv(identify('AA03')):
 p=F/r['member']
 assert p==Path(r['absolute_path']) and sha(p)==r['sha256']
assert doc('AA02')[-1]=='RESULT: PASS' and doc('AA02')[1].endswith(sha(identify('AA01')))
assert row('AA00',688).strip(chr(96))==sha(identify('O09'))
assert doc('AA00')[692:694]==doc('O09')
for k,i in [('Y23',693),('I00',694)]:assert row('AA00',i)==sha(identify(k))+'  '+identify(k).name
src=doc('AA00')
parts={1:'原有裁定有效，证据优先',
11:'两条最高优先并进',
37:'五模型三问。八主线，两格可选',
81:'H追溯及配对准备。无访问许可',
169:'跨架构最早可行路径',
197:'WF WOMD核原链及科学准入',
261:'WF nuPlan 现场核查与操作准备',
335:'MTR 06不重启，原许可收货',
392:'Dense统一B只准备',
434:'NDP现链与科学暂停分开',
489:'MTR 07原跑，08暂缓',
509:'六机只读与调度',
540:'双基线，对照，Δ及环境更正',
631:'两个探索假设收束',
665:'旧许可不扩',
680:'单一外部时间戳获准，其他不变',
705:'另签操作清单',
727:'分批及异常单报',
773:'按正式证据推进'}
rows=[('行','适用范围','负责人原话','原件SHA256')]
for i,s in enumerate(src,1):
 if i in parts:part=parts[i]
 if s.strip():rows.append((i,part,s,sha(identify('AA00'))))
tab('REGISTER_CL1304.tsv',rows)
assert all(x['负责人原话']==src[int(x['行'])-1] for x in readtsv(identify('AA05')))
print(len(rows)-1,sha(identify('AA05')))
