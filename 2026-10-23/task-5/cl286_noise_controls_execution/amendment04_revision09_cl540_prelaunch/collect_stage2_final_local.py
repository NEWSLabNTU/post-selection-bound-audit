"""Final local evidence only after P2 retry preparation fails; no new test/SSH."""
from pathlib import Path
import datetime,hashlib,json,re
C=Path(__file__).resolve().parent;R=C/'records';B=C.parent
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def read(n):return json.loads((R/n).read_bytes())
formal=B.parent/'cl149_seed2_usability_gate/DEV_TRUTH_ACCESS_LOG.md';raw=formal.read_bytes();text=raw.decode('utf-8-sig');numbered=list(re.finditer(r'^##\s*第\s*(\d+)\s*条.*$',text,re.M));tail=text[numbered[-1].end():] if numbered else ''
source_records=[]
manifest=B/'SHA256SUMS_CL286_REVISION_09_CL540_STAGE1.txt'
for line in manifest.read_text(encoding='utf-8').splitlines():
    expected,path=line[:64],line[66:]
    if '/amendment04_revision09_candidate_r1/' in path.replace('\\','/'):
        p=Path(path);actual=sha(p);source_records.append(dict(path=str(p),expected_sha256=expected,actual_sha256=actual,equal=expected==actual))
result=dict(at=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).isoformat(),status='P12_P9_P13_DONE_P2_HARNESS_RETRY_STOPPED',P12_P9=read('P12_P9_RESUMED_RESULT.json'),P13=read('P13_RESULT.json'),first_P2_error=read('p2_native.after.json'),P2_retry=read('p2_retry_check.supervisor.after.json'),pipeline_stop=read('stage2_after_p2_fix.STOP.json'),candidate_r1_files=source_records,formal_log=dict(path=str(formal),sha256=hashlib.sha256(raw).hexdigest(),initial_P2_sha256=read('p2_native.before.json')['formal_sha256'],same_as_P2_start=hashlib.sha256(raw).hexdigest()==read('p2_native.before.json')['formal_sha256'],last_number=int(numbered[-1][1]) if numbered else None,level2_headings_after_last_number=len(re.findall(r'^##\s+',tail,re.M))),later_step_completion_records={name:(R/name).exists() for name in ('P3_RESULT.json','p5.after.json','p6.after.json','p7.after.json')},local_retry_root_exists=(B/'p2c540_02').exists(),no_additional_remote_call_after_retry_failure=True)
with (R/'STAGE2_FINAL_LOCAL_EVIDENCE.json').open('x',encoding='utf-8') as f:json.dump(result,f,ensure_ascii=False,indent=2)
print(json.dumps(dict(status=result['status'],candidate_files=len(source_records),candidate_files_matching=sum(r['equal'] for r in source_records),formal_log=result['formal_log'],later_step_completion_records=result['later_step_completion_records'],local_retry_root_exists=result['local_retry_root_exists']),ensure_ascii=False))
