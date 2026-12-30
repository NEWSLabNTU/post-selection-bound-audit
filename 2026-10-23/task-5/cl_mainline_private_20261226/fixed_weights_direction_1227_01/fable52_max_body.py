"""Offline body constructor. No network or credential access. No automatic retries."""
from pathlib import Path
from hashlib import sha256
import json
def validate_wire(wire):
    z=json.loads(wire)
    if z.get('model')!='claude-fable-5-2' or z.get('max_tokens')!=128_000 or z.get('output_config',{}).get('effort')!='max':
        raise ValueError('Expected Claude Fable 5.2, max effort, 128000 tokens (Anthropic Messages).')
def make_body(question):
    wire=json.dumps(dict(model='claude-fable-5-2',max_tokens=128000,output_config={'effort':'max'},thinking={'type':'adaptive'},stream=True,messages=[{'role':'user','content':question}]),separators=(',',':'),ensure_ascii=False).encode()
    validate_wire(wire)
    return wire
if __name__=='__main__':
    prev=Path(r"cl_mainline_private_20261226\mechanism_theory_r13_1227_01")
    text=(prev/'QUESTION.md').read_text('utf8')
    sent=json.loads((prev/'claude_sent.json').read_bytes())
    usage=json.loads((prev/'claude_usage.json').read_bytes())
    print('Original request',sent['model'],sent['max_tokens'],sent['output_config'],usage['stop_reason'],usage['usage']['output_tokens'],usage['bytes'])
    q=make_body(text)
    old=q.replace(b'"max_tokens":128000',b'"max_tokens":80000')
    h=sha256(old).hexdigest()
    print('Old payload SHA observed',h,'expected',sent['payload_sha'])
    assert h==sent['payload_sha']
    try:validate_wire(old)
    except ValueError: print('Old payload prevented by preflight, expected True, seen True')
    else: raise AssertionError('historical 80000 should be rejected')
    diff=[k for k,v in json.loads(q).items() if json.loads(old).get(k)!=v]
    print('Changed keys',diff,'expected max_tokens only')
    assert diff==['max_tokens']
    print('Replacement wire expected 128000 max, observed',json.loads(q)['max_tokens'],json.loads(q)['output_config'],'SHA',sha256(q).hexdigest())
    print('No API call sent. RESULT: PASS')
