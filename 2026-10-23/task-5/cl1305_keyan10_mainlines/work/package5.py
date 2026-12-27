from context5 import *
import zipfile,ast,collections
parts={'sum':'SUMMARY_CL1305.md','a':'auto/PAIR_CL1305.md','wf':'wayformer/FIRST_CL1305.md','read':'readers/READERS_CL1305.md','ops2':'site/OPERATIONS_CL1305_r2.md'}
reg={};used={};by=collections.defaultdict(list)
def include(p,s):
 n=p.relative_to(R).as_posix()
 assert p.is_file() and n not in reg and p.resolve().is_relative_to(R)
 reg[n]=(p,s)
for name,m in parts.items():
 p=R/m;a=p.with_name('CLAIMS_'+p.stem+'.txt')
 g=R/'work'/('gate_'+p.stem+'.txt')
 assert lines(a)[-1]=='RESULT: PASS' and lines(a)[1].endswith(sha(p))
 assert 'RESULT: PASS' in lines(g) and sha(p) in g.read_text('utf8')
 include(p,'现行，正文是解释口径。无启动效力')
 include(a,'相邻回执，绑定现行正文字节')
 for x in readtsv(R/'work'/(name+'.refs')):
    k=x['code'];f=Path(x['path'])
    assert f.is_relative_to(T) and sha(f)==x['sha256'],k
    assert used.setdefault(k,(f,x['sha256']))==(f,x['sha256'])
    by[k].append(p.stem+'/'+x['claim'])
print('claims',sum(map(len,by.values())),'codes',len(by),'paths',len(set(x[0]for x in used.values())))
ctx=['WW00','Q13','ZA04']
inc=['YS09','YS10','YS23','YS24']
assert min(ctx,key=lambda k:sha(identify(k)))=='WW00'
assert min(inc,key=lambda k:sha(identify(k)))=='YS10'
assert 'v0.5' in row('WW00',32) and '私下封存' in row('WW00',32)
assert 'pid' in row('YS10',5) and 'status 0' in row('YS10',11) and 'GPU-' not in '\n'.join(doc('YS10')[5:])
for k in ctx+inc:
 used[k]=(identify(k),sha(identify(k)))
t=[('编号','类别','T5绝对定位或边界','SHA256','核验层级和适用范围','被引用处')]
for k,(p,h) in sorted(used.items()):
 role='本机原件或复算来源'
 note='已验摘要。按所引段落使用，全文哈希核验不等同全文审读、程序验收或操作许可'
 if k in ctx:role='协调背景'
 if k in inc:role='现场附带闭合'
 if k=='WW00':note='同类最小SHA。复核第32行旧计划有v0.5、训练私封待派，不当成有效签署'
 if k=='YS10':note='同类最小SHA。139第一次第5至11行无计算PID且命令成功，再与YS24对照'
 if k[:2]=='YS' and k not in inc:role='原许可只读现场及命令，原文件留机'
 if k in ('YS01','YS07','YS08','DB05','AX02','WW54'):note='以前状态或规划假设。当前采用 OPERATIONS_CL1305_r2、ETA_r2、DISK_0236 和本轮总报'
 if k in ('ZA00','ZA07'):role='负责人原话'
 if k=='ZA01':role='主线总表转达，效力按REGISTER拆分'
 if k in ('ZA02','ZZ02'):role='本轮范围与最小待签；不扩大任何权限'
 if p.is_relative_to(R) and p.suffix=='.py':role='仅供静态检查或既有行政材料复算'
 t.append((k,role,str(p),h,note,' '.join(by[k]) or '背景／收尾抽查'))
for p in (R/'work/gate_OPERATIONS_CL1305.txt',R/'site/OPERATIONS_CL1305.md',R/'site/ETA.tsv'):
 t.append(('LOCAL','早版，仅本机，禁用',str(p),sha(p),'早期动态量已由本批后版替换，仅保留审计。',''))
