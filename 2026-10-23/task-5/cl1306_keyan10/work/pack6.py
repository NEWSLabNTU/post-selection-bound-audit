from context6 import *
from zipfile import ZipFile,ZIP_DEFLATED
from hashlib import sha256
from collections import defaultdict
pairs={'full':'SUMMARY_CL1306','h':'SIGN_H0_CL1306','bchoice':'DECIDE_B_CL1306','ops2':'APPLICATIONS_CL1306_r2'}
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
 member(p,{'full':'有效总报','h':'仅原端元数据待签','bchoice':'可选修订未生效','ops2':'有效申请底稿，缺项未获准'}[stem])
 member(c,'相邻版本和引用核验，不是操作许可')
for group in [('OB08','OB09'),('SV09','SV10')]:
 for k in group:checklink(k,identify(k),sha(identify(k)))
 assert min(group,key=lambda k:info[k][1])==group[1]
sheets=[('编号','类别','T5绝对定位或边界','SHA256','核验层级和适用范围','被引用处')]
for k,(p,h) in sorted(info.items()):
 role='本机依据或复算来源'
 if k in ('H91','H92'):role='技能镜像'
 elif k in ('OB00','AA00','H16','CC18','ZA01'):role='负责人或转达原件'
 elif k.startswith("SV") or k in ('CC02','CC03','CC04','CC05'):role='历史现场记录或相应命令'
 elif str(R)+'\\' in p:role='本轮候选或本机核验产物'
 val='已核引文字节与摘要。按文中所引范围适用，未声称动态加载、全量科学验收或许可'
 if k=='OB09': val='背景抽查 OB08 与 OB09 中最低 SHA。先前纸面数字及旧时间情景与本轮时点分开'
 if k=='SV10': val='附带闭合抽查 SV09 与 SV10 中最低 SHA。早期 139 进程表，另有 SV20 较新时点，均不证明锁卡'
 sheets.append((k,role,p,h,val,','.join(refs[k])))
for typ,ev,con in [
 ('未读','历史 H 实件、受限桌面日志及受限交接件、训练及留出数据、封存内容、权重与预测本体、真值及评分材料','无开件、无数据结论'),
 ('未证','当前原端持有和开件权限、跨账户独立受理、现场部署、实际运行加载与受限根、独立人员签字','没有据此放行，见分项缺项'),
 ('未到','241 C 全窗、118 三颗总检、243 原队列全部终态、142 07 末检','按原许可继续收货'),
 ('原申请已替代','APPLICATIONS_CL1306.md 引用关系未通过原校验，留本机','修明较早观察与较新观察、同名算法与常量的用途，生效底稿只取 r2'),
 ('候选纠错','WF-O 潜在空窗误拒、DenseTNT 非概率分数误拒各一次','按现有源与消费者核对，已改候选，不推定正式运行发生过'),
 ('范围','引用按声明映射，未取得全会话自动扫描清单，未将文件自检视为第三人独审','程序仅静态，实装与动态调用链须原端核定')]:
 sheets.append(('-',typ,ev,'',con,'SUMMARY_CL1306'))
for f,reason in [('context6','T5 与上轮来源定位'),('bind6','WF 训练身份及旧凭据交叉对照'),('w6','WF 候选修订'),('auto6','配对候选修订'),('b6','归档差异'),('reader6','读者与复算'),('actions6','负责人方向及对应原文'),('evidence6','盘量、候选和依据'),('static6','索引、语法及绑定'),('snap6','已获准状态到零幅汇总与较早时间情景'),('latest6','时刻、容量及 ETA_CURRENT'),('render','正文与引用编号'),('pack6','相邻回执和包内逐字节复验')]:
 p=R/'work'/(f+'.py')
 sheets.append(('TOOL','生成依据，仅本机',str(p),sha(p),reason,'PC Python -B，依赖本机上下文，不提供重做授权'))
tab('TALLY_CL1306.tsv',sheets)
for name in 'OWNER_CL1306.txt ZERO.tsv ETA_CURRENT.tsv TRACE_CL1306.tsv DECISIONS_CL1306.tsv STATIC.tsv TALLY_CL1306.tsv'.split():
 member(R/name,'指令、依据、观测或估算，按总报适用')
s=readtsv(R/'STATIC.tsv')
assert len(s)==56 and all(sha(R/r['candidate'])==r['sha256'] and not r['unresolved_free_names'] for r in s)
for d in ['auto','dense','nuplan','readers','wayformer']:
 for p in sorted((R/d).rglob('*')):
  if p.is_dir():continue
  assert p.suffix in ('.py','.tsv','.diff')
  if p.suffix=='.py':
   assert str(p.relative_to(R)) in {r['candidate'] for r in s}
  member(p,'候选、差异或静态绑定。仅供复核，不允许直接启动')
idx=R/'INDEX_CL1306.tsv'
tab(idx.name,[('member','absolute_path','bytes','sha256','status')]+list(m.values()))
member(idx,'索引')
z=R/'CL1306_20261216.zip'
with ZipFile(z,'x',compression=ZIP_DEFLATED,compresslevel=9) as arc:
 for rel,rec in m.items():arc.write(Path(rec[1]),rel)
with ZipFile(z,'r') as arc:
 assert arc.namelist()==list(m) and arc.testzip() is None
 for rel,rec in m.items():assert sha256(arc.read(rel)).hexdigest()==rec[3]==sha(Path(rec[1]))
print('ZIP',len(m),'items',len(info),'evidence IDs',sum(map(len,refs.values())),'claims')
for p in [R/'SUMMARY_CL1306.md',R/'CLAIMS_SUMMARY_CL1306.txt',idx,z]:
 print(p.name,p.stat().st_size,sha(p))
