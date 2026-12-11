"""Complete the explicitly authorized consultation after output-limit truncation.
No new source export, no tools, no retry, no fallback. Preserve first response.
"""
from pathlib import Path
import datetime,hashlib,json,os,time
import anthropic
R=Path(__file__).resolve().parent
def sha(b):return hashlib.sha256(b).hexdigest()
def save(p,v):
    with p.open('x',encoding='utf-8') as f:json.dump(v,f,ensure_ascii=False,indent=2)
def main():
    first=json.loads((R/'api_01/AFTER.json').read_text())
    assert first['returned_model']=='claude-fable-5-2' and first['stop_reason']=='max_tokens'
    request=json.loads((R/'api_01/PARAMS.json').read_text(encoding='utf-8'))['messages'][0]['content']
    partial=(R/'api_01/RESPONSE.md').read_text(encoding='utf-8')
    assert sha(request.encode())==first['request_sha256']
    assert sha(partial.encode())==first['answer_sha256']
    instruction=('Your answer was truncated by max_tokens at section 4 P1. Continue and finish sections 4-6 and the requested ranked recommendations, rejected alternatives, and missing facts. Do not repeat sections 1-3. Aim for no more than 1800 words. The same evidence snapshot applies; no new S9 result or authority is supplied. Distinguish current authorization from proposals requiring amendment. This is completion of your advisory response, not permission to execute anything.')
    params=dict(model='claude-fable-5-2',max_tokens=64000,messages=[dict(role='user',content=request),dict(role='assistant',content=partial),dict(role='user',content=instruction)])
    out=R/'api_03_completion';out.mkdir()
    save(out/'PARAMS.json',params)
    meta=dict(started_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),purpose='complete truncated answer',first_response_sha256=first['response_sha256'],request_sha256=sha(request.encode()),script_sha256=sha(Path(__file__).read_bytes()),model=params['model'],max_tokens=params['max_tokens'],thinking='default',max_retries=0,endpoint='https://api.anthropic.com/v1/messages')
    save(out/'BEFORE.json',meta);start=time.monotonic()
    try:
        client=anthropic.Anthropic(api_key=os.environ['ANTHROPIC_API_KEY'],base_url='https://api.anthropic.com',max_retries=0,timeout=1800)
        with client.messages.stream(**params) as stream:message=stream.get_final_message()
        raw=message.model_dump(mode='json');save(out/'RESPONSE.raw.json',raw)
        answer='\n\n'.join(x['text'] for x in raw['content'] if x.get('type')=='text')
        (out/'RESPONSE.md').write_text(answer,encoding='utf-8')
        meta.update(returned_model=raw.get('model'),stop_reason=raw.get('stop_reason'),usage=raw.get('usage'),answer_sha256=sha(answer.encode()),response_sha256=sha((out/'RESPONSE.raw.json').read_bytes()),result='COMPLETE' if answer.strip() and raw.get('stop_reason')=='end_turn' and raw.get('model')==params['model'] else 'INCOMPLETE')
    except Exception as e:meta.update(result='ERROR',error_type=type(e).__name__,status_code=getattr(e,'status_code',None),error_message=str(e).replace(os.environ['ANTHROPIC_API_KEY'],'[REDACTED]'))
    meta['elapsed_seconds']=round(time.monotonic()-start,2);save(out/'AFTER.json',meta);print(json.dumps(meta));return 0 if meta['result']=='COMPLETE' else 2
if __name__=='__main__':raise SystemExit(main())
