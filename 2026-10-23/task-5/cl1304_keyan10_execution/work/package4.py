from context4 import *
import collections
parts={
"overall2":"SUMMARY_CL1304_r2.md",
"hsign":"auto/SIGN_H_CL1304.md",
"svc":"auto/SITE_CL1304.md",
"p7":"wayformer/RECEIPT_WOMD_CL1304.md",
"wsecond":"wayformer/SIGN_WF_TRAIN_CL1304_r2.md",
"two2":"womd/DENSE_NDP_CL1304_r2.md",
"nup":"wayformer/NUPLAN_CL1304.md",
"paper":"paper/PAPER_CL1304.md",
"design":"DESIGN_CL1304_TIMESTAMP_20261216.md",
"walk2":"WALK_CL1304_TIMESTAMP_r2.md",
"evid":"EVIDENCE_CL1304_TIMESTAMP.md",
"plan2":"PLAN_CL1304_PUSH_r2.md"}
reg={}
def include(p,status):
 n=p.relative_to(R).as_posix()
 assert p.is_file() and n not in reg and p.resolve().is_relative_to(R)
 reg[n]=(p,status)
used={}
by=collections.defaultdict(list)
for name,member in parts.items():
 p=R/member
 a=p.with_name('CLAIMS_'+p.stem+'.txt')
 g=R/'work'/('gate_'+p.stem+'.txt')
 verify=lines(a)
 assert verify[-1]=='RESULT: PASS' and verify[1].endswith(sha(p)),member
 assert 'RESULT: PASS' in lines(g) and sha(p) in g.read_text('utf8')
 include(p,"现行。准备或收货，无操作权限" if name not in ('design','walk2','evid','plan2') else '已结束，仅两行清单登记。不得复用')
 include(a,"相邻 PASS 与绑定摘要")
 f=R/'work'/(name+'.refs')
 for x in readtsv(f):
  k=x['code'];q=Path(x['path'])
  assert q.is_relative_to(T) and q.is_file() and sha(q)==x['sha256']
  assert used.setdefault(k,(q,x['sha256']))==(q,x['sha256'])
  by[k].append(p.stem+'/'+x['claim'])
assert len(used)==320
print('reports',len(parts),'pin rows',sum(map(len,by.values())),'pin codes',len(used),'paths',len({p[0] for p in used.values()}))
t=[('编号','类别','T5绝对定位或边界','SHA256','回核范围与结论','对应件及内部引用')]
context=['AA01','AA03','Q13','WW00']
incidental=['TT13','TT14','TT15']
for pool,spot in [(context,'WW00'),(incidental,'TT14')]:
 assert min(pool,key=lambda k:sha(identify(k)))==spot
assert 'v0.5' in row('WW00',32) and '私下封存' in row('WW00',32)
assert doc('TT14')[0]==doc('TT15')[1] and '285766c..34690ce' in row('TT14',5)
for k,(p,h) in sorted(used.items()):
 scope='绑定来源，按正文列示证据范围及行号，摘要相符。全件哈希核验不等于全文审阅或准入'
 role='行政或科学来源'
 if k in context:role='协调背景候选'
 if k in incidental:role='本次时间戳附带收尾候选'
 if k=='WW00':scope='组内最小 SHA 回查第32行。旧预计无冻结效力。后续实际状态按 WW66 和 WW59'
 if k=='TT14':scope='组内最小 SHA 全7行对独立远端取回 TT15 和父提交 TT13，确认一次快进'
 if k=='TT07':scope='设计时历史候选。实际统一以 TT16 与 TT22 为准'
 if k=='WW54':scope='正幅数为早期快照。末态仅按 WW65 和 WW66'
 if k in ('DD23','DD34'):scope='中间预算，按总报与专题 r2 的最新分片覆盖。DD34 第2–4行为本次 MTR 实读情景'
 t.append((k,role,str(p),h,scope,' '.join(by[k])))
for nm,note in [('PLAN_CL1304_PUSH','缺 P9 两项独立绑定'),('WALK_CL1304_TIMESTAMP','旧脚本已替代'),('SIGN_WF_TRAIN_CL1304','现场观测已有后版'),('SUMMARY_CL1304','未在本句绑定两行清单原件')]:
 p=R/'work'/('gate_'+nm+'.txt')
 assert 'REFUSE' in p.read_text('utf8')
 t.append(('LOCAL','初版停发，仅本机',str(p),sha(p),note+'。以 r2 和相邻 PASS 为准',''))
