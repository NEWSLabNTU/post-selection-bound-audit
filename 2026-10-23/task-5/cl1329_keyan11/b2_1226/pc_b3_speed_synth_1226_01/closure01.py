from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[2]
def check(label,got,want):
    print(label,'observed',got,'expected',want,flush=True)
    if got!=want: raise SystemExit(1)
def read(p,h):
    check('present '+str(p.relative_to(T)),p.is_file(),True)
    b=p.read_bytes()
    check(p.name,hashlib.sha256(b).hexdigest(),h)
    return b.decode('utf-8-sig').splitlines()
def pair(rel,h,hc):
    p=T/rel
    c=read(p.with_name('CLAIMS_'+p.stem+'.txt'),hc)
    check('last line',c[-1],'RESULT: PASS')
    check('signed body',c[1],'draft sha256 after fill: '+h)
    return read(p,h)

import json,re
r={"C28":["cl1329_keyan11/b2_1226/pc_b3_speed_synth_1226_01/check_speed.py","43f7ef77ae99fa2edce953b25d027f3833049b606827a1f55cf219e8ea91bbe0"],"C36":["cl1329_keyan11/b2_1226/pc_b3_speed_synth_1226_01/scope01.py","71022c39e383506c3c5753495ae37a25c11a8fa8b405785bb4c2ea5011f59161"],"C37":["cl1329_keyan11/b2_1226/pc_b3_speed_synth_1226_01/records/scope01.txt","66dac64df51bd4ff175ec2eaf7b76449107b1be982344fa737df79d31c5364ca"],"C38":["cl1329_keyan11/b2_1226/pc_b3_speed_synth_1226_01/PLAN_B3_SPEED_SYNTH_20261226.md","95fbc772c0bde607a65daf09e6baad4234594edcf2e1a07f65a90878e51276e5"],"C39":["cl1329_keyan11/b2_1226/pc_b3_speed_synth_1226_01/CLAIMS_PLAN_B3_SPEED_SYNTH_20261226.txt","647e05de583d76b97b0ec0fb606b6c6c98c22202f09b354cdcb04b3412f31f8f"],"C40":["cl1329_keyan11/b2_1226/pc_b3_speed_synth_1226_01/v6_speed01.py","49c11a1290f4f58e1c292ea84f3402b603f6f3034c986c5a1720318e546a48b7"],"C42":["cl1329_keyan11/b2_1226/pc_b3_speed_synth_1226_01/records/plan_gate01.txt","da5901085f0b4e808817e8d17fdda40799d0d489cbfa167065a293b03681b67a"],"C43":["cl1329_keyan11/b2_1226/pc_b3_speed_synth_1226_01/records/check_speed01.txt","cd8e6b700b65a1a7b029504888806cf798590a57dc702d7b2aec98dd74fe41b5"]}
d={k: read(T/p,h) for k,(p,h) in r.items()}
check('plan binding',d['C39'][1],'draft sha256 after fill: '+r['C38'][1])
check('verdict',d['C39'][-1],'RESULT: PASS')
for cid,script in [('C42','C40'),('C43','C28')]:
    h=r[script][1]
    for label,line in [('pre',d[cid][0]),('post',d[cid][-2])]:
        check(cid+' '+label,line,label+' observed '+h+' expected '+h)
    check(cid+' exit',d[cid][-1],'exit observed 0 expected 0')
print('fixture terminal',d['C43'][-3])
log=Path('C:/Users/12254/.codex/sessions/2026/12/15/rollout-2026-12-15T21-04-44-01a279ce-2ada-7b43-a86a-dfd5b1985e6f.jsonl')
rx=re.compile(r'(?i)(?<![\w.-])(?:rm|del|rmdir|remove-item|move-item|erase|unlink|rmtree|git\s+(?:push|reset|clean)|kill|stop-process|truncate|unlink|ssh|scp|curl|wget)(?![\w.-])')
nextline=97035
ops=[]
with log.open('rb') as f:
    for n,line in enumerate(f,1):
        if n<nextline or b'call"' not in line:continue
        payload=json.loads(line).get("payload",{})
        if type(payload)!=dict or payload.get("type") not in ('function_call','custom_tool_call'):continue
        a=str(payload.get('input',payload.get('arguments','')))
        ops.append((n,payload.get('name'),sorted(set(rx.findall(a))),sorted(set(re.findall(r'[\w.-]+\.(?:py|md|txt|ps1|diff|jsonl)\b',a)))))
print('lexical continuation',log,nextline,n,len(ops))
for op in ops:print('operation',*op)
print('scope: own tools only; included lexical samples and declarations, manual supplement for later/expanded calls')
