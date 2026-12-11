from pathlib import Path
import json,hashlib,datetime,re,subprocess,os
T=Path('D:/Codex/2026-10-23/task-5');B=T/'cl286_noise_controls_execution';P=B/'amendment04_revision09_cl579a_n_r2c';R=P/'n_resume_records_cl579a';C=B/'cl579d_launch_records';O=B/'N_FINAL_REPORT_20261125';O.mkdir();(O/'records').mkdir()
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
prem=[]
def read(p,role='premise'):
 p=Path(p);v=p.read_bytes();prem.append(dict(path=str(p),sha256=hashlib.sha256(v).hexdigest(),role=role));return v
def load(p):return json.loads(read(p))
def put(n,v):
 with (O/n).open('x',encoding='utf-8') as f:f.write(v if isinstance(v,str) else json.dumps(v,ensure_ascii=False,indent=2))
dispatch=T/'DISPATCH_CL286_N_FINAL_REPORT_20261125.md';d=read(dispatch).decode();receipt=read(T/'CLAIMS_DISPATCH_CL286_N_FINAL_REPORT_20261125.txt').decode()
assert sha(dispatch)=='3d439f7c5cc00e9f4b579d80bdbb4e273c04cd3e861865918e207717204e301f' and receipt.strip().endswith('RESULT: PASS') and sha(dispatch) in receipt
checks=[]
for line in d.splitlines():
 if re.match(r'C\d+ \| sha \|',line):
  _,_,rel,h=[x.strip() for x in line.split('|')];p=T/rel;read(p);checks.append(dict(path=str(p),expected=h,observed=sha(p)));assert sha(p)==h
put('records/step0.json',checks)
plan=load(C/'ACCEPTANCE_PLAN.json');identity=load(C/'records/PLAN_IDENTITY.json');put('ACCEPTANCE_PLAN.json',read(C/'ACCEPTANCE_PLAN.json').decode())
stages=[(p,load(p)) for p in sorted((R/'stages').glob('*.json'))];s={v['event']:v['data'] for p,v in stages}
inv=R/'invocation_1795531020223083900_dc4b273bb8a345bd8649fd5b149e126b';native=load(inv/'NATIVE_RESULT.json');put('NATIVE_RESULT.json',read(inv/'NATIVE_RESULT.json').decode())
first=s['timeout'];final=s['validated']['final'];posts=[];decisions=[];stops=[]
for folder in sorted(R.glob('invocation_*')):
 for pattern,dest in [('decision_*.json',decisions),('controller_post_*.json',posts),('STOP_*.json',stops)]:
  for p in sorted(folder.glob(pattern)):dest.append(dict(path=str(p),sha256=sha(p),data=load(p)))
put('DECISIONS.json',decisions);put('CONTROLLER_POST.json',posts);put('STOPS.json',stops)
def receipts(x):return [dict(role=r['receipt']['role'],status=r['receipt']['payload'].get('status'),ack=r.get('ack') is not None) for r in x['receipts']]
p1=first['launch']['generation']==1 and first['terminal']['status']=='ack_timeout' and [x['role'] for x in receipts(first)]==['A1','A2','A3','B1','C1'] and not receipts(first)[-1]['ack']
p2=final['launch']['generation']==2 and first['run_id']==final['run_id']=='truth_run_01' and final['terminal']['status']=='completed' and len(receipts(final))==15 and all(x['ack'] and x['status']=='completed' for x in receipts(final))
p3=all(sum(v['event']==n+'_intent' for p,v in stages)==1 and s[n]['ack_rpcs']==0 for n in ['negative1','negative2'])
put('OBSERVATIONS.json',dict(P1=p1,P2=p2,P3=p3,first=first,final=final,negative1=s['negative1'],negative2=s['negative2'],plan_identity=identity,desktop_exit=load(C/'records/reboot_resume_08/resume.after.json')))
fetch=Path(native['comparison_evidence']);findex=[]
for p in sorted(fetch.rglob('*')):
 if p.is_file():findex.append(dict(path=str(p),size=p.stat().st_size,sha256=sha(p)))
put('FETCH_INDEX.json',findex)
expect=load(P/'n_payload/RAW_EXPECTATIONS.json');put('RAW_EXPECTATIONS.json',expect)
for name in ['p14_native_driver.py','n_payload/p14_compare.py','n_payload/p14_common.py']:
 text=read(P/name,'tooling').decode();put('records/'+Path(name).name+'.numbered.txt','\n'.join(f'{i}: {l}' for i,l in enumerate(text.splitlines(),1)))
