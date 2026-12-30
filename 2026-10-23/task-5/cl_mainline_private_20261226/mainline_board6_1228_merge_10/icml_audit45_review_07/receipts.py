from pathlib import Path
from hashlib import sha256
import sys,json
P=Path(__file__).resolve().parent
print('Offline receipt check',sys.version)
def check(k,s,w):
    print(k,'observed',s,'expected',w)
    assert s==w
prompt='4e45b28a847241007f50912032d0ab708806b8fe1848d5e18e167631474aea73'
for n,model,d,reason in [('openai','gpt-6.3-astra','ef84edab2308458367c9778b18dcbc3a34717a434baf46ded774e8c544fb080f','response.completed'),('claude','claude-fable-5-2','8e42792bb28122bf13647cde6a172cff0e0ba50346be35ceae3d6f565b1fe6ec','end_turn')]:
    files=[P/'records'/(n+'_wire.json'),P/(n+'_answer.md'),P/'records'/(n+'_usage.json')]
    w=json.loads(files[0].read_bytes())
    a=files[1].read_bytes()
    z=json.loads(files[2].read_bytes())
    check(n+' model_sent',w['model'],model)
    check(n+' effort',w['reasoning' if n=='openai' else 'output_config']['effort'],'max')
    check(n+' limit',w['max_output_tokens' if n=='openai' else 'max_tokens'],128000)
    check(n+' common_prompt',w['prompt_sha256'],prompt)
    check(n+' actual_payload',w['payload_sha256'],d)
    text=(P/'question_en.txt').read_bytes().decode('ascii')
    check('visible packet hash',sha256(text.encode()).hexdigest(),prompt)
    if n=='claude':
        check(n+' script',w['script'],sha256((P/'consult_once.py').read_bytes()).hexdigest())
        check(n+' thinking',w['thinking']['type'],'adaptive')
    else:
        check('openai source',w['source'],'literal English only')
        check('openai script',sha256((P/'english_only.py').read_bytes()).hexdigest(),'890c774846afd5f8235d2dfa083662fde41263f3e192cd3f7cf7a498d3d8a037')
        check('openai literal text matches',text in (P/'english_only.py').read_text('ascii'),True)
    check(n+' HTTP',z['http'],200)
    check(n+' end',z['stop_reason'],reason)
    check(n+' received',z['finished'],True)
    check(n+' bytes',len(a),z['text_bytes'])
    check(n+' file',sha256(a).hexdigest(),z['text_sha256'])
    print(n,'returned',z['model'],'start',w['utc'],'end',z['end_utc'],'usage',z['usage'])
    for f in files:
        print('REF81',f.relative_to(P).as_posix(),sha256(f.read_bytes()).hexdigest())
print('PASS')