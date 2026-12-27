set -eu
/usr/bin/python3 -IBS - <<'PY'
import os,stat,pwd,socket,hashlib,json,datetime
from pathlib import Path
def need(x):
 if not x:raise ValueError('unconfirmed')
need(socket.gethostname()=='newslab-118-server' and os.getuid()==1000090 and pwd.getpwuid(os.getuid()).pw_name=='thsxw')
V=Path('/mnt/renegade/thsxw')
E=V/'CL1323_dense_07_08/evidence'
def when():return datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).isoformat()
print('Taipei',when(),flush=True)
def get(p,expected=None):
 try:s=p.lstat()
 except FileNotFoundError:return None
 need(p.resolve(strict=True)==p and stat.S_ISREG(s.st_mode) and s.st_uid==os.getuid() and s.st_nlink==1 and s.st_size<1000000)
 z=p.read_bytes()
 need(len(z)==s.st_size)
 h=hashlib.sha256(z).hexdigest()
 need(expected is None or h==expected)
 print(p.relative_to(V),h,flush=True)
 return json.loads(z)
pins={'armed':'75be5068283e6edde3ad8033b8f0d3d01e22ead8a192f892e1c4d29921cddbc5','waiting07':'a9c3653ae49baabb50228647ad8dcc935d57a854a0f9bac16a2a4c6a65d25124'}
events={}
for name in ('armed','waiting07','terminal07.exit','accepted07','choice','plan.intent','plan.exit','issue.intent','issued','actual08','outer08.exit','accepted08','HOLD'):
 a=get(E/name,pins.get(name))
 if a is None:
  print('absent',name)
  continue
 need(a['kit']=='720d678c69a792cc855524be7e36250b78eec7e5f2d4404ed501501810b716e8' and a['review']=='4f39d194623615e9a8559084295a04e895c133853eb9eb65592be8e9149fd90b')
 print(name,{k:a[k] for k in ('at','branch','rc','kind','outer_rc') if k in a})
 events[name]=a
print('controller_rc',get(E/'rc'))
for seed in ('07','08'):
 p=V/('DT-B1-CL1322-'+seed+'-a01')
 d=p/'all'
 start=get(d/'start')
 done=get(d/'complete')
 exits=[get(d/('202610'+seed+'.'+str(j))/'exit') for j in range(3)]
 print(seed,'start',start and start['at'],'complete',done and done['at'],'exits',[v and v['rc'] for v in exits],'outer',get(p/'issue/rc'),'STOP',os.path.lexists(d/'STOP'),'YIELD',os.path.lexists(d/'YIELD'))
 if seed=='08':print('reservation exists',os.path.lexists(p/'reservation'),'admit_rc',get(p/'admit/rc'),'issue_start',os.path.lexists(p/'issue/start'))
print('Taipei',when())
PY
