from context7 import *
from zipfile import ZipFile,ZIP_DEFLATED
from hashlib import sha256
from collections import defaultdict
pairs={sys.argv[1]:'SUMMARY_CL1307'+sys.argv[2],'hp':'REQUEST_HP_CL1307','wt':'REQUEST_WFT_CL1307','next2':'REQUEST_NEXT_CL1307_r2'}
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
 rows=readtsv(R/'work'/(stem+'.refs'))
 assert receipt.count(' | MATCH')==len(rows)
 for r in rows:
  k=r['code'];h=r['sha256'];a=Path(r['path'])
  checklink(k,a,h)
  assert r['claim']+' sha '+str(a)+' expected '+h+' | observed '+h+' | MATCH' in receipt
  refs[k].append(name+'/'+r['claim'])
 member(p,{'hp':'已获限域条件许可，实件待原端','wt':'已批一次私封，未批开封','next2':'已批 O、B1、B2 各自条件范围'}.get(stem,'有效总报'))
 member(c,'逐条引用核验，操作范围取负责人原话')
from ast import parse
for group in [('ZX06','ZX08'),('ZX12','ZX13')]:
 for k in group:checklink(k,identify(k),sha(identify(k)))
 assert min(group,key=lambda k:info[k][1])==group[1]
sheets=[('编号','T5原件路径','SHA256','用途或限制','索引')]
for k,(p,h) in sorted(info.items()):
 role='引用范围内核验来源，操作及缺项以总报为准'
 if k in ('ZX00','ZH02','ZW13','ZQ00'):role='负责人原文，按相应项适用'
 if k in ('ZX08','ZX13'):role='背景或附带核验中较低摘要，时点按新证更新'
 if k in ('H91','H92'):role='本机技能镜像'
 if k in ('ZH07','ZH08','ZW14','ZQ03','ZQ02','ZQ30'):role='指定会话独立静态复核，未代签'
 if k in ('ZS00','ZS01','ZS02','ZS03','ZS08','ZS12'):role='已准状态回执，一次行政读数'
 sheets.append((k,p,h,role,','.join(refs[k])))
for typ,ev in [
 ('总报','SUMMARY_CL1307 初稿引用复核正件同名版本，确认用途并列各版后仅取 r2。HP 接卡只取 FD r2，原执行包限本机。'),
 ('未读取','协调端没有开 H、权重、原封、私封、真实训练或评估资料。WF-T 原端范围另列。'),
 ('范围','汇总按本轮实际交接与已核原件，未自动扫描全部会话。受限正文和真实运行包不入压缩包。'),
 ('版本','REQUEST_NEXT 初稿不采用。只取 r2 和相邻回执。DECISIONS 初版早于 O、D 批准，使用 r2。'),
 ('引用','历史摘要匹配不代替真实授权、进程、科学验收或当前现场。各端的适用性以最新接入及其复核为准。')]:
 sheets.append(('-',typ,'',ev,''))
tab('TALLY_CL1307.tsv',sheets)
for name in ('TALLY_CL1307.tsv','DECISIONS_CL1307_r2.tsv','ETA_CL1307_r2.tsv','CHECKS.txt'):
 member(R/name,'有效版本，引用范围按总报')
syntax=[('path','sha256','check')]
for sub in ('mtr','read','dense','nuplan','wft'):
 for p in sorted((R/sub).glob('*')):
  if not p.is_file() or p.suffix not in ('.py','.tsv','.sha256') or p.name in ('SPACE.tsv','WFT_STAGED_INPUTS.tsv','PLAN.tsv'):continue
  if p.suffix=='.py':
   parse(p.read_text('utf8'));compile(p.read_text('utf8'),str(p),'exec')
   syntax.append((p.relative_to(R).as_posix(),sha(p),'AST and compile only'))
  member(p,{'hp':'先前已审接入源码供核对，后续差异以总报为准，非运行包','wft':'已发起的入口代码副本及绑定摘要，严禁重复','dense':'本机准备，原端独立分域版本见总报'}.get(sub,'本机准备，不授权执行'))
for key in ('ZQ29','ZQ35','ZQ36'):
 manifest=identify(key)
 for rel,h in json.loads(manifest.read_bytes()).items():
  f=manifest.parent/rel
  assert sha(f)==h
  if f.suffix=='.py':parse(f.read_text('utf8'));compile(f.read_text('utf8'),str(f),'exec')
 syntax.append((str(manifest),sha(manifest),'local manifest pins and Python syntax, no import'))
syntax.append((str(identify('ZA87')),sha(identify('ZA87')),'51 archive pins, syntax and PC check per ZA99. No runtime'))
tab('STATIC.tsv',syntax)
member(R/'STATIC.tsv','本机语法及原端初始入口摘要，无运行')
idx=R/'INDEX_CL1307.tsv'
tab(idx.name,[('member','absolute_path','bytes','sha256','status')]+list(m.values()))
member(idx,'索引')
z=R/'CL1307_20261216.zip'
with ZipFile(z,'x',compression=ZIP_DEFLATED,compresslevel=9) as arc:
 for rel,rec in m.items():arc.write(Path(rec[1]),rel)
with ZipFile(z,'r') as arc:
 assert arc.namelist()==list(m) and arc.testzip() is None
 for rel,rec in m.items():assert sha256(arc.read(rel)).hexdigest()==rec[3]==sha(Path(rec[1]))
print('ZIP',len(m),'items',len(info),'evidence IDs',sum(map(len,refs.values())),'claims')
for p in [R/('SUMMARY_CL1307'+sys.argv[2]+'.md'),R/('CLAIMS_SUMMARY_CL1307'+sys.argv[2]+'.txt'),idx,z]:
 print(p.name,p.stat().st_size,sha(p))
