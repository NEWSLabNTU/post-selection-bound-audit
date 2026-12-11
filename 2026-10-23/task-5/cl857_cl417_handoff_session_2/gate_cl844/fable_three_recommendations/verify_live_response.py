from pathlib import Path
import hashlib,json
o=Path(__file__).resolve().parent
live=o/'live'
sha=lambda b:hashlib.sha256(b).hexdigest()
packet=(o/'PACKET_FABLE_THREE_RECOMMENDATIONS.md').read_bytes()
expected=packet.split(b'```claims')[0]
request=(live/'REQUEST_FABLE_THREE.txt').read_bytes()
params=json.loads((live/'REQUEST_FABLE_THREE.params.json').read_text(encoding='utf-8'))
meta=json.loads((live/'META_FABLE_THREE.json').read_text(encoding='utf-8'))
raw=json.loads((live/'RESPONSE_FABLE_THREE.raw.json').read_text(encoding='utf-8'))
answer=(live/'RESPONSE_FABLE_THREE.md').read_bytes()
checks={
 'packet_identity':sha(packet)=='7ec90e0904149344a99f00fc322ec1ec8a5b5c747a82eec4653c825e6e2b05cb',
 'complete_input':request==expected,
 'params_input_identity':params['messages']==[{'role':'user','content':request.decode('utf-8')}],
 'five_sources':sum(line.startswith(b'### SOURCE ') for line in request.splitlines())==5,
 'output_limit':params['max_tokens']==64000,
 'requested_model':params['model']=='claude-fable-5-2',
 'returned_model':raw['model']=='claude-fable-5-2',
 'normal_completion':raw['stop_reason']=='end_turn',
 'no_retries':meta['max_retries']==0,
 'no_fallbacks':meta['fallbacks'] is None,
 'saved_answer_identity':answer==''.join(b.get('text','') for b in raw['content'] if b.get('type')=='text').encode('utf-8'),
 'answer_hash':sha(answer)==meta['response_md_sha256'],
 'raw_hash':sha((live/'RESPONSE_FABLE_THREE.raw.json').read_bytes())==meta['response_raw_sha256'],
 'params_hash':sha((live/'REQUEST_FABLE_THREE.params.json').read_bytes())==meta['params_sha256'],
 'request_hash':sha(request)==meta['request_body_sha256'],
 'nonempty_answer':bool(answer.strip()),
}
for k,v in checks.items():print(k,'observed='+str(v),'expected=True')
print('META',json.dumps({k:meta.get(k) for k in ('model','response_model','stop_reason','max_tokens','request_body_bytes','elapsed_s','usage','message_id','result')},ensure_ascii=False))
for p in (live/'RESPONSE_FABLE_THREE.md',live/'RESPONSE_FABLE_THREE.raw.json',live/'META_FABLE_THREE.json'):
 print(str(p));print(sha(p.read_bytes()))
print('RESULT:', 'PASS' if all(checks.values()) else 'FAIL')
raise SystemExit(0 if all(checks.values()) else 1)