put('TIMELINE.json',[dict(path=str(p),at=datetime.datetime.fromtimestamp(v['at'],datetime.timezone(datetime.timedelta(hours=8))).isoformat(),event=v['event']) for p,v in stages])
session=Path('C:/Users/12254/.codex/sessions/2026/11/19/rollout-2026-11-19T18-51-17-01a1f36e-a5a2-7350-bebc-94cd46eba177.jsonl');audit=[]
if session.exists():
 with session.open(encoding='utf-8') as f:
  for i,l in enumerate(f,1):
   try:v=json.loads(l)
   except ValueError:continue
   p=v.get('payload',{})
   if p.get('type')=='function_call':
    args=p.get('arguments','');audit.append(dict(line=i,name=p.get('name'),arguments=args,risky_tokens=re.findall(r'(?i)\b(?:ssh|rasdial|remove-item|rm|rmdir|move-item|sudo|kill|--resume)\b',args)))
put('SESSION_TOOL_SCAN.json',dict(source=str(session),scope='function_call payload only; no user messages or tool-result contents',calls=audit,limitations=['text-token scan is not shell semantic analysis','nested tools inside functions.exec remain in arguments; file reads are not reconstructed transitively','session continuation files not discovered outside exact named session']))
put('PREMISES.json',prem)
body='''# CL286 全规模合成 N 演练验收报告
Tier 1 - 错误签收会误导正式阶段裁定；以原件和未核项复查恢复。
Action: none

本包提交统筹复核，不授权正式真值阶段。结论：运行结果已完成且原生比较通过；P1–P3 的主要条件已从阶段原件复核，P4–P6 保留证据边界和待补核项，不能将本报告视为无条件全项签收。[C01][C02]

## 0 派发与矛盾
派发及 C01–C08 摘要逐项匹配，回执末行为 PASS；记录见 records/step0.json。没有发现派发理由与当前读取原件的直接矛盾。[C03]
delivery-gate-procedure 的本机技能文件未找到，已定向检索技能目录；该路由缺失记为未读，按明确派发继续独立的本地证据整理。本次没有 SSH、计算重跑或保护资料访问。[C04]

## 1 原计划与登记
原 ACCEPTANCE_PLAN.json 随包附上；登记信息和首次启动时间分别在 OBSERVATIONS.json 与 TIMELINE.json，登记早于首次启动。计划中的单字段反例是断言说明，不是本次新执行的故障注入。[C02][C05][C06]

## 2 P1–P6
P1：PASS。第 1 代终态 ack_timeout，回执 A1/A2/A3/B1/C1，C1 无应答；这是计划断点，不是 VPN 异常。原断言 driver 行 142；将 C1 ack 改为对象应被拒绝。[C02][C07]
P2：主要条件 PASS，控制端逐调用完整对齐待复核。两代同一 run，第二代 completed，15 角色均完成且应答。原断言 driver 行 128 及 validate；代次改为 1 不满足终态断言。所有 controller_post 与 decision 原件及字段已列入附件，未把本次附件汇集等同于独立逐调用验算。[C02][C07][C08][C09]
P3：PASS。两个 intent 各一次；foreign authoritative content 拒绝与锁冲突拒绝分别保留，ack_rpcs 均为零。原断言 driver 行 194 附近；RPC 列表加入一项会使零 RPC 断言失败。它们是实跑反例，与计划中的反例说明分开。[C02][C07]
P4：原生比较 PASS，独立逐种子 draws 日志复核 UNKNOWN。每种子期望见 RAW_EXPECTATIONS.json，原生 bytes、positive_slices、nonempty_P32_slices 见 NATIVE_RESULT.json；比较源码逐切片调用 reduce_draws，并核对 draws、NPZ 大小及有穷值。原断言 compare 行 62；draws 减一将失败。此报告不重新打开 NPZ 或重新计算。原生局限为未测大型部分临时文件清理、未模拟真正 OOM 杀进程。[C01][C10][C11]
P5：原生 formal_unchanged 为 true；最终编号依相同字节推出，未再次直接测量。完整启动前摘要/编号回执的独立闭合 UNKNOWN，未打开正式访问日志。原断言 driver 行 96、241；改变一字节会违反摘要断言。[C01][C05][C07]
P6：UNKNOWN（守卫范围已审，完整现场拒绝日志未闭合）。原生 real_HDF5_opens=0 是比较输出字段，不是独立系统级打开计数；Python audit guard 拒绝 .h5/.hdf5 与正式日志路径并输出 P14_DENIED，但不能据此证明所有绕过 Python audit 的原生访问为零。准备 stderr 与完整运行守卫记录尚未逐项闭合；不以成功运行替代全部证据。原断言 common 行 31 起；后缀变为 .h5 会在 open 前拒绝。[C01][C05][C12]

## 3 时间线与退出
TIMELINE.json 保留各阶段原时间及来源。第 1 代计划断点后继续第 2 代；服务器终态、桌面成功退出与比较结果均在 OBSERVATIONS.json / NATIVE_RESULT.json 分开。长路径首次停止保存在 STOPS.json；此前恢复裁定为背景，电脑重启后恢复没有重算 A1。后来 SSH 超时不能推翻先前已取回的完成原件，本包没有现场远端读数。[C01][C02][C06][C13]

## 4 控制端清单
DECISIONS.json 与 CONTROLLER_POST.json 包含所有已枚举 invocation 顶层相应文件的路径、摘要、完整内容，可按其中 generation/action 调用字段追溯；不覆盖未发现的其他层级文件。[C08][C09]

## 5 原生结果全文
NATIVE_RESULT.json 是原件逐字附件，非重新生成的原生结果。[C01]

## 6 前提、生成与未核项
PREMISES.json 列本次直接读取输入及角色；附件由 assemble_n_final_20261125.py 从现存本地原件生成。前提变化会影响所引用结论。未读项：路由技能、全量准备 stderr/guard 日志、逐份 controller_post 独立判定、P4 draws 现场日志、P5 原始前后回执链，以及原会话其他分片。未核项影响无条件签收，建议统筹保留这些条件。[C14][C15]

## 7 工具与范围审计
SESSION_TOOL_SCAN.json 为 Codex 自有工具元数据扫描，记录 exact session 来源、行号和命令文本候选；不能把关键词命中视为实际执行，也不能把没有命中视为无破坏性行为。历史包括 VPN 断开/重连、已授权 resume；本包没有执行这些历史命令。先前诊断脚本曾出现 GBK 打印异常、SSH 超时和执行策略拒绝，原会话已记录授权重试；本次只汇集历史，不重复尝试。扫描未完成全历史语义与范围逐条签收，明确保留审计缺口。[C04]

## 8 摘要交付
SHA256SUMS.txt 覆盖本包文件（不包含清单自身）；相邻 CLAIMS 是引用完整性门禁，不替代 P1–P6 科学验收。最终判定：有条件提交，P2/P4/P5/P6 与工具全历史审计仍需闭合，等待统筹签收。[C01][C02][C04]
'''
files=['NATIVE_RESULT.json','OBSERVATIONS.json','records/step0.json','SESSION_TOOL_SCAN.json','ACCEPTANCE_PLAN.json','TIMELINE.json','records/p14_native_driver.py.numbered.txt','CONTROLLER_POST.json','DECISIONS.json','RAW_EXPECTATIONS.json','records/p14_compare.py.numbered.txt','records/p14_common.py.numbered.txt','STOPS.json','PREMISES.json']
files.append('../assemble_n_final_20261125.py')
body+='\n```claims\n'+'\n'.join(f'C{i:02} | sha | {(O/n).resolve().relative_to(T).as_posix()} | {sha(O/n)}' for i,n in enumerate(files,1))+'\n```\n'
put('REPORT_CL286_N_FINAL.md',body)
env=os.environ.copy();env['T5_ROOT']=str(T)
q=subprocess.run([str(Path(os.sys.executable)),str(T/'cl637_reviewer_tools_v4/commit_gate.py'),str(O/'REPORT_CL286_N_FINAL.md'),'--expect-sha',sha(O/'REPORT_CL286_N_FINAL.md')],capture_output=True,env=env)
put('records/commit.stdout.txt',q.stdout.decode('utf-8','replace'));put('records/commit.stderr.txt',q.stderr.decode('utf-8','replace'))
put('SHA256SUMS.txt','\n'.join(f'{sha(p)}  {p.relative_to(O).as_posix()}' for p in sorted(O.rglob('*')) if p.is_file())+'\n')
print(json.dumps(dict(report=str(O/'REPORT_CL286_N_FINAL.md'),sha256=sha(O/'REPORT_CL286_N_FINAL.md'),manifest_sha256=sha(O/'SHA256SUMS.txt'),gate_rc=q.returncode)))
if q.returncode:print(q.stdout.decode('utf-8','replace'))
