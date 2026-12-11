from pathlib import Path
import json,hashlib,re,datetime
T=Path('D:/Codex/2026-10-23/task-5');B=T/'cl286_noise_controls_execution';P=B/'amendment04_revision09_cl579a_n_r2c';O=B/'N_FINAL_REPORT_20261125';R=O/'records/p6_audit';R.mkdir()
sha=lambda b:hashlib.sha256(b).hexdigest();inputs=[]
def read(p):
 p=Path(p);b=p.read_bytes();inputs.append(dict(path=str(p),bytes=len(b),sha256=sha(b)));return b
def load(p):return json.loads(read(p))
def save(n,v):
 with (R/n).open('x',encoding='utf-8') as f:json.dump(v,f,ensure_ascii=False,indent=2)
d=read(T/'DISPATCH_CL286_N_P6_AUDIT_ADDENDUM_20261125.md');receipt=read(T/'CLAIMS_DISPATCH_CL286_N_P6_AUDIT_ADDENDUM_20261125.txt').decode()
assert sha(d)=='0056958023acd982d0b3564f2b54500079cb771f8ae921c59a9b45640fdca2d4' and sha(d) in receipt and receipt.strip().endswith('RESULT: PASS')
checks=[]
for line in d.decode().splitlines():
 if re.match(r'C\d+ \| sha \|',line):
  cid,_,rel,h=[x.strip() for x in line.split('|')];b=read(T/rel);checks.append(dict(claim=cid,observed=sha(b),expected=h));assert sha(b)==h
save('step0.json',checks)
source_names=['p14_native_driver.py','p14_resume_transport.py','p14_inventory_remote.py','n_payload/p14_prepare_control.py','n_payload/p14_detached_worker.py','n_payload/p14_prepare_remote.py','n_payload/p14_entry.py','n_payload/p14_runtime.py','n_payload/p14_roles.py','n_payload/p14_common.py','n_payload/p14_compare.py','n_payload/candidate/cl286_truth.py']
code=[]
for name in source_names:
 b=read(P/name);text=b.decode();lines=[dict(line=i,text=l) for i,l in enumerate(text.splitlines(),1) if re.search(r'install_io_guard|P14_DENIED|h5py.File|H5Truth|run.log|stdout|stderr|spawn|p14_entry|def install|def main|def baseline_worker',l)]
 code.append(dict(path=str(P/name),sha256=sha(b),lines=lines))
save('code_locations.json',code)
# collect() produces immediate invocation/fetched_* directories; no recursive traversal.
state=P/'n_resume_records_cl579a';logs=[];listing=[]
for inv in state.iterdir():
 if not inv.is_dir() or not inv.name.startswith('invocation_'):continue
 for folder in inv.iterdir():
  if not folder.is_dir() or not folder.name.startswith('fetched_'):continue
  listing.append(str(folder))
  for name in ['launch.json','worker.json','done.json','exit.json','stdout.txt','stderr.txt','runner.stdout.txt','runner.stderr.txt']:
   p=folder/name
   if not p.is_file():logs.append(dict(path=str(p),exists=False));continue
   b=read(p);text=b.decode('utf-8','replace');hits=[dict(line=i,event=l[:600]) for i,l in enumerate(text.splitlines(),1) if 'P14_DENIED' in l]
   metadata=json.loads(b) if name.endswith('.json') else None
   logs.append(dict(path=str(p),bytes=len(b),sha256=sha(b),lines=len(text.splitlines()),denials=hits,metadata=metadata,coverage='full fetched file per collect(), not a run.log; rotation not independently observed'))
save('fetched_logs.json',dict(discovery='two explicit immediate iterdir levels; collect() naming rule',folders=listing,logs=logs))
scan=load(O/'SESSION_TOOL_SCAN.json');session=Path(scan['source']);calls={};returns={};metas=[];bounds=[];line_count=0
with session.open(encoding='utf-8') as f:
 for i,l in enumerate(f,1):
  line_count=i
  try:v=json.loads(l)
  except ValueError:continue
  p=v.get('payload',{});typ=p.get('type');stamp=v.get('timestamp')
  if v.get('type')=='session_meta':metas.append(dict(line=i,timestamp=stamp,id=p.get('id'),source=p.get('source'),forked_from_id=p.get('forked_from_id')))
  if typ in ['function_call','custom_tool_call']:
   args=p.get('arguments',p.get('input',''));args=args if isinstance(args,str) else json.dumps(args);cid=p.get('call_id',str(i))
   nested=re.findall(r'tools\.([A-Za-z_][A-Za-z_0-9]*)\s*\(',args)
   cats=[x for x,rx in [('VPN',r'rasdial|NEWSLAB'),('SSH',r'\bssh|10\.4\.42\.241'),('resume',r'--resume|resume_after_reboot|cl579e_resume'),('destructive',r'(?i)\b(?:rm|rmdir|Remove-Item|Move-Item|kill|sudo)\b'),('scope',r'Get-ChildItem|rg |rglob|iterdir|Get-Content|read_text|read_bytes'),('retry',r'retry|RemoteSigned')] if re.search(rx,args)]
   calls[cid]=dict(call_id=cid,line=i,time=stamp,name=p.get('name'),nested_tools=nested,categories=cats,argument_sha256=sha(args.encode()),payload_not_copied=True)
  elif typ in ['function_call_output','custom_tool_call_output']:
   out=p.get('output','');out=out if isinstance(out,str) else json.dumps(out);cid=p.get('call_id')
   # retain status metadata, never output body
   returns[cid]=dict(line=i,time=stamp,output_sha256=sha(out.encode()),exit_codes=re.findall(r'(?:exit_code["\s:]+|exit code[ :]+)(-?\d+)',out,re.I),denial=bool(re.search(r'UnauthorizedAccess|approval.*reject|unsafe|refused',out,re.I)),timeout=bool(re.search(r'timed out|TimeoutExpired',out)),session_ids=re.findall(r'session_id["\s:]+(\d+)',out))
rows=[]
for cid,c in calls.items():
 if not c['categories']:continue
 out=returns.get(cid);c['return']=out
 c['classification']='执行结果未知' if out is None or not out['exit_codes'] else ('已拒绝/含拒绝证据，是否历史引用待复核' if out['denial'] else '实际工具调用，返回状态见关联记录')
 c['indirect_effects']='未由关键词推定脚本副作用；未读取无来源脚本';rows.append(c)
save('tool_audit.json',dict(source=str(session),session_meta=metas,covered_lines=[1,line_count],calls_total=len(calls),linked_returns=sum(cid in returns for cid in calls),candidate_rows=rows,unknown_intervals='No continuation pointer found in session_meta; completeness across other fragments UNKNOWN',continuity='same exact source path and session id only; no session library traversal',chat_bodies_read=False))
save('inputs.json',inputs)
save('identity.json',dict(script_sha256=sha(Path(__file__).read_bytes()),observed_at=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).isoformat(),expected_remote_calls=0,observed_remote_calls=0))
print(json.dumps(dict(fetched_folders=listing,logs=len(logs),denials=sum(len(x.get('denials',[])) for x in logs),calls=len(calls),candidates=len(rows),session_meta=metas)))
