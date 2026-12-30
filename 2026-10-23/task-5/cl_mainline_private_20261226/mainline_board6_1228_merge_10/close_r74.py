from pathlib import Path
from hashlib import sha256
import json
p=Path(__file__).resolve().parent
root=p.parents[1]
def check(name,actual,expected):
    print(name, 'observed',actual,'expected',expected)
    if actual!=expected:
        raise ValueError(name)
md=p/'MAINLINE_BOARD_6_20261228_r7_3.md'
receipt=md.with_name('CLAIMS_'+md.stem+'.txt')
known='58a1d64304b4934c7222e385307ca2eaffabeccc2fb2ae12d6f63181938155c6'
r=receipt.read_text('utf-8-sig').splitlines()
check("parent receipt",r[-1],'RESULT: PASS')
check("receipt source",r[1].split()[-1],known)
data=md.read_bytes()
check('parent text identity',sha256(data).hexdigest(),known)
lines=data.decode('utf-8').splitlines(keepends=True)

from difflib import unified_diff
target=p/'MAINLINE_BOARD_6_20261228_r7_4.md'
defs=root/r'cl486_projection_sign_v0_4\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md'
report=root/r'cl989_keyan3_dispatch_womd_open_readings\exec\PROJECTION_SIGN_FIELDS_20261211.json'
theory=root/r'cl_mainline_second_use_20261226\MECHANISM_AUDIT_DEEPENING_D_AND_G_20261227.md'
for f,h in [(defs,'3c21d155441b2d16d8fffd126ebc53399ba2f19e590f5030b319d6536d53e57b'),(report,'487a8aff3e71ba8055643060ab8b471dc71c0caef4fd00631ed7e10c0691d481'),(theory,'a573d4e6cb272e1b732be09bd9fecb303ab7ba806b7e8d70d26bf582d921dd7d')]:
    check('bound premise '+f.name,sha256(f.read_bytes()).hexdigest(),h)
a=defs.read_text('utf-8-sig').splitlines()
check('top1 definition line 108','probability winner in place of the best mode' in a[107],True)
check('registered secondary section line 98','Secondary statistics' in a[97],True)
raw=report.read_text('utf-8-sig')
q=json.loads(raw,parse_float=str)['site']
check('existing Top-1 companion point site.mean.variants.top1.L',q['mean']['variants']['top1']['L'],'0.9752893825055944')
check('existing primary point site.mean.primary.L',q['mean']['primary']['L'],'0.8929839434706445')
check('Top-1 interval present','top1' in q['intervals'],False)
check('projection applied to output correction at line 27','把菜单换成任何一类输出修正' in theory.read_text('utf-8-sig').splitlines()[26],True)
check('old section',lines[411].startswith('### 4.5'),True)
old1='AutoBot WOMD 的六模态删除实验中，在使误差增加超过 1 mm 的删除里，g < 0 的比例为 **0.893**。'
new1='在 AutoBot WOMD 上，按各自口径筛出误差增加超过 1 mm 的删除后，g < 0 的比例按本文主指标 Top-1（模型评分最高的轨迹）为 **0.975**（登记伴随读数，三颗依次为 0.975、0.976、0.976，仅有点值），按删除实验的登记主指标 minADE6（六条中事后误差最小的轨迹）为 **0.893**。'
notes='〔[C312][C313][C314][C319][C310] 47〕'
notes2='〔[C311] 同件 67、98、108，[C312][C313][C319]，[C314] 同件 95、124–126，逐颗显示值据负责人复核〕'
link='这也是审计二用直接修正作对照的理由——无论换对象还是直接修正，只要位移 d 由决策时的信息 I 确定，就有 E[D(d) ∣ I] ≤ ⟨b,d⟩，其中 b 按各自可见的信息取条件均值，求上界时也各用自己的可选位移集合。〔[C310] 21–33〕'
check('first sentence and existing source note',(lines[419].count(old1),lines[419].count(notes)),(1,1))
check('second insertion after decision bound',lines[424].startswith('- 只能按 I 决策'),True)
after=lines.copy()
after[419]=lines[419].replace(old1,new1).replace(notes,notes2)
after[424]=lines[424].rstrip('\r\n')+' '+link+lines[424][len(lines[424].rstrip('\r\n')):]
check('only two affected lines',[i for i,(x,y) in enumerate(zip(lines,after),1) if x!=y],[420,425])
check('sentences replaced / appended',(old1.count('。'),new1.count('。'),link.count('。')),(1,1,1))
check('undo two sentences plus local citation == exact original bytes',''.join(after).replace(new1,old1).replace(notes2,notes).replace(' '+link,'').encode('utf-8')==data,True)
print('Provenance of seed figures: supplied in current owner correction, displayed as provided. No per-seed source read. No averaging rounded values.')
for f,bb in [(p/'records'/'changes_r74.diff',''.join(unified_diff(lines,after,fromfile=md.name,tofile=target.name,n=0)).encode('utf-8')),(target,''.join(after).encode('utf-8'))]:
    with f.open('xb') as out:out.write(bb)
    check('readback '+f.name,f.read_bytes()==bb,True)
    print('SHA256',f.name,sha256(f.read_bytes()).hexdigest())
