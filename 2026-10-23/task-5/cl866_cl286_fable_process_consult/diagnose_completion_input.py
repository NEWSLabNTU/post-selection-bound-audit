from pathlib import Path
import hashlib,json
R=Path(__file__).resolve().parent/'api_01'
def sha(s):return hashlib.sha256(s.encode()).hexdigest()
a=json.loads((R/'AFTER.json').read_text())
p=json.loads((R/'PARAMS.json').read_text(encoding='utf-8'))['messages'][0]['content']
r=json.loads((R/'RESPONSE.raw.json').read_text(encoding='utf-8'))
t='\n\n'.join(x['text'] for x in r['content'] if x['type']=='text')
out=dict(request_expected=a['request_sha256'],request_json=sha(p),request_text_normalized=sha((R/'REQUEST.txt').read_text(encoding='utf-8')),answer_expected=a['answer_sha256'],answer_raw_json=sha(t),answer_text_normalized=sha((R/'RESPONSE.md').read_text(encoding='utf-8')),request_cr=p.count('\r'),request_lf=p.count('\n'))
with (R.parent/'COMPLETION_INPUT_DIAGNOSIS.json').open('x',encoding='utf-8') as f:json.dump(out,f,indent=2)
print(json.dumps(out))
