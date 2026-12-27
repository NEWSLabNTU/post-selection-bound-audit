from pathlib import Path
from hashlib import sha256
import json,re,sys
print("Python",sys.version,"Stdlib only. Local fixed formulas.")
source=Path(r'C:\Users\12254\.codex\sessions\2026\12\22\rollout-2026-12-22T12-20-01-01a2920b-47dc-7981-b42b-9c08a501e3d5_01a29bfa-4b2c-7060-8ef6-27208287a6f0.jsonl')
turn='D and g consultation and scientific review'
active=False
pattern=re.compile(r'\b(?:Remove-Item|Move-Item|Clear-Content|Set-Acl|Remove-Acl|Stop-Process|ssh|scp|sudo|rm|rmdir|del|shutil\.rmtree|os\.remove|unlink|rename|truncate|rmtree|kill|sftp|start-process)\b',re.I)

for pos,s in enumerate(source.open('rb'),1):
 if pos!=15173:continue
 item=json.loads(s)['payload']
 arg=item.get('input') or item.get('arguments')
 print('hit at',pos,'chars',len(arg),'expected 4311','command SHA',sha256(arg.encode()).hexdigest())
 for match in pattern.finditer(arg):print('matched lexical context',repr(arg[match.start()-45:match.end()+45]))
root=Path(__file__).resolve().parent
names=["PRIOR.md","records/prior_seal.txt","QUESTION.md","records/packet.txt","ACK.json","RECEIPT.json","ANSWER.md","records/api_single.txt","intake_dg.py","records/intake.txt","aggregate_audit.py","records/aggregate.txt","raw_layout.py","records/raw_layout.txt","parser_reason.diff","aggregate_menu.py","records/menu.txt","construct.py","records/construct.txt","certificate.py","records/certificate.txt","marginal.py","records/marginal.txt","panel.py","records/panel.txt","menu_value.png","consult.py","trace.py","records/trace.txt","pin_own.py","prepare_local.py","request.json","SENT.json","dual.py","records/dual.txt","compress.py","records/compress.txt"]
for i,n in enumerate(names,25):
 p=root/n
 print('local',i if i<58 else i+4,n,sha256(p.read_bytes()).hexdigest())
print('Files observed',len(names),'expected 37')
rec=json.loads((root/'RECEIPT.json').read_bytes());ack=json.loads((root/'ACK.json').read_bytes())
for name,v,e in [('receipt id matches single launch',rec['id']==ack['id'],True),('status',rec['status'],'completed'),('effort',rec['reasoning']['effort'],'max'),('model',rec['model'],'gpt-6.3-astra'),('output cap',rec['max_output_tokens'],120000),('response body',sha256((root/'ANSWER.md').read_bytes()).hexdigest(),rec['body_sha'])]:
 print(name,'observed',v,'expected',e)
 if v!=e:raise SystemExit(2)
print('RESULT: PASS')
