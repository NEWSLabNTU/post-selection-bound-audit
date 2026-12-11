"""CL v0.50 step A: one read-only SSH preflight. Writes nothing on the server."""
import json,subprocess,sys,time
from pathlib import Path
HERE=Path(__file__).resolve().parent;OUT=HERE/'preflight'
SSH=['ssh','-i',r'C:\Users\12254\.ssh\id_ed25519','-o','BatchMode=yes','-o','StrictHostKeyChecking=yes',
 '-o',r'UserKnownHostsFile=C:\Users\12254\.ssh\known_hosts','-o','HostKeyAlgorithms=ssh-ed25519','-o','ConnectTimeout=15','thsxw@10.4.42.243']
PY='/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'
REMOTE=r'''
import hashlib,io,json,locale,os,shutil,sqlite3,stat,subprocess,sys,time
from pathlib import Path
gpu=subprocess.run(['nvidia-smi'],capture_output=True,text=True,check=True).stdout
P=Path('/mnt/disk1/thsxw/unitraj_av2_v1');D49=P/'isolation/d49_mem_a1';CL50=P/'isolation/cl50_mem_a1'
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def md5(p):return hashlib.md5(Path(p).read_bytes()).hexdigest()
def links(p):return [str(x) for x in (p,*p.parents) if x.is_symlink()]
import platform  # import only: no processor()/uname() call
plat=Path(platform.__file__).resolve()
sub=Path(subprocess.__file__).resolve()
which=shutil.which('uname');real=Path(which).resolve() if which else None
st=real.stat() if real else None
dpkg=Path('/var/lib/dpkg/info/coreutils.md5sums');rows=[]
if dpkg.is_file():
    for line in dpkg.read_text().splitlines():
        parts=line.split(None,1)
        if len(parts)==2 and parts[1].strip() in ('bin/uname','usr/bin/uname'):rows.append({'md5':parts[0],'path':parts[1].strip()})
w=io.TextIOWrapper(io.BytesIO())
def ident(pid):
    p=Path('/proc/%d/stat'%pid)
    try:raw=p.read_text()
    except FileNotFoundError:return None
    f=raw[raw.rfind(')')+2:].split()
    return {'pid':pid,'state':f[0],'start_ticks':int(f[19]),'session_id':int(f[3]),'process_group_id':int(f[2]),'parent_pid':int(f[1])}
db=D49/'test.sqlite3'
c=sqlite3.connect(db.as_uri()+'?mode=ro',uri=True)
unsettled=[dict(zip(('token','task_id','stage','component','output_root','reserved_bytes','actual_written_bytes','state'),r)) for r in
  c.execute("SELECT token,task_id,stage,component,output_root,reserved_bytes,actual_written_bytes,state FROM reservations WHERE state IN ('ACTIVE','HELD') ORDER BY created_unix_ns").fetchall()]
c.close()
print(json.dumps({'server_ns':time.time_ns(),'nvidia_smi':gpu,'sys_version':sys.version,'sys_executable':sys.executable,
 'platform_module':{'file':platform.__file__,'path':str(plat),'sha256':sha(plat),'symlinks':links(Path(platform.__file__).absolute())},
 'subprocess_module':{'file':subprocess.__file__,'path':str(sub),'sha256':sha(sub)},
 'uname':{'PATH':os.environ.get('PATH'),'which':which,'resolved':str(real) if real else None,
   'resolved_symlinks':links(real) if real else None,'sha256':sha(real) if real else None,'md5':md5(real) if real else None,
   'mode_octal':oct(st.st_mode) if st else None,'is_regular':stat.S_ISREG(st.st_mode) if st else None,
   'setuid_or_setgid':bool(st.st_mode&0o6000) if st else None,'executable':os.access(real,os.X_OK) if real else None,
   'dpkg_md5sums_file':str(dpkg),'dpkg_md5sums_exists':dpkg.is_file(),'dpkg_rows':rows},
 'text_decode':{'TextIOWrapper_encoding':w.encoding,'TextIOWrapper_errors':w.errors,'preferred_encoding':locale.getpreferredencoding(False),
   'LANG':os.environ.get('LANG'),'LC_ALL':os.environ.get('LC_ALL'),'LC_CTYPE':os.environ.get('LC_CTYPE')},
 'd49':{'service':ident(2322945),'controller':ident(2322946),'writer':ident(2322947),'ledger':str(db),'unsettled':unsettled},
 'cl50':{'path':str(CL50),'exists':CL50.exists(),'is_symlink':CL50.is_symlink()},
 'disk_free_bytes':shutil.disk_usage(P).free,'server_writes':0}))
'''
def main():
    OUT.mkdir(exist_ok=False)
    cp=subprocess.run(SSH+[PY+' -B -'],input=REMOTE.encode(),capture_output=True,timeout=90)
    (OUT/'SSH.stdout').write_bytes(cp.stdout);(OUT/'SSH.stderr').write_bytes(cp.stderr)
    if cp.returncode:print(cp.stderr.decode(errors='replace'));raise SystemExit(cp.returncode)
    d=json.loads(cp.stdout);u=d['uname'];svc=d['d49']['service']
    held={r['token']:r for r in d['d49']['unsettled']}
    # dpkg row bin/uname may be installed at /usr/bin/uname under merged /usr.
    md5ok=[r for r in u['dpkg_rows'] if r['md5']==u['md5'] and u['resolved'] in ('/'+r['path'],'/usr/'+r['path'])]
    R='/mnt/disk1/thsxw/unitraj_av2_v1/isolation/d49_mem_a1/compatibility/'
    gone=lambda p,t:p is None or p['start_ticks']!=t
    checks={
     'nvidia_smi_recorded':bool(d['nvidia_smi']),
     'platform_path':d['platform_module']['path']=='/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/platform.py',
     'platform_sha256':d['platform_module']['sha256']=='87e7d2f54b21b290b35dfa2bdcb66e4d80a275be8c9b6abd0fae3ceb3dd62547',
     'subprocess_path':d['subprocess_module']['path']=='/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/subprocess.py',
     'subprocess_sha256':d['subprocess_module']['sha256']=='53bb0d0780e166ef4ae94f3b2a817a8aae49a84d899db1f4c31f933d429057d6',
     'uname_found':bool(u['which'] and u['resolved']),
     'uname_resolved_no_symlink_dirs':u['resolved_symlinks']==[],
     'uname_regular_executable_not_setid':u['is_regular'] is True and u['executable'] is True and u['setuid_or_setgid'] is False,
     'uname_dpkg_md5_match':len(md5ok)==1,
     'text_decode_recorded':bool(d['text_decode']['TextIOWrapper_encoding']),
     'd49_service_identity':svc is not None and svc['start_ticks']==637478986 and svc['session_id']==2322945 and svc['process_group_id']==2322945,
     'd49_writer_gone':gone(d['d49']['writer'],637479103),
     'd49_controller_gone':gone(d['d49']['controller'],637479086),
     'd49_exactly_two_held':len(d['d49']['unsettled'])==2 and all(r['state']=='HELD' for r in d['d49']['unsettled']),
     'd49_runtime_held':held.get('93830df983bb407f8311a6e1a1bfb559',{}).get('task_id')=='d49-compatibility-runtime'
        and held['93830df983bb407f8311a6e1a1bfb559']['output_root']==R+'runtime'
        and held['93830df983bb407f8311a6e1a1bfb559']['reserved_bytes']==67702784 and held['93830df983bb407f8311a6e1a1bfb559']['actual_written_bytes']==20480,
     'd49_publish_held':held.get('dd5ca3e72db44cd6b5bdbf55a375a429',{}).get('task_id')=='d49-compatibility-publish'
        and held['dd5ca3e72db44cd6b5bdbf55a375a429']['output_root']==R+'reports'
        and held['dd5ca3e72db44cd6b5bdbf55a375a429']['reserved_bytes']==33820672 and held['dd5ca3e72db44cd6b5bdbf55a375a429']['actual_written_bytes']==8192,
     'cl50_absent':d['cl50']['exists'] is False and d['cl50']['is_symlink'] is False,
     'disk_free_recorded':type(d['disk_free_bytes']) is int}
    status='PASS' if all(checks.values()) else 'FAIL_STOP'
    (OUT/'PREFLIGHT.json').write_text(json.dumps(d,indent=2),encoding='utf-8')
    (OUT/'CHECKS.json').write_text(json.dumps({'status':status,'checks':checks,'uname_dpkg_matches':md5ok,'local_ns':time.time_ns()},indent=2),encoding='utf-8')
    print(json.dumps({'status':status,'failed':[k for k,v in checks.items() if not v]}))
    raise SystemExit(0 if status=='PASS' else 2)
if __name__=='__main__':main()
