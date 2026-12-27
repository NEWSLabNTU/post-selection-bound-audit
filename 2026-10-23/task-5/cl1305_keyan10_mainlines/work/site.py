import subprocess,sys,datetime,hashlib,concurrent.futures
from pathlib import Path
W=Path(__file__).resolve().parent
src=W.parents[1]/'cl820_labdrive_loader/exec'
sys.path.insert(0,str(src))
def h(b):return hashlib.sha256(b).hexdigest()
assert h((src/'transport.py').read_bytes())=='4edd621460af459f5a0dbcfcf5eb1165a157e349ba0de125947b57847c1ebab3'
from transport import ssh
def now():return datetime.datetime.now().astimezone().isoformat(timespec='seconds')
def read(arg):
 host=arg[:3]
 assert host in ('118','142','133','139') and arg.isalnum()
 p=W/('check'+arg+'.sh')
 data=p.read_bytes()
 cmd=ssh(host,['bash','--noprofile','--norc','-s']) if host in ['118','142'] else ['ssh','-F','none','-o','BatchMode=yes','-o','StrictHostKeyChecking=yes','-o','UpdateHostKeys=no','-o','ConnectTimeout=8','thsxw@10.4.42.'+host,'bash --noprofile --norc -s']
 z=W/('obs'+arg+'.txt')
 with z.open('xb') as o:
    o.write((now()+' '+host+' '+p.name+' '+h(data)+'\n').encode())
    r=subprocess.run(cmd,input=data,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,timeout=55)
    o.write(r.stdout);o.write(('\n'+now()+' status '+str(r.returncode)+'\n').encode())
 return z.read_text('utf8',errors='replace')
if __name__=='__main__':
 with concurrent.futures.ThreadPoolExecutor(4) as pool:
    for s in pool.map(read,sys.argv[1:]):print(s)
