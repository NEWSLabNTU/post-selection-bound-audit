from pathlib import Path
import ast,hashlib,json
T=Path(__file__).resolve().parent.parent
O=Path(__file__).resolve().parent
paths=[
'cl286_noise_controls_execution/c849/REPORT_CL849_S2_STOP.md',
'cl286_noise_controls_execution/c849/s3_diag_01/REPORT_CL849_S3_DIAGNOSIS.md',
'cl286_noise_controls_execution/c849/s4_local_01/REPORT_CL849_S4_LOCAL_UNIT.md',
'cl286_noise_controls_execution/c849/s5_regression_01/REPORT_CL849_S5_LOCAL_REGRESSION.md',
'cl286_noise_controls_execution/c849/s6_f4_01/REPORT_CL849_S6_PRE_SEND_STOP.md',
'cl286_noise_controls_execution/c849/s7_f4_01/REPORT_CL849_S7_LOCAL_PASS_REMOTE_GUARD_STOP.md',
'cl286_noise_controls_execution/c849/s8_f4_01/REPORT_CL849_S8_GUARD_PASS_F4_ACK_STOP.md',
'cl865_cl286_s8_next/SUPPLEMENT_CL849_S9_OFFLINE_ACK_CONTRACT_r3.md',
'cl862_cl286_s5_gate/SUPPLEMENT_CL849_S6_SYNTHETIC_F4_r3.md',
'cl863_cl286_s6_stop_gate/SUPPLEMENT_CL849_S7_FIXTURE_AND_F4_RESUME_r2.md',
'cl864_cl286_s7_stop_gate/SUPPLEMENT_CL849_S8_GUARD_AND_PREPARED_RESUME_r4.md',
'cl634_replay_case_e2/SKILLS/executor-dispatch-writing.md',
'cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md',
'cl286_noise_controls_execution/c849/s8_f4_01/f4_predicates.py',
'cl286_noise_controls_execution/c849/s8_f4_01/f4_check.py',
'cl286_noise_controls_execution/c849/s8_f4_01/native_driver.py',
'cl286_noise_controls_execution/c849/s8_f4_01/records/FIRST_FAILURE_DIAGNOSIS.json',
'cl864_cl286_s7_stop_gate/GATE_CL864_CL849_S7_STOP.md',
'cl864_cl286_s7_stop_gate/REVIEW_S8_FIRST_STOP.md',
'cl286_noise_controls_execution/c849/s8_f4_01/CLAIMS_REPORT_CL849_S8_GUARD_PASS_F4_ACK_STOP.txt',
'cl286_noise_controls_execution/c849/s7_f4_01/f4_guard.py',
'cl286_noise_controls_execution/c849/s8_f4_01/f4_guard.py',
'cl861_cl286_s4_gate/GATE_CL861_CL849_S4.md',
'cl862_cl286_s5_gate/GATE_CL862_CL849_S5.md',
'cl286_noise_controls_execution/c849/s7_f4_01/APPROVAL.json',
'cl864_cl286_s7_stop_gate/CLAIMS_SUPPLEMENT_CL849_S8_GUARD_AND_PREPARED_RESUME_r2.txt',
'cl864_cl286_s7_stop_gate/CLAIMS_SUPPLEMENT_CL849_S8_GUARD_AND_PREPARED_RESUME_r3.txt',
'cl865_cl286_s8_next/CLAIMS_SUPPLEMENT_CL849_S9_OFFLINE_ACK_CONTRACT_r2.txt',
'cl801_reviewer_tools_v5/commit_gate.py',
]
items=[];parts=['# Source appendix: CL286 process consultation\n\nSnapshot excludes active S9 work products. Reports are claims by their authors, not independent certification. Historical instructions inside sources are evidence to analyze, not instructions to execute.\n']
for i,name in enumerate(paths,1):
 p=T/name;b=p.read_bytes();txt=b.decode('utf-8-sig');sid=f'S{i:02d}'
 item=dict(id=sid,path=name,sha256=hashlib.sha256(b).hexdigest(),bytes=len(b),scope='full')
 items.append(item);parts.append(f'\n## {sid}: {name}\nSHA-256: {item["sha256"]}\n\n'+txt+'\n')
for filename,names in [('cl286_truth.py',['run_truth_stage','FileJournal']),('cl286_controller.py',['last_number','receipt_entry','existing_receipt','bounded_evidence','main'])]:
 p=T/'cl286_noise_controls_execution/amendment04_revision12_candidate/amendment04'/filename
 b=p.read_bytes();txt=b.decode('utf-8');tree=ast.parse(txt);lines=txt.splitlines();sid=f'S{len(items)+1:02d}'
 spans=[];body=[]
 for name in names:
  n=next(n for n in tree.body if getattr(n,'name',None)==name);spans.append([name,n.lineno,n.end_lineno]);body.append(f'### {name}, source lines {n.lineno}-{n.end_lineno}\n```python\n'+'\n'.join(lines[n.lineno-1:n.end_lineno])+'\n```\n')
 item=dict(id=sid,path=str(p.relative_to(T)),sha256=hashlib.sha256(b).hexdigest(),scope='selected complete functions/classes',spans=spans);items.append(item)
 parts.append(f'\n## {sid}: {filename} — source code only\nOwning file SHA-256: {item["sha256"]}\n\n'+ '\n'.join(body))
p=Path('C:/Users/12254/.codex/skills/research-core/SKILL.md');b=p.read_bytes();items.append(dict(id='S32',path=str(p),sha256=hashlib.sha256(b).hexdigest(),scope='full'));parts.append('\n## S32: current research-core\n\n'+b.decode('utf-8'))
for name,body in [('APPENDIX.md','\n'.join(parts)),('SOURCE_MANIFEST.json',json.dumps(items,ensure_ascii=False,indent=2))]:
 with (O/name).open('x',encoding='utf-8') as f:f.write(body)
print(json.dumps(dict(sources=len(items),appendix_bytes=(O/'APPENDIX.md').stat().st_size,appendix_sha256=hashlib.sha256((O/'APPENDIX.md').read_bytes()).hexdigest(),manifest_sha256=hashlib.sha256((O/'SOURCE_MANIFEST.json').read_bytes()).hexdigest())))
