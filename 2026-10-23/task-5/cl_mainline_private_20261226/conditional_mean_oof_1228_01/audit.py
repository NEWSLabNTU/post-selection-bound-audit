from pathlib import Path
from hashlib import sha256
import json,re,sys
print("Python",sys.version,"Stdlib for this transcript inventory. Local analysis using the historical ledger snapshot only.")
source=Path(r'C:\Users\12254\.codex\sessions\2026\12\22\rollout-2026-12-22T12-20-01-01a2920b-47dc-7981-b42b-9c08a501e3d5_01a29bfa-4b2c-7060-8ef6-27208287a6f0.jsonl')
turn='OOF conditional mean review'
active=False
pattern=re.compile(r'\b(?:Directory\]::Delete|requests|claude_128_once|winreg|Remove-Item|send_message_to_thread|Move-Item|Clear-Content|Set-Acl|Remove-Acl|Stop-Process|ssh|scp|sudo|rm|rmdir|del|shutil\.rmtree|os\.remove|unlink|rename|truncate|rmtree|kill|sftp|start-process|urllib|urlopen|opener|send_once)\b',re.I)
calls=[]
bad=[]
line_i=0
start=0
print('Source local own task',source.name,turn)
with source.open('rb') as stream:
    for line_i,raw in enumerate(stream,1):
        if not active and b'user' not in raw:continue
        try:j=json.loads(raw)
        except (ValueError,TypeError):
            if active:bad.append(line_i)
            continue
        p=j.get('payload',{})
        if not active and (p.get('type')=='user_message' or p.get('role')=='user') and '既然同权重学生替换能否判定有先验之外的信息' in str(p):
            active=True
            start=line_i
        if not active:continue

        if p.get('type') in ('custom_tool_call','function_call'):
            arg=p.get('input') or p.get('arguments') or ''
            calls.append((line_i,p.get('name'),len(arg),sha256(arg.encode()).hexdigest(),pattern.findall(arg)))
print('start end',start,line_i,'malformed observed',bad,'expected []')
print('matched turn observed',active,'expected True')
if not active or bad:raise SystemExit(2)
for row in calls:print('tool line name chars sha256 pattern_hits',*row)
print('Nested helpers and calls after cutoff require manual accounting. Calls count',len(calls))
print('No other session, registration, data, product, or output examined by this scan.')







folder=Path(__file__).resolve().parent
for n in ["inputs.py","records\\inputs.txt","PRIOR.md","QUESTION.md","consult_once.py","records\\offline.txt","LOCK.json","before_responses.md","worlds.py","records\\worlds.txt","exchange.py","records\\exchange.txt","budget.py","records\\budget.txt","signed.py","records\\signed.txt","astra_sent.json","astra_http.json","astra_started.json","astra_usage.json","astra_answer.md","fable_sent.json","fable_http.json","fable_started.json","fable_usage.json","fable_answer.md","audit.py","consult_checks.py","records\\consult_checks.txt"]:
    print('bind',n,sha256((folder/n).read_bytes()).hexdigest())
for label in ['research-core','research-analysis']:
    skill=Path(r'C:\Users\12254\.codex\skills')/label/'SKILL.md'
    print('skill',label,sha256(skill.read_bytes()).hexdigest())

def digest(name):
    return sha256((folder/name).read_bytes()).hexdigest()
def read(name):
    return json.loads((folder/name).read_bytes())
def eq(k,observed,expected):
    print(k,'observed',observed,'expected',expected)
    assert observed==expected
cfg=read('LOCK.json')
for prov,model,limit,eff,stopkey,stopval in [('astra','gpt-6.3-astra','max_output_tokens','reasoning','status','completed'), ('fable','claude-fable-5-2','max_tokens','output_config','stop_reason','end_turn')]:
    s=read(prov+'_sent.json')
    u=read(prov+'_usage.json')
    c=cfg['configs'][prov]
    eq(prov+' sent lock',s['lock'],digest('LOCK.json'))
    eq(prov+' sent payload/target/body hash/source/script same as presaved',all(s[k]==v for k,v in c.items()),True)
    for name in ['PRIOR.md','QUESTION.md']:
        eq(name,digest(name),s['source'][name])
    eq('script',digest('consult_once.py'),s['script'])
    eq('model',s['payload']['model'],model)
    eq('output cap',s['payload'][limit],128000)
    eq('effort',s['payload'][eff]['effort'],'max')
    eq('http',read(prov+'_http.json')['code'],200)
    eq('terminal model',u['model'],model)
    eq('completed',u['completed'],True)
    eq('stop reason',u[stopkey],stopval)
    eq('actual answer sha',digest(prov+'_answer.md'),u['answer_sha'])
    eq('answer bytes',(folder/(prov+'_answer.md')).stat().st_size,u['bytes'])
    print('receipt output tokens observed',u['usage']['output_tokens'],'expected in (0,128000]')
    assert 0<u['usage']['output_tokens']<=128000
print('RESULT: PASS')