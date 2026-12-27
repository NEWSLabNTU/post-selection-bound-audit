set -eu
/usr/bin/python3 -I -B -S - <<'PY'
import os,datetime,base64,hashlib,json,subprocess
from pathlib import Path
def now():return datetime.datetime.now().astimezone().isoformat(timespec='microseconds')
p=Path('/proc/157348')
def call(fn):
 try:return fn()
 except OSError as e:return {'error':e.errno,'name':type(e).__name__}
def link():return os.readlink('/proc/157348/ns/user')
def status():return [v for v in (p/'status').read_text().splitlines() if v.split(':')[0] in ('Pid','PPid','Uid','Gid','State','TracerPid')]
uid=os.getuid()
assert uid==os.geteuid() and uid!=0
r=dict(start=now(),uid=uid,gid=os.getgid())
r['before']=call(link)
a=call(lambda:(p/'stat').read_bytes())
r['status']=call(status)
b=call(lambda:(p/'stat').read_bytes())
r['after']=call(link)
r['read_end']=now()
for name,raw in [('first',a),('second',b)]:
 if not isinstance(raw,bytes):r[name]=raw;continue
 v=raw.split()
 z=dict(base64=base64.b64encode(raw).decode(),sha256=hashlib.sha256(raw).hexdigest(),fields=len(v))
 r[name]=z
 if len(v)>=52 and v[:4]==[b'157348',b'(bash)',b'Z',b'157347'] and v[21]==b'397942858':
  w=int(v[51]);z.update(expected_identity=True,field52=w,WIFEXITED=os.WIFEXITED(w),WEXITSTATUS=os.WEXITSTATUS(w) if os.WIFEXITED(w) else None)
print(json.dumps(r,sort_keys=True),flush=True)
for cmd in [['id'],['tmux','-V'],['tmux','-L','WFTABLE1308a01','list-panes','-t','WF-TABLE-CL1308-a01','-F','version=#{version} server=#{pid} session=#{session_name} id=#{session_id} pane=#{pane_id} pane_pid=#{pane_pid} dead=#{pane_dead} status=[#{pane_dead_status}] signal=[#{pane_dead_signal}]'],['ps','-p','157348','-o','pid,ppid,uid,gid,stat,lstart,comm'],['uname','-r']]:
 q=subprocess.run(cmd,capture_output=True,text=True)
 print(json.dumps(dict(at=now(),cmd=cmd,rc=q.returncode,stdout=q.stdout,stderr=q.stderr)),flush=True)
PY
