"""Read named PC records only. Distinguish connection failures, clean initial state and a finished install."""
from pathlib import Path
import json,sys,hashlib,datetime
T=Path(__file__).resolve().parents[2]
log=T/r'cl131_post_seed2_tools\phase_b\ssh_log'
def ck(k,o,e):
    print(k,'observed',o,'expected',e,flush=True)
    if o!=e: raise SystemExit(2)
def sha(x):return hashlib.sha256(x).hexdigest()
def pin(path,h):
    b=path.read_bytes()
    ck(path.name,sha(b),h)
    return b
adm=pin(T/r'cl829_mtr_formal_training_entry\exec\cl1330_mt\pc_prep_1226_b\admin241.sh','b95a92b251e1dd83cb2602b0281c77a6b6cf0602819f41184e83c39a0b66bc99')
ins=pin(T/r'cl829_mtr_formal_training_entry\exec\cl1330_mt\run1_1226_pc\deploy.sh','c91e1263c337818036b0e5b2528964294fe937d683507433e250763d8087381e')
pin(T/r'cl131_post_seed2_tools\phase_b\ssh_log.py','a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2')
def read(n,h,script,timeout=False):
    ck('decimal number',n.isdecimal(),True)
    p=log/(n+'_10.4.42.241')
    m=json.loads(pin(p/'meta.json',h))
    ck('host number and rc',[m['host'],m['n'],m['rc']],['10.4.42.241',int(n),255 if timeout else 0])
    ck('effective request',sha(script),m['request_sha256'])
    ck('request contents',(p/'request.txt').read_bytes().replace(b'\r\n',b'\n')==script,True)
    st=pin(p/'stdout.txt',m['stdout_sha256'])
    err=pin(p/'stderr.txt',m['stderr_sha256'])
    if timeout:
        ck('no stdout',len(st),0)
        ck('TCP stage',err.decode('ascii').splitlines(),['ssh: connect to host 10.4.42.241 port 22: Connection timed out'])
    else:ck('empty stderr',len(err),0)
    a,b=map(datetime.datetime.fromisoformat,(m['start'],m['end']))
    ck('time order',b>=a,True)
    print(n,m['start'],m['end'])
    return a,b,st.decode().splitlines()
def admin(n,h,after=None,installed=False):
    a,b,lines=read(n,h,adm)
    if after is not None:ck('after hold',a>=after,True)
    fixed=['hostname observed newslab-server-241 expected newslab-server-241','uid observed 1000090 expected 1000090','login observed thsxw expected thsxw','/home/thsxw/mtr_womd_first_read_run1 exists drwx------ 1000090','signed exists drwx------ 1000090','root absent','parent.txt absent','same_uid_run_count 0 expected 0','same_uid_run_pgrep_absent observed 1 expected 1']
    for t in ['watch','RELEASE.json','/home/thsxw/mtr_womd_first_read_5/code','/mnt/evo/thsxw/mtr_womd_first_read_run1_spare']:
        fixed.append(t+(' exists '+('-rw-------' if t=='RELEASE.json' else 'drwx------')+' 1000090' if installed else ' absent'))
    for line in fixed:ck(line,lines.count(line),1)
    for v in ('/home','/mnt/evo'):
        rows=[r for r in lines if r.startswith('volume '+v+' ')]
        ck(v+' sample',len(rows),1)
        ck(v+' minimum',int(rows[0].split('available_bytes ')[1].split()[0])>=20000000000,True)
    for line in lines:
        if 'load ' in line or 'read_Bps' in line or 'swap_delta' in line or 'MemAvailable' in line:print(line)
    return b
b0=admin('12681','a3271037e72babaaf69fcff586e1a415627c75990855565dbf4b02c9759f61f7')
a,b,_=read('12682','13580105bacefa18826ea3dc522613ed77bf45cba5faee09fe0cd5a6d5f5376e',ins,True)
ck('bootstrap before connection',b0<a,True)
ck('connection failed at',b.isoformat(),'2026-12-26T14:54:00+08:00')
after=b+datetime.timedelta(minutes=5)
print('not before',after.isoformat())
if len(sys.argv)>1:
    ck('arguments',len(sys.argv),4)
    ck('mode',sys.argv[3] in ('clean','installed'),True)
    admin(sys.argv[1],sys.argv[2],after,sys.argv[3]=='installed')
