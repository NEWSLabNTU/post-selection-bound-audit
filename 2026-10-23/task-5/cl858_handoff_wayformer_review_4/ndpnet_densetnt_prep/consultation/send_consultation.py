"""One explicitly authorized Anthropic consultation; no retries, tools or fallback model."""
from pathlib import Path
import argparse,datetime,hashlib,json,os,time
import anthropic
R=Path(__file__).resolve().parent
def digest(b):return hashlib.sha256(b).hexdigest()
def write(p,v):
 with p.open('x',encoding='utf-8') as f:json.dump(v,f,ensure_ascii=False,indent=2)
def main():
 p=argparse.ArgumentParser();p.add_argument('--packet',required=True);p.add_argument('--packet-sha',required=True);p.add_argument('--appendix-sha',required=True);p.add_argument('--send',action='store_true');a=p.parse_args()
 packet=(R/a.packet).read_bytes();appendix=(R/'APPENDIX_r2.md').read_bytes()
 assert digest(packet)==a.packet_sha and digest(appendix)==a.appendix_sha
 receipt=R/('CLAIMS_'+Path(a.packet).stem+'.txt');r=receipt.read_text(encoding='utf-8');assert r.rstrip().endswith('RESULT: PASS') and a.packet_sha in r
 prompt=packet.decode('utf-8').split('```claims',1)[0]+'\n\n'+appendix.decode('utf-8')
 params=dict(model='claude-fable-5-2',max_tokens=64000,messages=[dict(role='user',content=prompt)])
 if not a.send:
  print(json.dumps(dict(validation='PASS',model=params['model'],prompt_bytes=len(prompt.encode()),max_tokens=params['max_tokens'],api_calls=0)));return
 key=os.environ.get('ANTHROPIC_API_KEY')
 if not key:raise RuntimeError('ANTHROPIC_API_KEY unavailable')
 out=R/'api_02_network';out.mkdir()
 (out/'REQUEST.txt').write_text(prompt,encoding='utf-8');write(out/'PARAMS.json',params)
 meta=dict(started_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),packet_sha256=a.packet_sha,appendix_sha256=a.appendix_sha,request_sha256=digest(prompt.encode()),script_sha256=digest(Path(__file__).read_bytes()),model=params['model'],max_tokens=params['max_tokens'],max_retries=0,endpoint='https://api.anthropic.com/v1/messages',sdk=anthropic.__version__)
 write(out/'BEFORE.json',meta);start=time.monotonic()
 try:
  client=anthropic.Anthropic(api_key=key,base_url='https://api.anthropic.com',max_retries=0,timeout=1800)
  with client.messages.stream(**params) as stream:message=stream.get_final_message()
  raw=message.model_dump(mode='json');write(out/'RESPONSE.raw.json',raw)
  answer='\n\n'.join(x['text'] for x in raw['content'] if x.get('type')=='text');(out/'RESPONSE.md').write_text(answer,encoding='utf-8')
  meta.update(elapsed_seconds=round(time.monotonic()-start,2),returned_model=raw.get('model'),stop_reason=raw.get('stop_reason'),usage=raw.get('usage'),request_id=getattr(message,'_request_id',None),answer_sha256=digest(answer.encode()),response_sha256=digest((out/'RESPONSE.raw.json').read_bytes()),result='COMPLETE' if answer.strip() and raw.get('stop_reason')=='end_turn' and raw.get('model')==params['model'] else 'INCOMPLETE')
 except Exception as e:
  meta.update(elapsed_seconds=round(time.monotonic()-start,2),result='ERROR',error_type=type(e).__name__,status_code=getattr(e,'status_code',None));write(out/'AFTER.json',meta);print(json.dumps(meta));raise SystemExit(2)
 write(out/'AFTER.json',meta);print(json.dumps(meta));raise SystemExit(0 if meta['result']=='COMPLETE' else 3)
if __name__=='__main__':main()
