from pathlib import Path
import json,sys,hashlib,stat,os,datetime
p=Path(__file__).resolve().parent
def verify(f,h):
 b=f.read_bytes()
 k=hashlib.sha256(b).hexdigest()
 print(f.name,k,'expected',h); assert k==h
 return b
verify(p/'PRIOR.md','67d6f7fbeedde55255ecc8add48fed7378c90ae65f0fd23a03c3befbb8a37f0f')
assert (p/'PRIOR.md').stat().st_file_attributes&stat.FILE_ATTRIBUTE_READONLY
verify(p/'records/prior_seal.txt','48658cbe7b175e567f330a629c1f9d1b3dbac7b188d1eaf4f7c0810657439c4f')
text=verify(p/'QUESTION.md','7eeafa46a35c6ba60df671e03fb88043eaede15742c192fa9efa647ee8d72ab6').decode()
runner=verify(Path('cl_mainline_consult_strengthen_20261225/exec/consult.py'),'a8226728adfb2f263da04a9dd3536a3da3590ff592199aff1edc85d91763d36d')
assert all(k not in text for k in ['D:/','D:\\','10.4.','OPENAI_API_KEY','_PRIVATE','0.9053','0.5913','–3.739','-3.739','−3.739'])
req=dict(model='gpt-6.3-astra',reasoning={'effort':'max'},max_output_tokens=120000,background=True,input=text)
for k,b in [('consult.py',runner),('request.json',json.dumps(req,ensure_ascii=False).encode())]:
 with (p/k).open('xb') as f:f.write(b)
 verify(p/k,hashlib.sha256(b).hexdigest())
rec=json.loads((p/'request.json').read_bytes())
assert rec==req
print('actual, expected equal',rec==req,{k:v for k,v in rec.items() if k!='input'},'bytes',len(rec['input'].encode()),'no other material')
print('RESULT: PASS')