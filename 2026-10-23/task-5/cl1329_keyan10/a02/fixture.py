from pathlib import Path
import hashlib,zipfile,io
D=Path(__file__).resolve().parent
f=zipfile.ZipFile(D.parent/'hp29/bound24_r2.zip')
z=zipfile.ZipFile(io.BytesIO(f.read('cl1312_hp_origin/code_only.zip')))
b=z.read('hp07_fd.py')
assert hashlib.sha256(b).hexdigest()=='87f184954bb140b6b1468cb8ce2c60c621d5889e04f9dc017a1e5dd2f4f25dec'
s=b.decode()
probe=s[:s.index('def send_fd')]+s[s.index('def receive('):s.index('def release(task')]
probe=probe[:probe.index('MODEL=')]+probe[probe.index('RUNTIME='):]
probe=probe.replace('RUNTIME=',"""CODE,BASE,MODEL=dirs[:3]
obj=[['H','test',i] for i in dirs[3:]]+[['pair','stub','/absent_'+str(i)] for i in range(3)]
r={'objects':obj,'uid':1000090,'entry':CODE,'python_sha256':'181f1035a41fb4dcfe6b56fd0fc7bbe3bd80eb361b55a1d54ad44bcb36c508c8'}
RUNTIME=""")
probe=probe.replace("need(h(wire(r['objects'])).hex()==OBJECTS)","need(len(r['objects'])==18 and r['objects']==obj)")
probe=probe.replace("need(path not in table", "need(path not in table")
probe+="\nad=h(wire(r)).hex()\n"
guest="import sys,json\ndirs=json.loads(sys.argv[1])\n"+probe+"""
attach(os.dup(0),r,ad)
print('guest hello ack ok')
"""
text="""set -eu
umask 077
date -Is
/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -I -B - <<'PY'
import os,tempfile,json,hashlib,socket
from pathlib import Path
assert socket.gethostname()=='newslab-server-241' and os.getuid()==1000090
root=tempfile.mkdtemp(dir='/home/thsxw',prefix='KEYAN10_blank_')
dirs=[root+'/'+str(i) for i in range(18)]
for p in dirs:os.mkdir(p,0o700)
"""+probe+"\nguest="+repr(guest)+"""
u='/usr/bin/unshare'
need(h(Path(u).read_bytes()).hex()=='9f41a192393e7a05b843ae51bd187a76e09482392d37275d796f8881db97dde6')
args=[u,'--user','--map-current-user','--mount','--propagation','private','--']+sandbox(r,{'PATH':'/usr/bin:/bin','HOME':'/tmp'},[PY,'-I','-B','-c',guest,json.dumps(dirs)])
try:
 host,peer=channel()
 with host,peer,subprocess.Popen(args,stdin=peer,stdout=subprocess.PIPE,stderr=subprocess.PIPE,cwd='/',env={'PATH':'/usr/bin:/bin','LANG':'C.UTF-8'},close_fds=True,shell=False,umask=0o077) as proc:
    peer.close()
    host.settimeout(10)
    try:
        parent,b=receive(host,HELLO.size)
        local,birth,uid,view,digest=HELLO.unpack(b)
        need(digest.hex()==ad and uid==os.geteuid()==r['uid'])
        pp=endpoint(parent,local,birth)
        raw=(pp/'mountinfo').read_bytes()
        need(mounts(r,raw)==view)
        need(host.send(h(b))==32)
        print('host credential / device / mounts / digest match',len(raw.splitlines()),'dirs',len(dirs))
    finally:
        host.close()
        out,err=proc.communicate(timeout=12)
        print(proc.returncode,out.decode()[:32],[x[:96] for x in err.decode().splitlines()[-5:]])
        need(proc.returncode==0)
finally:
 for p in dirs:os.rmdir(p)
 os.rmdir(root)
PY
date -Is
"""
with (D/'fixture.sh').open('xb') as w:w.write(text.encode())