p=R/'womd/DENSE_NDP_CL1304.md'
t.append(('LOCAL','初版已由 r2 取代',str(p),sha(p),'更正自动 N1 范围与动态资源。初稿不流转',''))
for who,scope in [('AutoBot 原保管及受控执行端','H 三份原始盲封、历史账与缓存、拟合包、组合、评估输入与 Q6'),('桌面保管','行政日志正本、旧方新方回执及受限确认。未重开，不列定位和摘要'),('Wayformer 原端','封存阵列、盲件、实际投影及所有逐窗内容。只对行政终态'),('MTR 原端','F/C 逐窗原始内容、模型张量和检查点本体。仅行政状态与既有汇总'),('DenseTNT、NDPNet 原端','旧源数据库、逐行片件、训练表本体和派生库。只取原许可汇总及控制'),('各模型正式读取方','真实数据、标签、真值、评分、盲态及独立服务秘密')]:
 t.append(('UNREAD',who,scope,'','按角色闭合，未读取，无放行',''))
if not (R/'TALLY_CL1304.tsv').exists():tab('TALLY_CL1304.tsv',t)
for d in ('auto','wayformer','womd','paper'):
 for p in sorted((R/d).iterdir()):
  if p.suffix not in ('.tsv','.diff','.py'):continue
  if p.name=='SEALED39.tsv':continue
  status='独立草稿或静态改动。未部署' if p.suffix!='.tsv' else '核对表'
  if p.name in ('PAIRS.tsv','SEGMENTS_0104.tsv'):status='早期现场表，终态见 ADMIN39 和 RECEIPT_WOMD'
  if p.name=='STORAGE.tsv':status='早期容量推算，动态更新见 DENSE_NDP 第28–30行'
  if p.name=='CAPACITY.tsv':status='占用推算。最新空闲量见总报'
  include(p,status)
for nm in ['OWNER_CL1304.txt','REGISTER_CL1304.tsv','DECISIONS_CL1304.tsv','TALLY_CL1304.tsv']:
 include(R/nm,'本轮原话、有效登记及范围')
for nm in 'record4.py context4.py render.py wfreceipts.py finishwf.py ndp4.py modules4.py eta4.py dense4.py paper4.py trace4.py early.tsv ETA.tsv TRACE.tsv registered.txt MTR_TRAIN_HITS.tsv commit.txt pushed.txt independent.txt'.split():
 p=R/'work'/nm
 status='本机复算来源，依赖 T5 原树。不得用作真实运行授权'
 if p.suffix=='.tsv':status='过程表，动态读数按总报及相应后版'
 if p.suffix=='.txt':status='原登记回执或登记列表，非新任务'
 include(p,status)
assert sha(R/'wayformer/ADMIN39.tsv')==sha(R/'wayformer/SEALED39.tsv')
assert len(readtsv(R/'wayformer/ADMIN39.tsv'))==39
for rel,(p,st) in reg.items():
 body=p.read_text('utf-8-sig')
 if p.suffix=='.py':ast.parse(body)
 if re.search('custody_local_only|OLD_CL1303_RELEASE|CONFIRMED_CL1303|NEW_CL1303_|BEGIN [A-Z ]*PRIVATE KEY|ghp_[A-Za-z0-9]+|AKIA[A-Z0-9]{16}|Authorization: Bearer |://[^/ ]+:[^/ ]+@',body,re.I):raise Exception('check '+rel)
zname='CL1304_20261216.zip'
index=[('member','absolute_path','bytes','sha256','status')]
for k,(p,s) in reg.items():index.append((k,str(p),p.stat().st_size,sha(p),s))
if not (R/'INDEX_CL1304.tsv').exists():tab('INDEX_CL1304.tsv',index)
check=readtsv(R/'INDEX_CL1304.tsv')
assert len(check)==len(reg) and all(sha(R/i['member'])==i['sha256'] for i in check)
with zipfile.ZipFile(R/zname,'x',compression=zipfile.ZIP_DEFLATED,compresslevel=9) as z:
 for name,(p,_) in reg.items():z.write(p,name)
 z.write(R/'INDEX_CL1304.tsv','INDEX_CL1304.tsv')
with zipfile.ZipFile(R/zname) as z:
 assert z.testzip() is None and len(z.namelist())==len(reg)+1
 for k in z.namelist():assert z.read(k)==(R/k).read_bytes()
print('ok',len(reg),'members + index',sha(R/zname),(R/zname).stat().st_size)
