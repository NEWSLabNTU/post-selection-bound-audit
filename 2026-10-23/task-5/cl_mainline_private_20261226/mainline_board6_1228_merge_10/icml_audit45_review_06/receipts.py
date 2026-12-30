from pathlib import Path
from hashlib import sha256
import sys,json
P=Path(__file__).resolve().parent
print('Offline receipt check',sys.version)
def check(k,s,w):
    print(k,'observed',s,'expected',w)
    assert s==w
prompt='143308b24809547b8c68d4d71f809a607fae15fdb7016bc0372f2afc1d57ed23'
for n,model,d,reason in [('openai','gpt-6.3-astra','3783e89adbaffda88961c1f71fc87f1ca1426f7db2f0caebdc215b42e24917d9','response.completed'),('claude','claude-fable-5-2','8ba0c3bbc235b96e6c022560a08f484ab17e33d9ea1d06580b536eaed6f11e27','end_turn')]:
    files=[P/'records'/(n+'_wire.json'),P/(n+'_answer.md'),P/'records'/(n+'_usage.json')]
    w=json.loads(files[0].read_bytes())
    a=files[1].read_bytes()
    z=json.loads(files[2].read_bytes())
    check(n+' model_sent',w['model'],model)
    check(n+' effort',w['reasoning' if n=='openai' else 'output_config']['effort'],'max')
    check(n+' limit',w['max_output_tokens' if n=='openai' else 'max_tokens'],128000)
    check(n+' common_prompt',w['prompt_sha256'],prompt)
    check(n+' actual_payload',w['payload_sha256'],d)
    check(n+' script',w['script'],sha256((P/'consult_once.py').read_bytes()).hexdigest())
    check(n+' HTTP',z['http'],200)
    check(n+' end',z['stop_reason'],reason)
    check(n+' received',z['finished'],True)
    check(n+' bytes',len(a),z['text_bytes'])
    check(n+' file',sha256(a).hexdigest(),z['text_sha256'])
    print(n,'returned',z['model'],'start',w['utc'],'end',z['end_utc'],'usage',z['usage'])
    for f in files:
        print('REF80',f.relative_to(P).as_posix(),sha256(f.read_bytes()).hexdigest())
print('PASS')