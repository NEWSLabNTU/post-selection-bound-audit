"""Read only the archived receiver request, receipt and named reference list."""
from pathlib import Path
from hashlib import sha256
import json,re
here=Path(__file__).resolve().parent
base=Path('cl131_post_seed2_tools/phase_b/ssh_log/8443_10.4.42.241/stdout.txt').parent
def check(name,x,y):
    print(name,'expected',y,'observed',x)
    assert x==y
def sha(b): return sha256(b).hexdigest()
source=Path('cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1148_ctrain/final/TABLE_DIGESTS_01.txt').read_bytes()
check('C14 sha',sha(source),'674fc0c1ee5e0ebdfd77f055a8e56f04be7253f8a651421fa979a7829e08cbe7')
pins=[x.split() for x in source.decode('utf-8-sig').splitlines()[1:19]]
check('file count',len(set(x[1] for x in pins)),18)
meta=json.loads((base/'meta.json').read_bytes())
text=(base/'request.txt').read_text(encoding='utf8')
stdout=(base/'stdout.txt').read_bytes()
check('request',sha(text.encode()),sha((here/'verify_241.sh').read_bytes()))
check('archived request',sha(text.encode()),meta['request_sha256'])
check('archived stdout',sha(stdout),meta['stdout_sha256'])
check('SSH rc',meta['rc'],0)
check('stderr bytes',len((base/'stderr.txt').read_bytes()),0)
lines=stdout.decode().splitlines()
bindings=[['32707aea3b8dc609e8db03bb6f33a943197e0edc8043a3c5ecdeb9d679d14e97','LANDED_CL1192.json']]+pins
check('binding count',len(bindings),19)
check('SHA output count',len(lines[4:23]),len(bindings))
for row,(expected,name) in zip(lines[4:23],bindings):
    check(name,row,'SHA256 '+name+' expected '+expected+' observed '+expected)
check('final',lines[-1],'PASS CL1194 SHA256 18/18')
print('SSH #8443',meta['start'],meta['end'],'request 1..',len(text.splitlines()),'stdout 1..',len(lines))
print('Premise 1 marker and checksum comparison. Premise 2 receiving checklist. Command log to export point only.')
rx=re.compile(r'(?i)(?<![\w./\\-])(?:sudo|kill|pkill|rm|rmdir|del|move-item|remove-item|git\s+push|unlink|rmtree|shutdown|systemctl)(?![\w./\\-])')
for i,line in enumerate((here/'records/access.jsonl').read_text('utf8').splitlines(),1):
    item=json.loads(line)
    print('PC',i,item['role'],item['id'],rx.findall(item.get('cmd','')))
print('SSH destructive keywords',rx.findall(text))
print('End. PC report, audit and submission steps after export are outside the command scan.')
