"""Only the approved second transmission of B. The complete local event stream precedes text extraction."""
from pathlib import Path
import os, json, hashlib, datetime
import anthropic
base=Path(__file__).resolve().parent
wire=base/'B_SECOND.sse'
answer=base/'RAW_CL1221_B.md'
receipt=base/'B_SECOND_RECEIPT.txt'
model='claude-fable-5-2'
cap=128000
def stamp(): return datetime.datetime.now().astimezone().isoformat()
def sha(b): return hashlib.sha256(b).hexdigest()
def main():
    prompt=(base/'QUESTION_CL1221_B_r2.md').read_bytes()
    if sha(prompt)!='964d7347a07694fcd42cb1b6957e01f7fe4314edb41c1acc164d9bfd19905ba5':
        raise SystemExit('unapproved input')
    if answer.exists() or receipt.exists() or (base/'RESPONSE_CL1221_B.json').exists():
        raise SystemExit('prior receipt')
    c=anthropic.Anthropic(base_url='https://api.anthropic.com',max_retries=0,timeout=900.)
    started=stamp()
    with wire.open('xb') as f:
        try:
            with c.messages.with_streaming_response.create(model=model,max_tokens=cap,
                stream=True,messages=[dict(role='user',content=prompt.decode('utf8'))]) as result:
                for chunk in result.iter_bytes():
                    f.write(chunk)
                    f.flush()
        except Exception as e:
            print(stamp(),type(e).__name__,getattr(e,'status_code',None))
            raise SystemExit(1)
        finally:
            f.flush()
            os.fsync(f.fileno())
    raw=wire.read_bytes()
    seen_model=reason=None
    stop=error=False
    parts={}
    closed=set()
    for line in raw.splitlines():
        if not line.startswith(b'data:'): continue
        obj=json.loads(line[5:].strip())
        event=obj.get('type')
        if event=='message_start': seen_model=obj['message'].get('model')
        if event=='content_block_start' and obj['content_block']['type']=='text':
            parts[obj['index']]=[obj['content_block'].get('text','')]
        if event=='content_block_delta' and obj['delta']['type']=='text_delta':
            parts[obj['index']].append(obj['delta']['text'])
        if event=='content_block_stop': closed.add(obj['index'])
        if event=='message_delta' and obj['delta'].get('stop_reason'): reason=obj['delta']['stop_reason']
        if event=='message_stop': stop=True
        if event=='error': error=True
    text=''.join(''.join(parts[k]) for k in sorted(parts)).encode('utf8')
    complete=bool(text.strip()) and seen_model==model and stop and not error and reason=='end_turn' and set(parts)<=closed
    if complete:
        with answer.open('xb') as f:
            f.write(text)
            f.flush()
            os.fsync(f.fileno())
        if answer.read_bytes()!=text: raise SystemExit('persistence mismatch')
    record=dict(started=started,finished=stamp(),model=seen_model,stop_reason=reason,
        terminal_event=stop,complete=complete,output_limit=cap,text_blocks=len(parts),
        prompt_sha256=sha(prompt),response_sha256=sha(raw),text_sha256=sha(text),text_bytes=len(text))
    saved=json.dumps(record,sort_keys=True,indent=2)
    with receipt.open('xb') as f: f.write(saved.encode('utf8'))
    print(saved)
    if not complete: raise SystemExit(2)
if __name__=='__main__':main()
