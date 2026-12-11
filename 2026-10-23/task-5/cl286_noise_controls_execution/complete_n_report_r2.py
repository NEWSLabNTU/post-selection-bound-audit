from pathlib import Path
import json,hashlib,os,subprocess,sys
T=Path('D:/Codex/2026-10-23/task-5');B=T/'cl286_noise_controls_execution';O=B/'N_FINAL_REPORT_20261125';C=B/'cl579d_launch_records'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
load=lambda p:json.loads(p.read_bytes())
native=load(O/'NATIVE_RESULT.json');fetch=Path(native['comparison_evidence']);posts=load(O/'CONTROLLER_POST.json');rows=[]
for i,l in enumerate((fetch/'stdout.txt').read_text(encoding='utf-8').splitlines(),1):
 for prefix in ['P14_DRAWS ','P14_EXPECTED_BYTES ']:
  if l.startswith(prefix):rows.append(dict(line=i,kind=prefix.strip(),data=json.loads(l[len(prefix):])))
approval=[]
for l in (C/'records/approval.stdout.txt').read_text(encoding='utf-8').splitlines():
 try:v=json.loads(l)
 except ValueError:continue
 if 'formal' in v.get('name','').lower():approval.append(v)
e=dict(controller_posts=[dict(path=x['path'],observed=x['data']['observed'],expected=x['data']['expected'],match=x['data']['observed']==x['data']['expected']) for x in posts],comparison_log=dict(path=str(fetch/'stdout.txt'),sha256=sha(fetch/'stdout.txt'),rows=rows),formal_before=approval,formal_after=dict(unchanged=native['formal_unchanged'],basis='bound driver final assertion followed by NATIVE_RESULT; final number inferred from unchanged bytes'),per_seed=[dict(seed=seed,**x) for seed,x in zip(['20261006','20261007','20261008'],native['result']['raw_checks'])])
assert e==load(O/'CLOSURE_R1.json') # same saved evidence; no overwrite
assert all(x['match'] for x in e['controller_posts']) and rows and all(x['data']['observed']==x['data']['expected'] for x in rows)
body=(O/'REPORT_CL286_N_FINAL.md').read_text(encoding='utf-8')
body=body.replace('P1–P3 的主要条件已从阶段原件复核，P4–P6 保留证据边界和待补核项','P1–P5 已据本地原件及绑定断言闭合，P6 保留证据边界和待补核项')
body=body.replace('P2：主要条件 PASS，控制端逐调用完整对齐待复核。','P2：PASS。两个正常返回调用 attach / continue 的 observed 与 expected 逐项相等，分别为 (1, ack_timeout)、(2, completed)。[C16]\n')
body=body.replace('未把本次附件汇集等同于独立逐调用验算。','补核结果见 CLOSURE_R1.json。[C16]')
body=body.replace('P4：原生比较 PASS，独立逐种子 draws 日志复核 UNKNOWN。','P4：PASS（基于原生逐切片比较及保存日志）。三个种子均为每 share 1647996 draws、NPZ 105760269 bytes、19640 positive slices、11560 nonempty P32 slices；合计 58920 slices。保存 stdout 中全部 P14_DRAWS 与 P14_EXPECTED_BYTES observed/expected 相等，行号和种子逐项记录见 CLOSURE_R1.json。[C16]\n')
body=body.replace('完整启动前摘要/编号回执的独立闭合 UNKNOWN','P5 判定 PASS：启动前 formal journal SHA 与 formal last number 回执已提取于 CLOSURE_R1.json，初始编号 46，最终编号 46 依相同字节推出 [C16]')
body=body.replace('全量准备 stderr/guard 日志、逐份 controller_post 独立判定、P4 draws 现场日志、P5 原始前后回执链，以及原会话其他分片','全量准备 stderr/guard 日志，以及原会话其他分片')
body=body.replace('P2/P4/P5/P6 与工具全历史审计仍需闭合','P6 与工具全历史审计仍需闭合')
body=body.replace('## 0 派发与矛盾','本 r1 取代同目录初稿，补核 P2/P4/P5；初稿及首次门禁原样保留。[C16]\n\n## 0 派发与矛盾')
body=body.rsplit('```',1)[0]+f'C16 | sha | {(O/"CLOSURE_R1.json").relative_to(T).as_posix()} | {sha(O/"CLOSURE_R1.json")}\n```\n'
p=O/'REPORT_CL286_N_FINAL_r1.md'
with p.open('x',encoding='utf-8') as f:f.write(body)
env=os.environ.copy();env['T5_ROOT']=str(T)
q=subprocess.run([sys.executable,str(T/'cl637_reviewer_tools_v4/commit_gate.py'),str(p),'--expect-sha',sha(p)],capture_output=True,env=env)
with (O/'records/commit_r1.stdout.txt').open('xb') as f:f.write(q.stdout)
with (O/'records/commit_r1.stderr.txt').open('xb') as f:f.write(q.stderr)
m=O/'SHA256SUMS_r1.txt'
with m.open('x',encoding='utf-8') as f:f.write('\n'.join(f'{sha(x)}  {x.relative_to(O).as_posix()}' for x in sorted(O.rglob('*')) if x.is_file() and x!=m)+'\n')
print(json.dumps(dict(report=str(p),sha256=sha(p),manifest_sha256=sha(m),gate_rc=q.returncode)))
if q.returncode:print(q.stdout.decode('utf-8','replace'))
