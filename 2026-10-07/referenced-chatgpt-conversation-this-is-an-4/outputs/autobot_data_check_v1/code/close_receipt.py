import sys,json,time,hashlib,os
from pathlib import Path
N=Path('/root/autodl-tmp/autobot_data_check_v1');host=sys.argv[1]
active=[]
for line in (N/'logs/pids.jsonl').read_text().splitlines():
 r=json.loads(line);p=Path('/proc')/str(r['pid'])
 if p.exists():
  cmd=(p/'cmdline').read_bytes().replace(b'\0',b' ').decode(errors='replace')
  if 'autobot_data_check_v1' in cmd or any(str(x) in cmd for x in r.get('command',[]) if len(str(x))>15):active.append(dict(pid=r['pid'],command=cmd))
assert not active,active
hash_file=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
receipt=dict(host=host,time=time.time(),report_sha256=hash_file(N/'report.md'),task_recorded_processes_active=active,formal_training_started=False,release=False,reason='46 production frame identity exclusions await human classification',engineering_revision='only three approved classification cases; original table unchanged')
(N/'FINAL_RECEIPT.json').write_text(json.dumps(receipt,ensure_ascii=False,indent=1))
print(json.dumps(receipt,ensure_ascii=False))
