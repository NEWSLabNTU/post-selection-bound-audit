# -*- coding: utf-8 -*-
from pathlib import Path
import json,hashlib,re,os,subprocess,sys
O=Path(__file__).resolve().parent;T=O.parents[1];R=O/'records/p6_audit';B=O.parent
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
load=lambda p:json.loads(p.read_bytes())
def save(p,v):
 with p.open('x',encoding='utf-8') as f:f.write(v if isinstance(v,str) else json.dumps(v,ensure_ascii=False,indent=2))
audit=load(R/'tool_audit.json');session=Path(audit['source']);events={};outputs={}
with session.open(encoding='utf-8') as f:
 for i,l in enumerate(f,1):
  if i>audit['covered_lines'][1]:break
  v=json.loads(l);p=v.get('payload',{});typ=p.get('type');cid=p.get('call_id')
  if typ in ['function_call','custom_tool_call']:events[cid]=p
  elif typ in ['function_call_output','custom_tool_call_output']:outputs[cid]=p
rows=[]
for row in audit['candidate_rows']:
 p=events.get(row['call_id'],{});args=p.get('arguments',p.get('input',''));args=args if isinstance(args,str) else json.dumps(args)
 out=outputs.get(row['call_id'],{}).get('output','');out=out if isinstance(out,str) else json.dumps(out);normal=out.replace('\\"','"')
 codes=re.findall(r'(?:exit_code["\s:]+|exit code[ :]+)(-?\d+)',normal,re.I)
 commands=[]
 for m in re.finditer(r'"cmd"\s*:\s*("(?:\\.|[^"\\])*")',args):
  try:commands.append(json.loads(m[1]))
  except ValueError:pass
 actual=any(k in args for k in ['exec_command','subprocess.run','subprocess.Popen']) and not ('apply_patch' in args and not commands)
 refusal=bool(re.search(r'UnauthorizedAccess|approval.*reject|unsafe|refused',normal,re.I))
 status='实际调用' if actual else '文本提及/工具包装，命令执行未据此确认'
 if actual and refusal:status='执行结果未知（返回含拒绝，需区分本次与打印的历史）'
 if actual and not codes:status='执行结果未知（已发出调用，未提取终态）'
 rows.append(dict(call_id=row['call_id'],line=row['line'],time=row['time'],name=row['name'],nested=row['nested_tools'],categories=row['categories'],classification=status,exit_codes=codes,return_line=(row.get('return') or {}).get('line'),commands_count=len(commands),scope_hashes=[hashlib.sha256(c.encode()).hexdigest() for c in commands],ruling='historical ruling mapping UNKNOWN; N launch/resume governed by CL579d sections 3/4 and CL579e; user VPN instructions remain in conversation, not read by this scan',impact='indirect script effects and historical scope not fully closed; no clean-compliance verdict'))
save(R/'tool_audit_classified.json',dict(scope=audit['covered_lines'],source=str(session),rows=rows,classification_note='Command extraction is syntactic; no protected bodies or original payload copied. Missing action-specific ruling linkage remains UNKNOWN.'))
logs=load(R/'fetched_logs.json');code=load(R/'code_locations.json')
tables=['|阶段/文件|本地路径|字节|摘要|拒绝命中|覆盖边界|','|---|---|---:|---|---:|---|']
for x in logs['logs']:
 tables.append(f"|{'准备' if '179545158968' in x['path'] else '比较'} / {Path(x['path']).name}|`{x['path']}`|{x.get('bytes','UNKNOWN')}|`{x.get('sha256','UNKNOWN')}`|{len(x.get('denials',[]))}|完成后 fetch 整文件；不含两代 run.log|")
