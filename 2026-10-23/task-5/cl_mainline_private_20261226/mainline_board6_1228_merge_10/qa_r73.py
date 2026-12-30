from pathlib import Path
from hashlib import sha256
p=Path(__file__).resolve().parent
root=p.parents[1]
def check(label,v,w):
    print(label,'observed',v,'expected',w,flush=True)
    if v!=w:raise ValueError(label)
def read(k,expected):
    data=(root/k).read_bytes()
    check(str(k),sha256(data).hexdigest(),expected)
    return data

import difflib,re
old=p/'MAINLINE_BOARD_6_20261228_r7_2.md'
dst=p/'MAINLINE_BOARD_6_20261228_r7_3.md'
receipt=dst.with_name('CLAIMS_'+dst.stem+'.txt')
h='58a1d64304b4934c7222e385307ca2eaffabeccc2fb2ae12d6f63181938155c6'
s=read(old,'c3e71f40486cfdadf084ea0f25dcfa88d14f2927473c91dbfffd32df26e34558').decode('utf-8-sig')
d=read(dst,h).decode('utf-8-sig')
a=s.splitlines()
b=d.splitlines()
r=receipt.read_text('utf-8-sig').splitlines()
print("matched receipt digest",sha256(receipt.read_bytes()).hexdigest())
check("receipt matches",(r[1].split()[-1],r[-1]),(h,"RESULT: PASS"))
expected=''.join(difflib.unified_diff(s.splitlines(True),d.splitlines(True),fromfile=old.name,tofile=dst.name,n=0))
check("changes-only patch",(p/'records'/'changes_r73.diff').read_text('utf8')==expected,True)
patch={8:1,16:1,85:1,87:1,92:1,93:1,94:1,95:1,96:1,100:1,116:1,127:3,325:1,329:1,361:1,363:1,376:1,380:1,384:1,386:1,387:1,388:1,389:1,390:3,408:29,414:1,416:1,417:1,432:1,433:1,434:1,435:1,438:1,546:3,556:1,623:1,737:13,853:16}
k=0
bad=[]
for i,line in enumerate(a,1):
    if i not in patch and b[k]!=line:bad.append(i)
    if i in (85,87,92,93,94,95,96,116) and b[k].rsplit('|',2)[0]!=line.rsplit('|',2)[0]:bad.append('other models row '+str(i))
    if i in (416,417,432,433,434,435,438) and b[k]!=line.replace('g(','D('):bad.append('formula '+str(i))
    k+=patch.get(i,1)
check("unselected lines changed or amendments extended to other cells",bad,[])
check("no untracked tail",len(b)==k,True)
check("three segment signs",all(v in b[362] for v in ['+2.302、−2.428、+2.435','+0.281、+0.015、−0.005']),True)
check("old speed wording and missing-field rationale retired",[s for s in ['两个模型的 S−CG 点差几乎都在低三层','the lowest three speed strata accounted for most of the net difference','未按窗数折算','仅交全窗','可换窗校准 B 未单独列出'] if s in d],[])
check('all new menus 3x3 intervals',[len(re.findall(r'\[−?\d+\.\d+, −?\d+\.\d+\]',line)) for line in b[389:392]],[3,3,3])
check('menu header and body columns',[s.count('|') for s in b[387:392]],[6]*5)
check('MTR H, B, ratios, rates, B in arm table',[b[k-1].rsplit('|',2)[1].strip() for k in (85,87,92,93,94,95,96,116)],['74.39','1.78','4.6%','3.2%','4.3%','54.6%','25.7%','1.78'])
check('historical links retained',[l for l in re.findall(r'\]\((.*?)\)',s) if ']('+l+')' not in d],[])
check('figures in place',[f for f in ('seven.png','WOMD_budget_by_group.png','WOMD_budget_by_group.pdf') if not (p/f).is_file()],[])
check('theory block and scientific boundaries',[q for q in ('g − B_余 ≤ D ≤ g','0.893','sup_π','ε = d_K(u)','新不等式尚无真实格读数','应用首创性待查新','1.477 倍 [1.241, 1.736]','speed-matched donor window') if q not in d],[])
print('Scope: editorial diff including evidence. No experiment replay, new sampling or statistical inference.')
print('RESULT: PASS')
