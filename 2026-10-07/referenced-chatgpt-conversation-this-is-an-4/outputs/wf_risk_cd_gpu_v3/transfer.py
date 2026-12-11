"""Pinned-host-key source transfer. Password comes only from process environment."""
import os,pty,select,time,signal
from common import *

def copy_one(row):
 target=ROOT/row['relative'];target.parent.mkdir(parents=True,exist_ok=True)
 if target.exists() and target.stat().st_size==row['bytes'] and sha(target)==row['sha256']:
  os.utime(target,ns=(row['mtime_ns'],row['mtime_ns']));return
 partial=target.with_suffix(target.suffix+'.transfer');args=['/usr/bin/scp','-q','-p','-P','52950','-o','StrictHostKeyChecking=yes','-o','UserKnownHostsFile='+str(ROOT/'known_hosts'),'root@connect.bjb2.seetacloud.com:'+row['source'],str(partial)]
 pid,fd=pty.fork()
 if pid==0:os.execv(args[0],args)
 buffer=b'';deadline=time.monotonic()+1800;sent=False;status=None
 try:
  while time.monotonic()<deadline:
   ready,_,_=select.select([fd],[],[],1.)
   if ready:
    try:data=os.read(fd,8192)
    except OSError:data=b''
    buffer=(buffer+data)[-16384:]
    if b'password:' in buffer.lower() and not sent:
     os.write(fd,(os.environ['TASK_OLD_PASSWORD']+'\n').encode());sent=True;buffer=b''
   ended,status=os.waitpid(pid,os.WNOHANG)
   if ended:break
  else:os.kill(pid,signal.SIGTERM);os.waitpid(pid,0);raise TimeoutError('Source transfer timeout: '+row['relative'])
  if not os.WIFEXITED(status) or os.WEXITSTATUS(status)!=0:raise RuntimeError('Pinned scp failed: '+row['relative']+' '+buffer.decode(errors='replace').replace(os.environ['TASK_OLD_PASSWORD'],'[redacted]'))
 finally:os.close(fd)
 assert partial.stat().st_size==row['bytes'] and sha(partial)==row['sha256'],'Transfer hash mismatch'
 partial.replace(target);os.utime(target,ns=(row['mtime_ns'],row['mtime_ns']))

def main():
 register();m=read(ROOT/'STAGING_MANIFEST.json');assert m['passed'] and m['no_confirmation_DBs'];rows=[]
 for i,row in enumerate(m['files']):
  copy_one(row);rows.append(dict(relative=row['relative'],sha256=row['sha256'],bytes=row['bytes'],mtime_ns=row['mtime_ns']))
  write(ROOT/'transfer_progress.json',dict(done=i+1,total=len(m['files']),files=rows,complete=False));print('STAGED',i+1,len(m['files']),row['relative'],flush=True)
 write(ROOT/'transfer_complete.json',dict(passed=True,files=rows,source_manifest_sha256=sha(ROOT/'STAGING_MANIFEST.json'),confirmation_content_staged=False))
if __name__=='__main__':main()
