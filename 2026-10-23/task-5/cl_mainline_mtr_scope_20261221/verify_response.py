"""Read local bytes only. No key, no network or billing action."""
from pathlib import Path
import json,hashlib,sys,re
root=Path(__file__).resolve().parent
bb=lambda k:(root/k).read_bytes()
sha=lambda b:hashlib.sha256(b).hexdigest()
read=lambda name:json.loads(bb(name+'.json'))
st=read('SENT');a=read('ACK');r=read('RECEIPT');p=read('request')
assert st['request_sha']==sha(bb('request.json'))
assert st['body_sha']==sha(bb('QUESTION.md'))==sha(p['input'].encode('utf-8'))
assert p['model']==st['model']==a['model']==r['model']=='gpt-6.3-astra'
assert p['reasoning']['effort']==st['reasoning']['effort']==a['effort']['effort']==r['reasoning']['effort']=='max'
assert p['max_output_tokens']==st['cap']==a['max_output_tokens']==r['max_output_tokens']==100000
assert a['id']==r['id']
assert all(bb(f).decode() in p['input'] for f in ['BRIEF.md','STACK.md'])
assert all('## '+name in bb('STACK.md').decode() for name in ['DenseTNT','NDPNet','MTR'])
assert r['file']=='ANSWER.md' and r['incomplete_details'] is None and r['status']=='completed'
out=bb('ANSWER.md');txt=out.decode('utf8')
assert len(out)==r['bytes']>0 and sha(out)==r['body_sha']
u=r['usage']
assert 0<u['output_tokens']<=p['max_output_tokens'] and u['input_tokens']+u['output_tokens']==u['total_tokens']
src=bb('consult.py').decode('utf8')
assert src.count("api('POST',")==1 and "api('GET','/v1/responses/'+token)" in src
records=['Local artifacts only. One stored submission, one response id, polling by GET. No billing inference.',
         r['model']+' '+r['reasoning']['effort']+' '+str(r['max_output_tokens'])+' '+r['status'],
         'request '+st['request_sha'],'packet '+st['body_sha']+' '+str(len(bb('QUESTION.md')))+' bytes',
         'output '+sha(out)+' '+str(len(out))+' bytes '+str(len(txt.splitlines()))+' lines',
         'created '+st['at']+' received '+r['received'],json.dumps(u,ensure_ascii=False)]
new=('\n'.join(records)+'\n').encode()
path=root/'CONSULT_CHECK.txt'
if path.exists():assert path.read_bytes()==new
else:path.write_bytes(new)
print(new.decode())
