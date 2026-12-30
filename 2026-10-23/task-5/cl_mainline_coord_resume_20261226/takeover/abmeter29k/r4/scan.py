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
check('events sha256',sha(a),'556e7cbe6270f63a9e8c4f8c5b961ff1a76eeff426d6323c5268a823fabb520d')
events=[json.loads(line) for line in a.splitlines()]
print('Own thread 01a2bfbb-dfb4-70f1-b416-739459568779 / turn 01a2bfbb-e1d1-7011-95f0-eae10c9bd3e1. Prefix ending at 29J and supervisor reread. Shell commands exactly as displayed, file-change paths and types. No tool outputs.')
check('events',len(events),52)
check('first',events[0]['id'],'exec-57c9a133-1220-4360-88df-31316e4988eb')
danger=re.compile(r'(?i)(?<![\w.-])(?:remove-item|move-item|erase|rmdir|del|rd|rm|mv|unlink|shred|truncate|clear-content|format-volume|chmod|chown|kill|pkill|stop-process|shutdown|scp|sftp|ssh|rsync|push)(?:\s|$)|\b(?:shutil\.rmtree|os\.remove|os\.unlink|os\.replace|os\.kill|git\s+(?:reset|clean|restore|checkout|push))\b')
hits=[]; changed=[]; cmds=0
for i,x in enumerate(events):
 role=('premise 1-3' if i in (1,2,49,50,51) else 'background' if i in (0,48) else 'tool')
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
print('Individual dynamic paths internal to tests: fake local <run>/records/mock/local.sh and fake admin files {0,1,2,3,reject}/watch.py and {issued,tmux,reserved,began,end}.{new,json}, subset according to failures. No actual site call. Self-audit metadata after cutoff includes command_events.jsonl, scan.py, records/scan.txt and hash checks. Ordinary repeated file references are tools unless in numbered evidence below.')
for f in [D/'PLAN.txt',D/'render.py',D/'meter.in',D/'check.py',R/'pre.txt',R/'first.txt',R/'rc.txt',R/'changes.diff']:
 print('premise 1-3',f,sha(f.read_bytes()))
for n in ('records/first.txt','records/diagnostic.txt','r2/records/changes.diff','r2/records/first.txt','r2_mock_priv/records/first.txt','r3/records/changes.diff','r3/records/first.txt','r3/records/time.txt'):
 f=D.parent/n
 print('tool failure or diagnosis',n,sha(f.read_bytes()))
log=(R/'first.txt').read_text(encoding='utf-8-sig').splitlines()
print('PC check count',sum(' observed ' in x for x in log))
check('result',log[-1],'PASS PC ONLY')
check('exit',(R/'rc.txt').read_text(encoding='utf-8-sig').splitlines()[-1],'rc=0')
print('Premises 1-3 of PLAN.txt: check.py specifies filenames and pins for CL436 handoff and adjacent receipt, supervisor, shell, worker and SSH guard source. Full raw comparisons in records/first.txt. Linux, tmux, remote startup, real workload and exact deployment remain outside this simulation.')
