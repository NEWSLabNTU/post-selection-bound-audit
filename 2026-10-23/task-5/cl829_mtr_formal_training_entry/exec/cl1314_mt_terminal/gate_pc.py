import hashlib,json,math,re
from collections import Counter

KEYS=('winner','ordered','all64')
N=3150786
W=5858
PACKAGE='b0fd73f4b0f228be0cd7aca7fe7d439b5901aee80c73a33cb49a5af171cb7965'
CHAIN='8462138db24ff7d5bbaf32e2015e0361e9489e5815115dc8a62aed5a737381a0'

def need(ok):
    if not ok:raise ValueError('preserve evidence for review')
def sha(raw):return hashlib.sha256(raw).hexdigest()
def digest(h):return isinstance(h,str) and re.fullmatch('[0-9a-f]{64}',h) is not None
def canonical(obj):
    return (json.dumps(obj,sort_keys=True,separators=(',',':'),allow_nan=False)+'\n').encode()
def finite(x):return type(x) in (int,float) and math.isfinite(x) and x>=0

def validate_summary(z,union):
    need(set(z)==set(KEYS)|{'windows','actions','winner_changes','order_changes','set_changes','shared','A_mm','W_mm'})
    for k in ('windows','actions','winner_changes','order_changes','set_changes'):
        need(type(z[k]) is int)
    need((z['windows'],z['actions'])==(W,N))
    need(0<=z['winner_changes']<=N and 0<=z['set_changes']<=z['order_changes']<=N)
    need(finite(z['A_mm']) and finite(z['W_mm']))
    for k in KEYS+('shared',):
        need(type(z[k]) is list and len(z[k])==4)
        n,peak,tenth,count=z[k]
        need(all(type(v) is int for v in (n,tenth,count)) and 0<=count<=tenth<=n<=N)
        need(k=='shared' or n==N)
        need(finite(peak) if n else peak is None)
    hits=[z[k][3] for k in KEYS]
    need(type(union) is int and max(hits)<=union<=min(N,sum(hits)))

SEED='07'
RUN='MT139-CL1311-07-a01'
RELEASE='c4d1a287b35d8c214740d58c41b18ba36e378f52445bb661b9a52c8fbb6b416d'
START='fca9daf26d9824be43e7d87598a971c0d6309364ae7c9d4d24c97700b2e806bf'
FORMAL='854c66e9de4145374dd93d775f4b46958e61619c661caf2a3edafa61a8c1e3c5'
TERMINAL_SHA='c9efb2673eba20c57a86f6ad7922b0fa61e698fe19e01e9eab14aa9f10dc06f9'
# No file, SSH or issuer. Consume a single authenticated original transport capture.
# The trusted operator authenticates the review pins, command/status and 139 peer
# independently of the response. A digest inside the response cannot authenticate itself.
from datetime import datetime
COMMAND='/usr/bin/python3 -IB - 07 '+PACKAGE+' '+RELEASE

def accept_capture(command,status,out,err,*,trusted_command_sha,trusted_status_sha,approved_terminal_sha):
    need(approved_terminal_sha==TERMINAL_SHA)
    need(sha(command)==trusted_command_sha and sha(status)==trusted_status_sha)
    cmd,st=json.loads(command),json.loads(status)
    need(canonical(cmd)==command and canonical(st)==status)
    need(set(cmd)=={'start','command','stdin_sha'} and cmd['command']==COMMAND and cmd['stdin_sha']==TERMINAL_SHA)
    need(set(st)=={'start','end','rc','stdout','stderr'} and st['start']==cmd['start'])
    start,end=map(datetime.fromisoformat,(st['start'],st['end']))
    need(start.tzinfo is not None and end.tzinfo is not None and start<=end)
    need(type(st['rc']) is int and st['rc']==0 and err==b'' and sha(err)==st['stderr'] and sha(out)==st['stdout'])
    need(out.endswith(b'\n') and len(out.split(b'\n'))==5)
    head,exit_line,admin,line,_=out.decode('ascii').split('\n')
    need(re.fullmatch('TIME [0-9]+ RELEASE '+RELEASE+' PACKAGE '+PACKAGE,head))
    need(exit_line=='PARENT_EXIT 0' and line.startswith('REVIEW '))
    proof=json.loads(line[7:])
    need(canonical(proof)==(line[7:]+'\n').encode('ascii'))
    need(set(proof)=={'run','start','closed','ordered','union','summary','arms','masks','provenance','disposition','release'})
    need(proof['run']==RUN and proof['start']==START and proof['masks'] is None)
    need(proof['release'] is False and proof['disposition']=='REVIEW' and proof['provenance']=='ORIGINAL_RECONCILE')
    need(digest(proof['closed']) and digest(proof['ordered']))
    validate_summary(proof['summary'],proof['union'])
    need(admin=='ADMIN_CLOSED %s %s %d'%(proof['closed'],proof['ordered'],proof['union']))
    arms=proof['arms']
    need(set(arms)=={'formal','certificate'} and arms['formal']['receipt']==FORMAL)
    for arm in arms.values():
        need(set(arm)=={'receipt','runtime','exits','pins'} and digest(arm['receipt']) and digest(arm['runtime']))
        need(canonical(arm['exits'])==b'[0,0]\n')
        need(set(arm['pins'])=={'HEADER.json','LEDGER.jsonl','READBACK.json','RUN_IDENTITY.json'})
        need(all(digest(v) for v in arm['pins'].values()))
    need(arms['formal']['runtime']==arms['certificate']['runtime'])
    return dict(review=proof,transport_stdout=sha(out),terminal_status=trusted_status_sha,release=False)