for scope in [
 ('AutoBot 原端','H 正件、原缓存、历史账、盲参数、组合和Q6实际输出'),
 ('桌面保管','正本、实尾和受限交接凭据，未重开，不列摘要和定位'),
 ('Wayformer 原端','封存阵列、实际投影、私封、逐窗对象或参数'),
 ('MTR 原端','原 F/C 明细内容、三颗权重、张量和检查点本体'),
 ('DenseTNT 和 NDPNet 原端','数据库、原行、训练表、分片和派生件本体'),
 ('正式读取和独立端','用户真实数据、真值与标签、评分源、秘密和凭据')]:
 t.append(('UNREAD',*scope,'','按原职责闭合，未接触，无放行',''))
for tool,why in [('reconcile5','原索引与正式点值算术'),('evidence5','既有行政证据和代码关键词命中'),('module5','原模块及引用到完整修订候选'),('hcheck','原装载器声明到投影、内存预算与候选基础副本，最终版另见OVERLAY'),('plan5','前版树、原始脚本和容量情景'),('late5','后版容量与现场取证对照，候选AST'),('eta5r2','后版ETA'),('count5','获准进度原文到分片计数')]:
 p=R/'work'/(tool+'.py')
 t.append(('TOOL','生成依据，未授重做',str(p),sha(p),why,'context5 + 离线脚本。原执行路径为PC，禁重复现场读取或覆盖'))
for d in ('auto','wayformer','site','dense','readers','wf142','evidence'):
 for p in sorted((R/d).rglob('*')):
    if p.suffix not in ('.tsv','.py','.diff') and p.name!='MODULE_WOMD_v0_5_CL1305_DRAFT.txt':continue
    if p.name=='ETA.tsv':continue
    msg='本轮实施准备，独立草稿，未签未部署' if p.suffix!='.tsv' else '证据表，按对应报告解释'
    if p.name in ('PEAK.tsv','DISK.tsv'):msg='历史场景，实际容量由现场报告r2更新'
    include(p,msg)
for nm in ('OWNER_CL1305.txt','RELAY_CL1305.txt','REGISTER_CL1305.tsv','DECISIONS_CL1305.tsv','CHECKS_CL1305.tsv','STATIC.tsv','RETURN_AUTH.txt'):
 include(R/nm,'原话、职责、待决或复算证据。转达与批准范围以 REGISTER 为准')
for nm in 'context5 render reconcile5 count5 eta5r2 evidence5 module5 plan5 hcheck late5'.split():
 include(R/'work'/(nm+'.py'),'生成来源。依赖本机原证，不是实际操作入口')
for r in readtsv(R/'STATIC.tsv'):
 assert sha(R/r['file'])==r['sha256']
if not (R/'TALLY_CL1305.tsv').exists():tab('TALLY_CL1305.tsv',t)
assert len(readtsv(R/'TALLY_CL1305.tsv'))==len(t)-1
include(R/'TALLY_CL1305.tsv','证据定位、范围与按角色未开清单')
for n,(p,s) in reg.items():
 body=p.read_text('utf-8-sig')
 if p.suffix=='.py':ast.parse(body)
 if re.search('custody_local_only|OLD_CL1303_RELEASE|CONFIRMED_CL1303|NEW_CL1303_|BEGIN [A-Z ]*PRIVATE KEY|ghp_[A-Za-z0-9]+|AKIA[A-Z0-9]{16}|Authorization: Bearer |://[^/ ]+:[^/ ]+@',body,re.I):raise Exception('review required '+n)
idx=[('member','absolute_path','bytes','sha256','status')]+[(n,str(p),p.stat().st_size,sha(p),s)for n,(p,s) in reg.items()]
if not (R/'INDEX_CL1305.tsv').exists():tab('INDEX_CL1305.tsv',idx)
q=readtsv(R/'INDEX_CL1305.tsv')
assert len(q)==len(reg) and all(sha(R/x['member'])==x['sha256'] for x in q)
with zipfile.ZipFile(R/'CL1305_20261216.zip','x',compression=zipfile.ZIP_DEFLATED,compresslevel=9) as z:
 for n,(p,s) in reg.items():z.write(p,n)
 z.write(R/'INDEX_CL1305.tsv','INDEX_CL1305.tsv')
with zipfile.ZipFile(R/'CL1305_20261216.zip') as z:
 assert z.testzip() is None and len(z.namelist())==len(reg)+1
 for n in z.namelist():assert z.read(n)==(R/n).read_bytes()
print('OK',len(q),'members + index',sha(R/'CL1305_20261216.zip'))
