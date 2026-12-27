from context8 import *
from zipfile import ZipFile,ZIP_DEFLATED
from hashlib import sha256
from collections import defaultdict
pairs={sys.argv[1]:'SUMMARY_CL1308'+sys.argv[2],'assign3':'LOCAL_CL1308_r3','mreq':'REQUEST_MTR_T_CL1308','wfreeze':'WOMD_WF_SIGN_CL1308'}
m={};refs=defaultdict(list); info={}
def member(p,s):
 rel=p.relative_to(R).as_posix()
 assert not p.is_symlink() and p.is_file() and p.resolve()==p and rel not in m
 m[rel]=(rel,str(p),p.stat().st_size,sha(p),s)
def checklink(k,p,h):
 assert p==identify(k) and sha(p)==h
 assert info.setdefault(k,(str(p),h))==(str(p),h)
for stem,name in pairs.items():
 p=R/(name+'.md')
 c=R/('CLAIMS_'+name+'.txt')
 receipt=c.read_text('utf8').strip()
 assert 'draft sha256 after fill: '+sha(p) in receipt and receipt.endswith('RESULT: PASS')
 rows=readtsv(W/(stem+'.refs'))
 assert receipt.count(' | MATCH')==len(rows)
 for r in rows:
  k=r['code'];h=r['sha256'];a=Path(r['path'])
  checklink(k,a,h)
  assert r['claim']+' sha '+str(a)+' expected '+h+' | observed '+h+' | MATCH' in receipt
  refs[k].append(name+'/'+r['claim'])
 member(p,{'assign3':'本机技术复核与原端接入准备，原授权未扩大','mreq':'训练侧单项条件申请，授权看负责人原话','wfreeze':'先收货后分项送签，未生效'}.get(stem,'有效总报'))
 member(c,'逐条引用核验，操作范围取负责人原话')
for k in ('XV02','XV05','XV06','XV07','XV08','XV09','XV10','XV13','XV14','XV17','XW17','XW18','XW19','XW20','XW27','XW28','XW29','XW30','XW32','XP08','XP09','XP10','XP12','XP13','XP14'):
 checklink(k,identify(k),sha(identify(k)))
sheets=[('编号','T5原件路径','SHA256','用途或限制','索引')]
for k,(p,h) in sorted(info.items()):
 role='原件定位，适用范围见总报'
 if k in ('XE00','XE11','ZH02','ZW13','ZQ00'):role='负责人原文或授权回执，限对应范围'
 if k in ('H91','H92'):role='本机技能镜像'
 if k in ('XV00','XV03','XV15'):role='指定会话独立静态复核，未代签'
 if k in ('XV11','XV12','XV13','XW27','XW28','XW29','XW30'):role='父端初版及拒绝证据，现取父端 r2'
 if k in ('ZQ37','ZQ38','ZQ41','OB92'):role='原版问题定位，实际使用见 XD07'
 if k.startswith(('XS','XP')):role='现场只读、命令或外推，非放卡证据'
 sheets.append((k,p,h,role,','.join(refs[k])))
tab('TALLY_CL1308.tsv',sheets)
for name in ('TALLY_CL1308.tsv','DECISIONS_CL1308.tsv','ETA_CL1308.tsv','dense/SPACE.tsv','auto/paired_review.py','auto/PAIR_MATH.txt','wf/MODULE_WOMD_v0_6_CL1308.txt','wf/CHANGES.diff','wf/native_exception.py','wf/accept_public.py','mtr/displacement.py','readers/ARITHMETIC_ALL.txt','readers/CODE.tsv','readers/ROUTING.diff'):
 member(R/name,'配套资料，源码为本机准备，执行状态取总报')
for q in readtsv(identify('XR06')):
 p=R/q['path'];assert sha(p)==q['sha256']
 member(p,'主读候选，未部署')
# Site bindings, threads, operational bundles and raw evidence are PC-only.
for name in ('auto/HP_INPUTS.tsv','mtr/IDENTITY241.tsv','mtr/BINDINGS.tsv','work/verify.py','work/snapshot.py','work/arithmetic_all.py','work/pairmath.py','work/mt8.py','work/hp8.py'):
 p=R/name
 assert p.is_file()
idx=R/'INDEX_CL1308.tsv'
tab(idx.name,[('member','absolute_path','bytes','sha256','status')]+list(m.values())+[(n,str(R/n),(R/n).stat().st_size,sha(R/n),'仅本机，未入包')for n in ('auto/HP_INPUTS.tsv','mtr/IDENTITY241.tsv','mtr/BINDINGS.tsv','work/verify.py','work/snapshot.py','work/arithmetic_all.py','work/pairmath.py','work/mt8.py','work/hp8.py')])
member(idx,'索引')
z=R/'CL1308_20261216.zip'
with ZipFile(z,'x',compression=ZIP_DEFLATED,compresslevel=9) as arc:
 for rel,rec in m.items():arc.write(Path(rec[1]),rel)
with ZipFile(z,'r') as arc:
 assert arc.namelist()==list(m) and arc.testzip() is None
 for rel,rec in m.items():assert sha256(arc.read(rel)).hexdigest()==rec[3]==sha(Path(rec[1]))
print('ZIP',len(m),'items',len(info),'evidence IDs',sum(map(len,refs.values())),'claims')
for p in [z,R/('SUMMARY_CL1308'+sys.argv[2]+'.md'),R/('CLAIMS_SUMMARY_CL1308'+sys.argv[2]+'.txt'),idx]:
 print(p.name,p.stat().st_size,sha(p))
