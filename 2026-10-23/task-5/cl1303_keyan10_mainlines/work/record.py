from context3 import *
for src,n,rc in [('Y23',19,'Y25'),
                            ('W10',40,'V79')]:
    assert sha(identify(src))==row('I00',n)==doc(rc)[1].split()[-1] and doc(rc)[-1]=='RESULT: PASS'
assert sha(identify('I08'))==doc('I07')[1].split()[-1] and doc('I07')[-1]=='RESULT: PASS'
for r in readtsv(identify('I06')):
    p=E/r['member'];assert p==Path(r['absolute_path']) and sha(p)==r['sha256']
rows=[('性质','负责人原话行','原文','效力','台北时间及轮次','原件SHA256','签件及相邻回执')]
for a,b,k,label,scope in [(12,31,'Y23 Y25','决定1','已签。接权以原锁解除、同锁对账、接续追加回读及确认齐备为准。仅241本次开发盲拟合桌面职责'),
                            (33,46,'W10 V79','决定2','已签统一B准备，不涉及生产、切源及读取。CL1205不变'),
                            (48,55,'G24','既往四项','原范围不变'),
                            (58,131,'I01','论文方向','三个问题及反证边界，五模型两域'),
                            (133,334,'','正文与探索','双基线同列。探索不得扩大权限、延误主线或预设答案'),
                            (336,391,'','配对核查','全菜单准备，实际前向与用卡未签'),
                            (393,484,'','两线服务与142','既有权限与行政交接，未扩大其他操作'),
                            (486,546,'','WOMD','统一B准备，NDP保账不降V'),
                            (548,577,'','MTR','维持既有06与收货安排'),
                            (579,693,'','协调及权限','仅按原文推进')]:
    for i in range(a,b+1):
        if not row('I00',i).strip():continue
        rec=' / '.join(str(identify(x).relative_to(T))+' '+sha(identify(x)) for x in k.split()) if i==a else ''
        rows.append((label,i,row('I00',i),scope,'2026-12-15T23:36:27+08:00 01a27a59-1365-7952-b013-aea854b59e60',sha(identify('I00')),rec))
assert set(i for i in range(12,len(doc('I00'))+1) if row('I00',i).strip())=={r[1] for r in rows[1:]}
tab('RULINGS_CL1303.tsv',rows)
print(len(rows)-1,sha(identify("I03")))
