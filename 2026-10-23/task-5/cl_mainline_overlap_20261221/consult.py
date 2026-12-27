"""One background generation. Poll by saved id. No retries on creation."""
import ssl, pathlib, os, json, http.client, hashlib, time, re, sys, datetime
wd=pathlib.Path(__file__).resolve().parent
def stamp(): return datetime.datetime.now(datetime.timezone.utc).astimezone().isoformat()
def digest(b):return hashlib.sha256(b).hexdigest()
def add(n,b):
    if isinstance(b,dict): b=json.dumps(b,ensure_ascii=False,indent=2).encode()
    with (wd/n).open('xb') as f:
        f.write(b); f.flush(); os.fsync(f.fileno())
def api(method,path,payload=None):
    h=http.client.HTTPSConnection('api.openai.com',timeout=110,context=ssl.create_default_context())
    try:
        h.request(method,path,body=payload,headers={'Authorization':'Bearer '+os.environ['OPENAI_API_KEY'],'Content-Type':'application/json'})
        r=h.getresponse()
        status=r.status; req_id=r.getheader('x-request-id')
        b=r.read()
        if status!=200:
            try:
                err=json.loads(b)['error']
                why={k:err.get(k) for k in ('code','type','param')}
            except Exception: why={}
            print(status,why,req_id,flush=True)
            raise RuntimeError('HTTP '+str(status))
        return json.loads(b),req_id
    finally: h.close()
def main():
    op=sys.argv[1]
    if op=='start':
        p=(wd/'request.json').read_bytes()
        req=json.loads(p)
        assert req==dict(model='gpt-6.3-astra',reasoning=dict(effort='max'),max_output_tokens=120000,background=True,input=(wd/'QUESTION.md').read_text(encoding='utf8'))
        assert digest(p)==sys.argv[2]
        prior=wd/'PRIOR.md'
        check=wd/'CLAIMS_PRIOR.txt'
        assert digest(prior.read_bytes())=='18439923bed6a34431891a769ebc9b906869451b001a26c7b2b22cfa7ff71d74'
        assert digest(check.read_bytes())=='e7386f99f8a498152c6ecdb5414598dc7f5b9528d67490ff665009250b874b16'
        assert check.read_text('utf-8-sig').strip().endswith('RESULT: PASS')
        assert digest(prior.read_bytes()) in check.read_text('utf-8-sig')
        assert prior.stat().st_mtime_ns <= check.stat().st_mtime_ns < time.time_ns()
        assert prior.read_text('utf-8-sig')[:55] not in req['input']
        add('SENT.json',dict(at=stamp(),prior_sha=digest(prior.read_bytes()),prior_gate_sha=digest(check.read_bytes()),request_sha=digest(p),body_sha=digest(req['input'].encode()),model=req['model'],reasoning=req['reasoning'],cap=req['max_output_tokens']))
        obj,rid=api('POST','/v1/responses',p)
        add('ACK.json',dict(id=obj['id'],request_id=rid,at=stamp(),status=obj['status'],model=obj.get('model'),effort=obj.get('reasoning'),max_output_tokens=obj.get('max_output_tokens')))
        print('ack',obj['status'],obj.get('model'),obj.get('reasoning',{}).get('effort'),obj.get('max_output_tokens'),flush=True)
    elif op=='poll':
        obj=json.loads((wd/'ACK.json').read_text())
        if (wd/'RECEIPT.json').exists(): return
        obj['status']='queued'
    else:raise ValueError()
    token=obj['id']
    assert re.fullmatch(r'resp_[a-zA-Z0-9_\-]+',token)
    while obj['status'] in ('queued','in_progress'):
        time.sleep(12)
        try: obj,rid=api('GET','/v1/responses/'+token)
        except (http.client.HTTPException,OSError):continue
        assert obj['id']==token
    out='\n\n'.join(block.get('text',block.get('refusal','')) for m in obj.get('output',[]) if m.get('type')=='message' for block in m.get('content',[]) if block.get('type') in ('output_text','refusal'))
    name='ANSWER.md' if obj['status']=='completed' else 'PARTIAL.txt'
    if not (wd/name).exists():add(name,out.encode())
    assert (wd/name).read_bytes()==out.encode()
    rec={k:obj.get(k) for k in ('model','id','created_at','completed_at','status','max_output_tokens','usage','incomplete_details','reasoning','service_tier')}
    rec.update(received=stamp(),body_sha=digest(out.encode()),bytes=len(out.encode()),file=name)
    add('RECEIPT.json',rec)
    print(name,rec['status'],rec['bytes'],rec['usage'],rec['incomplete_details'],rec['body_sha'])
if __name__=='__main__':main()
