"""Review two local consultation receipts. No network or credentials. python -B -u api_receipts.py"""
from pathlib import Path
import json,sys
from hashlib import sha256
d=Path(__file__).resolve().parent
print(sys.version)
expected='dcbd0d00c2b9b8bccba156ff387fa8196cde065f76b81f1a57dc476e45e80e33'
for model,provider,payload,eff,cap,stop in [('gpt-6.3-astra','openai','c213f1375b1f31b866f8975b8d13aebe0ddc286ebc4e0a0182cecdcd51e29ab0','reasoning','max_output_tokens','response.completed'),('claude-fable-5-2','claude','a5625955a35597642e1cdddc06541efb7623620ec1aee54ebdce293000632176','output_config','max_tokens','end_turn')]:
    paths=['records/'+provider+'_wire.json','records/'+provider+'_usage.json',provider+'_answer.md']
    a,b,c=[(d/k).read_bytes() for k in paths]
    cfg,res=json.loads(a),json.loads(b)
    for key,u,v in [('prompt',expected,cfg['prompt_sha256']),('body',payload,cfg['payload_sha256']),('requested_model',model,cfg['model']),('returned',model,res['model']),('effort','max',cfg[eff]['effort']),('cap',128000,cfg[cap]),('http',200,res['http']),('completed',True,res['finished']),('stop',stop,res['stop_reason']),('text_bytes',res['text_bytes'],len(c)),('text_sha',res['text_sha256'],sha256(c).hexdigest())]:
        print(provider,key,'expected',u,'observed',v)
        assert u==v
    print(provider,'reported usage',res['usage'])
    for name,data in zip(paths,[a,b,c]):print('ARTIFACT',name,sha256(data).hexdigest())
for name in ['records/gate_consult.txt','records/gate_consult_r2.txt','scope_reason.txt','scope_reason_r2.txt','CONSULT_SCOPE.md','CONSULT_SCOPE_r2.md']:
    print('ARTIFACT',name,sha256((d/name).read_bytes()).hexdigest())
print('No new calls')