save(R/'log_coverage_table.md','\n'.join(tables))
save(R/'guard_table.json',dict(rows=[
dict(stage='preparation parent',entry='p14_prepare_remote.main',guard='approval then install_io_guard(ROOT), before build_full',redirect='prepare_N/stderr.txt; outer worker errors in runner.stderr.txt',coverage='fetched complete stdout/stderr; pre-install imports not covered by audit hook'),
dict(stage='baseline spawn children',entry='baseline_worker',guard='install_io_guard(case) at function start; h5py.File deny after FullRoles construction',redirect='inherits preparation stderr.txt',coverage='successful monitored child exit; per-child install marker not independently emitted'),
dict(stage='generation1',entry='p14_entry -> p14_runtime.install',guard='approval/config/enforce_resources then audit hook, h5py.File deny and scoring.H5Truth deny; before T.main',redirect='cases/N/truth_run_01/run.log append stdout+stderr',coverage='full local run.log not supplied by collect(); known snapshot tail cannot prove full interval'),
dict(stage='resume/gen2',entry='same p14_entry',guard='same install; spawn run_role inherits/reimports entry under spawn',redirect='same run.log append, not fresh per generation',coverage='full log unavailable; boundaries and rotation UNKNOWN'),
dict(stage='comparison',entry='comparison/p14_prepare_remote adapter and p14_compare.main',guard='p14_compare installs audit hook before cfg/read comparison',redirect='comparison/prepare_N/stderr.txt; outer runner stderr separate',coverage='complete fetched compare logs; real_HDF5_opens literal field in p14_compare, not counter')],suggested='UNKNOWN',missing='/home/thsxw/cl131/cl286_noise_controls_execution/cl579a_p14_n_r2c_01/cases/N/truth_run_01/run.log',condition='separate coordinator ruling for exact read-only full log retrieval and identity/length check; no SSH in this task'))
body='''# CL286 P6 与工具历史补证
Tier 1 - 覆盖误判会影响访问裁定；保留缺口并由统筹复核。
Action: none

## 结论及第 0 步
派发与回执一致、C01–C11 全部摘要匹配；原计划要求准备 stderr 与运行 run.log，本派发没有改变该口径。建议 P6 维持 UNKNOWN；工具历史为部分覆盖，不能签成全历史合规。P1–P5 沿用统筹已签收结论。本次没有远端请求或计算重跑。[C01][C02][C03]

## P6 守卫覆盖表
|阶段|入口与生效点|输出去向|本地证据与判定|
|---|---|---|---|
|准备父进程|prepare_remote.main 的 approval 后安装 audit hook，build_full 前生效|prepare_N/stderr.txt|完成后全文件已取回；安装前 imports 不在 hook 时段内|
|准备三个 baseline 子进程|spawn 后 baseline_worker 首先安装 hook；FullRoles 构造后设 h5py.File sentinel|继承准备 stderr.txt|准备日志无拒绝命中，但没有每个子进程独立安装事件记录|
|第一代|p14_entry 调用 runtime.install，hook 与 HDF5/H5Truth sentinel 在 T.main 前安装|cases/N/truth_run_01/run.log，stdout/stderr 合流追加|完整日志缺件；不能用准备 stderr 替代|
|接续及第二代|同一入口重新安装；角色用 spawn|同一个 run.log 追加|未闭合分代时段、子进程覆盖及日志完整性|
|比较|compare.main 安装 hook 后读取比较配置与结果|comparison/prepare_N/stderr.txt|比较的空 stderr 不覆盖实际运行两代|

上述静态定位、进程入口与缺件条件详见 guard_table.json；代码行号及源摘要在 code_locations.json。未新增系统级跟踪条件。[C04][C05]

完整长度/摘要表为 log_coverage_table.md；对应原件字段、worker PID、launch、done、exit 和本地路径在 fetched_logs.json。准备 worker 与比较 worker 的 runner.stderr.txt 覆盖外层 worker；stderr.txt 覆盖其 subprocess.run 的子程序。取回算法读取完整文件并校验摘要，无尾部截取；但没有独立轮换历史证明。16 个已读取日志/元数据文件中未检出 P14_DENIED，所检查完整文本中的拒绝事件数为零；该观察不能代表未取回的运行日志。拒绝应算尝试被挡，不等于成功打开。[C06][C07]

原生 real_HDF5_opens=0 在比较源码中直接写入结果，不能替代运行日志。建议 UNKNOWN 的具体原因是第一代及第二代 run.log 完整覆盖缺失；准备与比较原件已补，不能再笼统写作所有 stderr 都缺失。没有找到证明实际打开真实 H5 的相反证据，不建议 FAIL。[C04][C05][C06]

## 工具审计表
详细逐候选表见 tool_audit_classified.json；原始关联元数据在 tool_audit.json。两表不复制原始载荷、聊天正文或可能受保护的返回正文。[C08][C09]

|范围/动作|证据与分类|约束/影响|
|---|---|---|
|同一线程原分片|精确 source 路径；session_meta id 匹配；行 1–19672；2483 次调用、2482 个同 call_id 返回|缺返回的一项和没有续段指针的其他时间区段保留未知|
|嵌套 functions.exec / 批量命令|记录 nested tool 名称、参数摘要、命令个数、返回行与退出码|不能从文字提及推成实际调用；脚本间接作用未完全透析|
|读取范围候选|逐调用编号与哈希定位，不复制路径载荷|未完成全历史逐裁定的对象范围匹配，UNKNOWN|
|VPN / SSH / retry|实际工具调用与文本提及分开；返回含拒绝或无终态者保留未知|此前 VPN 用户授权不由此次聊天正文重读验证；不能将历史返回中的拒绝字样直接判为本次拒绝|
|resume 与进程操作|历史 N 恢复管辖文本为 CL579d §4、CL579e；本次没有执行|逐调用授权与实际副作用仍待统筹定向复核，不能仅凭退出零判合规|
|破坏性关键词|候选保留在分类表；不把脚本源码中的 terminate/rm 等文字等同实际发生|无全历史语义闭合结论|

本次覆盖起点为 source 的 session_meta；连续性证据只到该单一分片的逐行工具记录，没有从会话库探索其他文件。返回配对不代表工具结果内容已获语义验收。退出码提取做了 JSON 转义归一化；旧扫描未识别的返回仍保留旧文件，不改历史判据。[C08][C09][C10]

## 缺件及以后定点条件
已知远端缺件：`/home/thsxw/cl131/cl286_noise_controls_execution/cl579a_p14_n_r2c_01/cases/N/truth_run_01/run.log`。需统筹另行裁定后定点只读取回，并记录字节长度、摘要、来源身份及是否轮换，才能核两代实际日志的完整时段与拒绝对象；本次不发送请求。其他会话分片位置未知，不扩大搜索。[C04][C08]

## 工程偏离、前提和生成
本次曾误写准备代码文件名 p14_prepare.py，返回不存在；随后沿已读取 worker 明确指向的 p14_prepare_remote.py 读取，没有根目录探索。此错误不影响既存运行。两层明确 invocation/fetched 定向列名来自 collect() 的固定生成规则，没有递归搜索。[C05][C06]
inputs.json 记录逐输入路径、字节、摘要；前提为派发、管辖文本、守卫/重定向源码与已取回日志；工具为两个新增本地脚本；背景为统筹有条件接收裁定。每项表格的引用分别绑定相应附件；生成只读取上述原件及 exact session 的工具/关联状态元数据。未读项为聊天正文、保护资料、其他会话分片、完整运行日志；没有把未读项写成不存在。[C01][C11][C10]

## 交付与建议
提交补证并停止，等待统筹复核：P6 UNKNOWN；工具历史覆盖 PARTIAL/UNKNOWN。准备日志缺口已收窄，运行日志及全历史审计仍未闭合。文档门禁只检查引用完整性，不是正式访问放行。[C04][C08][C09]
'''
files=[R/'step0.json',T/'GATE_CL286_N_FINAL_R1_CONDITIONAL.md',O/'ACCEPTANCE_PLAN.json',R/'guard_table.json',R/'code_locations.json',R/'fetched_logs.json',R/'log_coverage_table.md',R/'tool_audit.json',R/'tool_audit_classified.json',Path(__file__),R/'inputs.json',O/'audit_p6_local.py']
body+='\n```claims\n'+'\n'.join(f'C{i:02} | sha | {p.relative_to(T).as_posix()} | {sha(p)}' for i,p in enumerate(files,1))+'\n```\n'
p=O/'ADDENDUM_P6_TOOL_AUDIT.md';save(p,body)
env=os.environ.copy();env['T5_ROOT']=str(T)
q=subprocess.run([sys.executable,str(T/'cl637_reviewer_tools_v4/commit_gate.py'),str(p),'--expect-sha',sha(p)],capture_output=True,env=env)
save(R/'commit.stdout.txt',q.stdout.decode('utf-8','replace'));save(R/'commit.stderr.txt',q.stderr.decode('utf-8','replace'))
receipt=O/'CLAIMS_ADDENDUM_P6_TOOL_AUDIT.txt'
newfiles=[p,receipt,O/'audit_p6_local.py',Path(__file__)]+[x for x in R.iterdir() if x.is_file()]
m=O/'SHA256SUMS_P6_TOOL_AUDIT.txt';save(m,'\n'.join(f'{sha(x)}  {x.relative_to(O).as_posix()}' for x in newfiles)+'\n')
print(json.dumps(dict(report=str(p),sha256=sha(p),manifest=str(m),manifest_sha256=sha(m),gate_rc=q.returncode)))
if q.returncode:print(q.stdout.decode('utf-8','replace'))
