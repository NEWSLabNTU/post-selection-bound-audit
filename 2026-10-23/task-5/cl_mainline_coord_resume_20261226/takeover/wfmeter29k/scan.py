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
check('events sha256',sha(a),'d7067f80075b560f7593db923d6d905b730ec570cd6d500592b3b68125b0489d')
events=[json.loads(line) for line in a.splitlines()]
print('Own thread 01a2bfbb-dfb4-70f1-b416-739459568779 / turn 01a2bfc7-1faa-78c3-9e56-bb49feaf3df6. Prefix ending at WF29K01 POSIX PIN derivation. Shell commands exactly as displayed, file-change paths and types. No tool outputs.')
check('events',len(events),13)
check('first',events[0]['id'],'exec-e2ed732b-6167-48f7-b757-793503820192')
danger=re.compile(r'(?i)(?<![\w.-])(?:remove-item|move-item|erase|rmdir|del|rd|rm|mv|unlink|shred|truncate|clear-content|format-volume|chmod|chown|kill|pkill|stop-process|shutdown|scp|sftp|ssh|rsync|push)(?:\s|$)|\b(?:shutil\.rmtree|os\.remove|os\.unlink|os\.replace|os\.kill|git\s+(?:reset|clean|restore|checkout|push))\b')
hits=[]; changed=[]; cmds=0
for i,x in enumerate(events):
 role='tool' if i in (3,6,11) else ('premise 1-4' if i<10 else 'POSIX binding')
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
print('Inputs internal to tests. PC-only r4/meter.in, worker_wf_k.py, WF_29K_STAGE.tsv and WF_29K_RUNTIME.tsv, ssh_log.py static guard patterns. Local tests create artificial administrative files in records/sample0 to sample2. No calls to a site or actual worker. C4513 status and exit, package, shadow process topology and OS checks are simulated. Scan preparation and evidence hash operations after cutoff.')
for f in [D/'PLAN.txt',D/'build.py',D/'wf.in',D/'start.sh',D/'status.sh',D/'check.py',R/'build.txt',R/'pre.txt',R/'first.txt',R/'rc.txt',D/'pin_posix.py',R/'pin_posix.txt']:
 print('premise 1-4 or POSIX',f,sha(f.read_bytes()))
log=(R/'first.txt').read_text(encoding='utf-8-sig').splitlines()
print('PC check count',sum(' observed ' in x for x in log))
check('result',log[-1],'PASS PC only')
check('exit',(R/'rc.txt').read_text(encoding='utf-8-sig').splitlines()[-1],'rc=0')
