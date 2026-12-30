"""Audit of the subagent's own codex-app read_thread command and file events."""
from pathlib import Path
import hashlib,json,re
D=Path(__file__).resolve().parent
R=D/'records'
a=(R/'command_events.jsonl').read_bytes()
def check(name,x,y):
 print(name,'observed',x,'expected',y)
 assert x==y
def sha(raw):return hashlib.sha256(raw).hexdigest()
check('events sha256',sha(a),'d8bccc73ef7b5a8a5adf5267b594ad32aec1906ef5631a6f7ff9396d98b32065')
events=[json.loads(line) for line in a.splitlines()]
print('Own thread 01a2bfbb-dfb4-70f1-b416-739459568779 / turn 01a2bfc4-544b-7892-809c-3a59433d1bed. Prefix ending at r5 first check. Shell commands exactly as displayed, file-change paths and types. No tool outputs.')
check('events',len(events),10)
check('first',events[0]['id'],'exec-48b8e52e-a3f7-46d8-9228-74286012311b')
danger=re.compile(r'(?i)(?<![\w.-])(?:remove-item|move-item|erase|rmdir|del|rd|rm|mv|unlink|shred|truncate|clear-content|format-volume|chmod|chown|kill|pkill|stop-process|shutdown|scp|sftp|ssh|rsync|push)(?:\s|$)|\b(?:shutil\.rmtree|os\.remove|os\.unlink|os\.replace|os\.kill|git\s+(?:reset|clean|restore|checkout|push))\b')
hits=[]; changed=[]; cmds=0
for i,x in enumerate(events):
 role=('premise 1-3' if i in (1,2,4,5,7,8,9) else 'background' if i in (0,48) else 'tool')
 if x['type']=='fileChange':
  for y in x['changes']:
   print(i,role,x['id'],y['kind']['type'],y['path'])
   changed.append(y['kind']['type'])
 else:
  cmds+=1
  c=x['command']
  print(i,role,x['id'],x.get('exitCode'),c)
  for m in danger.finditer(c):
   hits.append([i,m.group()])
print('shell count',cmds,'patch count',len(changed))
check('non-add patch operations',list(set(changed)-{'add'}),[])
check('destructive and remote operator matches',hits,[])
print('Inputs internal to tests. Exact r4/AB29K01/start.sh and status.sh, ssh_log.py static guard patterns. No station calls. Local tests create artificial watch.py and original reservation markers in r5/records/lab0 through lab12. Hardware and identity are simulated. Scan preparation, hash and scan operations after cutoff.')
for f in [D/'PLAN.txt',D/'build.py',D/'foreground.sh',D/'check.py',R/'build.txt',R/'pre.txt',R/'first.txt',R/'rc.txt']:
 print('premise 1-3',f,sha(f.read_bytes()))
log=(R/'first.txt').read_text(encoding='utf-8-sig').splitlines()
print('PC check count',sum(' observed ' in x for x in log))
check('result',log[-1],'PASS foreground PC only')
check('exit',(R/'rc.txt').read_text(encoding='utf-8-sig').splitlines()[-1],'rc=0')
