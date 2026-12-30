# Local delivery scope. Compare text and image bytes only. No model evaluation.
from pathlib import Path
import re, hashlib
p=Path(__file__).resolve().parent
t=p.parents[1]
def H(b):return hashlib.sha256(b).hexdigest()
f=p/'MAINLINE_BOARD_6_20261228_r7_2.md'
receipt=f.with_name('CLAIMS_'+f.stem+'.txt')
err=[]
def test(label,obs,expect):
    print(label,'observed',obs,'expected',expect,flush=True)
    if obs!=expect:err.append(label)
def read(q):return q.read_text(encoding='utf-8-sig')
m=read(f)
s=read(receipt)
test('board sha',H(f.read_bytes()),'c3e71f40486cfdadf084ea0f25dcfa88d14f2927473c91dbfffd32df26e34558')
test('receipt last',s.splitlines()[-1],'RESULT: PASS')
test('receipt match',H(f.read_bytes()) in s,True)
test('receipt flags','flags: 0' in s,True)
print('receipt sha',H(receipt.read_bytes()))
base=read(t/r'cl_mainline_board_dense_20261222\codex_science_20261226\MAINLINE_BOARD_6_20261226_r6.md').splitlines()
pad=read(t/r'cl_mainline_private_20261226\ROUTE_AND_SPEED_20261226.md').splitlines()
src=read(t/r'cl_mainline_private_20261226\mainline_board6_1228_s23_09\MAINLINE_BOARD_6_20261228_r6_2.md').splitlines()
mtr=read(t/r'cl_mainline_private_20261226\mtr_sci_review_1227_01\MTR_MAIN_AND_MECHANISM_REVIEW_20261227_r3.md').splitlines()
three=read(t/r'cl1329_keyan11\b2_1226\deliv\B2_BATCH2_K115_FSTAT_ITEM4A_20261226.md').splitlines()
four=read(t/r'cl_mainline_private_20261226\cl_mtr_womd_1227\READING_MTR_S_CG_20261227.md').splitlines()
test('both boards',all(z in m[:1500] for z in ['同时接替','MAINLINE_BOARD_6_20261226_r6.md','MAINLINE_BOARD_6_20261228_r6_2.md','ROUTE_AND_SPEED_20261226.md']),True)
test('MTR eight rows','\n'.join(mtr[19:29]) in m,True)
test('speed page group table','\n'.join(pad[13:21]) in m,True)
sub=m[m.index('### 4.4'):m.index('## 5　')]
test('budget thirds preserved','\n'.join(base[282:287]) in sub,True)
test('order',sub.index('#### 菜单规模')<sub.index('共同可换窗上的逐格判断')<sub.index('Among WOMD')<sub.index('](WOMD_budget_by_group.png)')<sub.index('*With more'),True)
for j in (171,173,175):
    line=src[j-1].split('〔')[0].strip()
    test('December 28 imported content L'+str(j),sub.count(line),1)
for k in ['按车速十层标准化后','对象数最多档','减最少档','S 减 N6 和 S 减 CG(F0) 在三个模型中逐格都没有分出','六个区间均含零']:
    test(k,k in sub,True)
for k in ['优势随菜单大小走','MTR 待收','MTR WOMD | 待收','MTR | 待收','真实 06 验收与后续颗尚无']:
    test(k,k in m,False)
for x in ('## 8　','## 9　','### 9.1','### 9.2','### 9.3','### 9.4','### 9.5','### 9.6','### 9.7'):
    test(x,m.count(x),1)
for k,label in [(3,'| **S 减借菜单（全部窗）**'),(4,'| S 减借菜单（各自可换窗）')]:
    parts=next(z for z in m.splitlines() if z.startswith(label)).split('|')
    for part,j in zip(parts[2:5],(60,96,78)):
        test('donor L'+str(j),part.strip(),three[j-1].strip('|').split('|')[k].split('；')[0].strip())
    test('MTR donor copied',parts[5].strip() in four[35],True)
for v in ['seven.png','WOMD_budget_by_group.png','WOMD_budget_by_group.pdf']:
    srcpath=(r'cl_mainline_board_dense_20261222\codex_science_20261226\seven.png' if v=='seven.png' else r'cl_mainline_private_20261226\mainline_board6_1228_s23_09\WOMD_budget_by_group.png'.replace('WOMD_budget_by_group.png',v))
    test(v,H((p/v).read_bytes()),H((t/srcpath).read_bytes()))
md=m.split('<details>')[0]
bad=[]
columns=0
for i,line in enumerate(md.splitlines(),1):
    if not line.startswith('|'):
        columns=0
        continue
    if not columns:columns=line.count('|')
    if columns!=line.count('|'):bad.append((i,columns,line.count('|')))
test('markdown table widths; differing rows',bad,[])
test('missing links',[l for l in re.findall(r'\]\(([^()\n]+)\)',m) if not (p/l).is_file()],[])
print('Observed issues',err,'expected []')
print('No upstream audit or re-estimation. Only local aggregate texts, receipt, links and figure bytes.')
if err:raise SystemExit(1)
print('PASS')