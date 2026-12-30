"""No new call: preserve actual return evidence of this one PC wrapper record. No raw stderr or response."""
import hashlib,re,json
from pathlib import Path
d=Path(__file__).resolve().parent
r=d/'records'
def sha(b):return hashlib.sha256(b).hexdigest()
def note(*args):print(*args,file=f,flush=True)
def compare(field,want,got):
    note(field,'expected',want,'observed',got)
    if type(want)!=type(got) or want!=got:raise SystemExit(2)
with (r/'evidence35.txt').open('x',encoding='utf8',newline='\n') as f:
    src=(d/'identity_live_r3.py').read_bytes()
    compare('local tools','cab9fe05e161a3fecf8ec07a36cf94eaedef8c2307c1d0eba6eefed257754e21',sha(src))
    calls=(r/'log35.tsv').read_bytes()
    compare('invocation record','e48024633f2b2e5222514621ab2340fe3784ad63d03ec9777bd4079c7de176b2',sha(calls))
    slot=(r/'identity_slot_r3.json').read_bytes()
    compare('recorded slot','f21b190a5755d4e1bb93ea6ef5284531746e7790d6be9ca73c7641f4d5279a79',sha(slot))
    q=json.loads(slot)
    compare('issued',12753,q['n'])
    compare('source request','600d584fde48b2378b70ff16a5f892e81bebf3a963129b0ad21a7376866f3622',q['sha'])
    compare('new order','c4fbf6d5bf04f5d640710b8c3937e9b6e23c1aa01929f473cce7a43560cd5e68',q['order'])
    root=Path.cwd()/'cl131_post_seed2_tools/phase_b/ssh_log/12753_10.4.42.241'
    meta=(root/'meta.json').read_bytes()
    m=json.loads(meta)
    compare('correct original record',True,m['n']==q['n'] and m['host']=='10.4.42.241')
    compare('actual bound source',True,m['request_sha256']==q['sha'])
    out=(root/'stdout.txt').read_bytes()
    err=(root/'stderr.txt').read_bytes()
    compare('two streams intact',True,m['stdout_sha256']==sha(out) and m['stderr_sha256']==sha(err))
    note('wrapper record local meta',sha(meta))
    note('time and actual rc',m['start'],m['end'],m['rc'])
    note('out/err byte lengths',len(out),len(err))
    reason='SSH_CONNECT_TIMED_OUT' if re.fullmatch(rb'ssh: connect to host 10\.4\.42\.241 port 22: Connection timed out\s*',err) else 'UNCLASSIFIED'
    note('administrative category only',reason)
    note('HOLD. No application exit or result inferred.')
    pattern=re.compile(r'(?i)(?<![\w.-])(?:remove-item|move-item|clear-content|set-content|start-process|stop-process|kill|ssh|scp|rsync|sudo|reboot|shutdown|systemctl|rm|mv|rmdir|unlink|rmtree|rename|replace-file|send-message)(?=\s|\(|$)')
    for name,b in [('log35',calls),('new local caller',src),('synthetic arithmetic',(d/'slots_r3.py').read_bytes())]:
        lines=b.decode().splitlines()
        note('risk scan expected no destructive operations; observed token matches',name,
            [(j,z.group()) for j,x in enumerate(lines,1) for z in pattern.finditer(x)])
        for j,x in enumerate(lines,1):
            if re.search(r'exec\(|subprocess\.run\(|\.open\(|\.iterdir\(|\.mkdir\(',x):
                note('manual inspection',name,j,x[:160])
