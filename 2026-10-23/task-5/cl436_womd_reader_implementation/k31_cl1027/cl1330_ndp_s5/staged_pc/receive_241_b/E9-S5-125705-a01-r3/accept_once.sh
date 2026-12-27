set -euo pipefail
umask 077
cd /home/thsxw/cl1330_ndp_s5_E9-S5-125705-a01-r3
export CUDA_VISIBLE_DEVICES='' MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
nice -n 19 ionice -c3 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -IB -u - <<'ADMIN_ONLY'
"""This template is rendered only for an externally issued grant. No arguments on import."""
import os,sys,json,hashlib,time,base64,subprocess,signal,socket
from pathlib import Path
def need(v):
    if not v:raise ValueError('S5 one-shot contract')
def sha(v):return hashlib.sha256(v).hexdigest()
def pack(x):return json.dumps(x,sort_keys=True,separators=(',',':'),ensure_ascii=False,allow_nan=False).encode()
def check(p,h):
    need(p.resolve(strict=True)==p and p.is_file())
    data=p.read_bytes()
    need(sha(data)==h)
    return data
def boot():return Path('/proc/sys/kernel/random/boot_id').read_text().strip()
def proc(pid):
    status=(Path('/proc')/str(pid)/'stat').read_bytes().rsplit(b')',1)[1].split()
    return int(status[19])
def environment():
    need(sys.flags.isolated and sys.dont_write_bytecode and os.environ.get('CUDA_VISIBLE_DEVICES')=='')
    need(socket.gethostname()=='newslab-server-241' and os.getuid()==os.geteuid()==1000090)
    need(sys.executable==PY and sha(Path(PY).read_bytes())==PY_SHA)
    need(ROOT.resolve(strict=True)==ROOT and ROOT==Path.cwd() and ROOT.name=='cl1330_ndp_s5_'+ATTEMPT)
    need(boot()==BOOT)
    for d in (ROOT,ADMIN,ROOT/'restricted',CODE):
        st=d.stat()
        need(d.resolve(strict=True)==d and d.is_dir() and st.st_uid==1000090 and st.st_mode&0o077==0)
def verified(raw):
    need(sha(raw)==EXTERNAL)
    r=json.loads(raw)
    need(pack(r)+b'\n'==raw and r['root']==str(ADMIN))
    a,t=r['scope'],r['ticket']
    need(a['owner_sha256']==OWNER and a['request_sha256']==REQUEST and a['package_sha256']==PACKAGE)
    need(a['delta_sha256']==DELTA)
    need(a['receipt_sha256']==RECEIPT and a['site_review']==REVIEW and a['resources']['boot']==BOOT)
    need(t['context']==sha(pack(a))==CONTEXT and t['attempt']==ATTEMPT)
    return r

ATTEMPT='E9-S5-125705-a01-r3'
OWNER='d19fe0df515e5810d3d3b7fb97fe34de6c67caf6ab9c71487961fd0dca2ee17b'
REQUEST='feaeb234b03aa7d962cf7b33c24a14c3560778f8947e4ff6c262f4773c197ae3'
PACKAGE='b6dfe63e19d39df5188bdaae8eda574161beca047d452a36bcf27663c323e604'
READER='710656ec98e4f919e961687d5b7f179099fa06933a0c17a1ec05d8943b70014e'
RECEIPT='7f167f9cd3d13b2dda2dc8b9fb8b72cc621de4b891bd8049264a4198ce9e0216'
PY='/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'
PY_SHA='181f1035a41fb4dcfe6b56fd0fc7bbe3bd80eb361b55a1d54ad44bcb36c508c8'
EXTERNAL='c314084e78c067871a7581c3b71270591f48ad1bbfc74ff6f98287478de2e819'
REVIEW='99204f32c64493f5e1c2c6a048b3323efba77c21608cf6f73753ba301d9a94db'
CONTEXT='090e56670d486a7bf8d98038b8dd1d7edae2d1006c3bb623c5b55dd113d186a0'
BOOT='a11acd87-d3ec-4314-b818-3d5377592b66'
DELTA='1f84f55a228b99936cd5fd0b745209b352cd305285adc7f2ccb8731cdd494a8b'
ROOT=Path('/home/thsxw/cl1330_ndp_s5_E9-S5-125705-a01-r3')
CODE=ROOT/'code'
ADMIN=ROOT/'admin'
GRANT=ROOT/'grant.json'
def install(encoded,watcher):
    import fcntl
    environment()
    old=Path('/home/thsxw/cl1330_ndp_s5_E9-S5-125705-a01-r2')
    need(old.resolve(strict=True)==old and {p.name for p in old.iterdir()}=={'code','admin','restricted'})
    need(not any((old/'admin').iterdir()) and not any((old/'restricted').iterdir()))
    old=Path('/home/thsxw/cl1330_ndp_s5_E9-S5-125705-a01')
    need(old.resolve(strict=True)==old and {p.name for p in old.iterdir()}=={'code','admin','restricted'})
    need(not any((old/'admin').iterdir()) and not any((old/'restricted').iterdir()))
    raw=base64.b64decode(encoded,validate=True)
    r=verified(raw)
    lock=os.open(ROOT,os.O_DIRECTORY|os.O_CLOEXEC)
    try:
        fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
        need({p.name for p in ROOT.iterdir()}=={'code','admin','restricted'})
        need(not any(ADMIN.iterdir()) and not any((ROOT/'restricted').iterdir()))
        m=json.loads(check(CODE/'FILES.json',PACKAGE))
        need(len(m)==98 and m['code.json']==READER)
        found=set()
        for file in CODE.rglob('*'):
            need(not file.is_symlink())
            if file.is_dir():continue
            need(file.is_file() and file.stat().st_mode&0o222==0)
            found.add(file.relative_to(CODE).as_posix())
        need(found==set(m)|{'FILES.json'})
        for k,h in m.items():check(CODE/k,h)
        sys.path.insert(0,str(CODE))
        import site_entry,site_custody,parent
        site_entry.platform_guard(ROOT)
        scope,t=r['scope'],r['ticket']
        pins=(parent.FIRST,parent.BUCKETS,parent.READER)
        need(tuple(scope['pins'])==pins and site_custody.inventory(CODE,PACKAGE,pins)==m)
        ticket=parent.Ticket(**dict(t,cpu_set=tuple(t['cpu_set'])))
        site_entry.policy(ticket,scope['resources'])
        need(t['first_pin']==site_entry.first_pin(CODE,CONTEXT))
        need(set(t['cpu_set'])<=os.sched_getaffinity(0))
        need(scope['issued_ns']<=time.time_ns()<t['end_ns']-t['reserve_ns'])
        need(boot()==BOOT and not any(ADMIN.iterdir()) and not any((ROOT/'restricted').iterdir()))
        fd=os.open(GRANT,os.O_WRONLY|os.O_CREAT|os.O_EXCL|os.O_NOFOLLOW,0o400)
        with os.fdopen(fd,'wb') as f:
            need(f.write(raw)==len(raw))
            f.flush()
            os.fsync(f.fileno())
        os.fsync(lock)
        need(check(GRANT,EXTERNAL)==raw)
    finally:os.close(lock)
    signal.signal(signal.SIGHUP,signal.SIG_IGN)
    proc0=subprocess.Popen([PY,'-IB','-u','-c',watcher],cwd=ROOT,stdin=subprocess.DEVNULL,
             stdout=subprocess.PIPE,stderr=subprocess.DEVNULL,close_fds=True,start_new_session=True)
    line=proc0.stdout.readline()
    proc0.stdout.close()
    need(line and json.loads(line)['supervisor']==proc0.pid)
    print(line.decode('ascii').strip(),flush=True)
if __name__=='__main__':install('eyJyb290IjoiL2hvbWUvdGhzeHcvY2wxMzMwX25kcF9zNV9FOS1TNS0xMjU3MDUtYTAxLXIzL2FkbWluIiwic2NvcGUiOnsiZGVsdGFfc2hhMjU2IjoiMWY4NGY1NWEyMjhiOTk5MzZjZDVmZDBiNzQ1MjA5YjM1MmNkMzA1Mjg1YWRjN2YyY2NiODczMWNkZDQ5NGE4YiIsImVudHJvcHkiOjEyNTcwNSwiZ3JvdXBzIjoxMDcsImhvc3QiOiIyNDEiLCJpc3N1ZWRfbnMiOjE3OTc4NTA4NjIyMDc4NTgzMDAsIm1vZGUiOiJpbnRlZ3JhdGVkIiwibW9kZWwiOiJORFBOZXQiLCJvd25lcl9zaGEyNTYiOiJkMTlmZTBkZjUxNWU1ODEwZDNkM2I3ZmI5N2ZlMzRkZTZjNjdjYWY2YWI5YzcxNDg3OTYxZmQwZGNhMmVlMTdiIiwicGFja2FnZV9zaGEyNTYiOiJiNmRmZTYzZTE5ZDM5ZGY1MTg4YmRhYWU4ZWRhNTc0MTYxYmVjYTA0N2Q0NTJhMzZiY2YyNzY2M2MzMjNlNjA0IiwicGlucyI6WyI4ODNkODE2NDdhMzE2MTc5MDJlYzUyMjNkZmIwNGI0OTlmMTY5NjhjZTc2ZGJkZTI1NjAyNDg0Yjc5NWI3ZWM5IiwiM2EwMWU3YWRiZWNjNWE4Yzc1M2FjZTE0NTEyOTU5YWMyYzdlMzk2MWIxNzAzMTI1Nzk3OWJjNzk0ZjY5YmVmZSIsIjcyZjZmMjI0YjYwZGIyM2I0YWUzOTA4NzA5ZGU5NDM0ODFkMmRkMWFmNDY4Y2Y4YjRhMGU0ZTMzNWJjZTBkZGEiXSwicmVjZWlwdF9zaGEyNTYiOiI3ZjE2N2Y5Y2QzZDEzYjJkZGEyZGM4YjlmYjhiNzJjYzYyMWRlNGI4OTFiZDgwNDkyNjRhNDE5OGNlOWUwMjE2IiwicmVxdWVzdF9zaGEyNTYiOiJmZWFlYjIzNGIwM2FhN2Q5NjJjZjdiMzNjMjRhMTRjMzU2MDc3OGY4OTQ3ZTRmZjZjMjYyZjQ3NzNjMTk3YWUzIiwicmVzb3VyY2VzIjp7ImJvb3QiOiJhMTFhY2Q4Ny1kM2VjLTQzMTQtYjgxOC0zZDUzNzc1OTJiNjYiLCJkaXNrX2J5dGVzIjoyMTQ3NDgzNjQ4LCJpZGxlX21hcmdpbiI6MiwiaW5vZGVzIjoxMDAwMDAsInByaW9yaXR5X3VudGlsX25zIjoxNzk5OTI0NDYyMTYyOTIzNDAwLCJwcm90ZWN0ZWRfY29yZXMiOjEwLCJwcm90ZWN0ZWRfY3B1cyI6WzcsMjNdLCJyZXNlcnZhdGlvbnMiOlt7ImJhbmtzIjp0cnVlLCJjYXAiOjEwMDkzMTczMTQ1NiwiZW52ZWxvcGUiOiJkZW5zZSIsIm9uX2V4aXQiOiJyZXNlcnZlIiwicGlkIjozNjU0NDk1LCJyZWxlYXNlX3BpbiI6Ijk4NTZlYzk5OGQxYWZiNWNlODQwNGI0NmExYmEzMTc2OTBkMmZjMzg2YTJjMDlkYjU4MjQwNzg5ODgyMDkwOGMiLCJyb2xlIjoiSzYiLCJzdGF0dXMiOiJydW5uaW5nIiwidGljayI6MzE0NjQ3NzZ9LHsiY2FwIjo3NTE2MTkyNzY4MCwiZW52ZWxvcGUiOiJkZW5zZSIsImxpdmVfcGluIjoiMjU5YThiM2JjMjIzY2NmZDQ1M2NmYzc0MjI3ZjMxN2I2NGYxNDNhNWQ1YmVlNGY2YjkzNWZjZjBkYjlhNjFlZCIsInJlbGVhc2VfcGluIjoiNDQ0ZDUxZGFmNmJjNDVmMzQ1Yzg1YmFkYjIwZDVhNWEyYWIwYThkYmUxYmViYWVlMWE4Y2I5ZmRjNzVhNzI3NyIsInJvbGUiOiJUMSIsInN0YXR1cyI6Im91dHN0YW5kaW5nIn0seyJjYXAiOjIxNDc0ODM2NDgwLCJlbnZlbG9wZSI6Im93bi5hMDIiLCJvbl9leGl0IjoicmVzZXJ2ZSIsInBpZCI6NDU3MDMyLCJyZWxlYXNlX3BpbiI6IjJiNmNmODhkNTFmOGQ1NTM0NjVlNjRjOGRmMDA2NjUxMjdlNzQ1NDliZjNlMDFmMzA1NWNmZWQ1NzNhYzY1ZWIiLCJyb2xlIjoiYTAyIiwic3RhdHVzIjoicnVubmluZyIsInRpY2siOjQwMDA2NTY4fSx7ImNhcCI6MCwiZW52ZWxvcGUiOiJvd24uV0YiLCJleGl0X2V2aWRlbmNlIjoiNjEyZjZjOGRjZmE0NjViMjU0ZGZmMzZkZmU1YjkzMDIxMzQ0NTQwODEwNzkzZDA2NmYxM2JlOTY5MTk2ZDljZSIsInJvbGUiOiJXRiIsInN0YXR1cyI6InJlbGVhc2VkIn0seyJjYXAiOjIxNDc0ODM2NDgsImVudmVsb3BlIjoibWFuYWdlbWVudCIsInJvbGUiOiJtYW5hZ2VtZW50Iiwic3RhdHVzIjoib3V0c3RhbmRpbmcifV19LCJzY29wZSI6IkU5Iiwic2l0ZSI6IlM1Iiwic2l0ZV9yZXZpZXciOiI5OTIwNGYzMmM2NDQ5M2Y1ZTFjMmM2YTA0OGIzMzIzZWZiYTc3YzIxNjA4Y2Y2ZjczNzUzYmEzMDFkOWE5NGRiIiwidHJhaW5pbmciOiJwZW5kaW5nX2NvbnRyb2wifSwidGlja2V0Ijp7ImF0dGVtcHQiOiJFOS1TNS0xMjU3MDUtYTAxLXIzIiwiY29udGV4dCI6IjA5MGU1NjY3MGQ0ODZhN2JmOGQ5ODAzOGI4ZGQxZDdlZGFlMmQxMDA2YzNiYjYyM2M1YjU1ZGQxMTNkMTg2YTAiLCJjcHVfYnVkZ2V0X25zIjoyMDczNjAwMDAwMDAwMDAwLCJjcHVfc2V0IjpbMSwyLDRdLCJlbmRfbnMiOjE3OTk5MjQ0NjIxNjI5MjM0MDAsImVwcyI6MWUtMDYsImZhY3Rvcl9wZXJtaWxsZSI6MTI1MCwiZmlyc3RfcGluIjoiMTVhM2ZkN2FjMzY0NjBjNmFmM2E0NTcwMTljYzM4Mzg3YjQxNTRlNjYwZmIwNmUwZjMzZmMwOGQ3NmQ1ZmI1ZSIsIm1heF9wMF9ucyI6MTQ0MDAwMDAwMDAwMDAsInBhcmFsbGVsIjozLCJyZXNlcnZlX25zIjoyMTYwMDAwMDAwMDAwMCwid29ya2VyX2J5dGVzIjoyMTQ3NDgzNjQ4MH19Cg==','"""This template is rendered only for an externally issued grant. No arguments on import."""\nimport os,sys,json,hashlib,time,base64,subprocess,signal,socket\nfrom pathlib import Path\ndef need(v):\n    if not v:raise ValueError(\'S5 one-shot contract\')\ndef sha(v):return hashlib.sha256(v).hexdigest()\ndef pack(x):return json.dumps(x,sort_keys=True,separators=(\',\',\':\'),ensure_ascii=False,allow_nan=False).encode()\ndef check(p,h):\n    need(p.resolve(strict=True)==p and p.is_file())\n    data=p.read_bytes()\n    need(sha(data)==h)\n    return data\ndef boot():return Path(\'/proc/sys/kernel/random/boot_id\').read_text().strip()\ndef proc(pid):\n    status=(Path(\'/proc\')/str(pid)/\'stat\').read_bytes().rsplit(b\')\',1)[1].split()\n    return int(status[19])\ndef environment():\n    need(sys.flags.isolated and sys.dont_write_bytecode and os.environ.get(\'CUDA_VISIBLE_DEVICES\')==\'\')\n    need(socket.gethostname()==\'newslab-server-241\' and os.getuid()==os.geteuid()==1000090)\n    need(sys.executable==PY and sha(Path(PY).read_bytes())==PY_SHA)\n    need(ROOT.resolve(strict=True)==ROOT and ROOT==Path.cwd() and ROOT.name==\'cl1330_ndp_s5_\'+ATTEMPT)\n    need(boot()==BOOT)\n    for d in (ROOT,ADMIN,ROOT/\'restricted\',CODE):\n        st=d.stat()\n        need(d.resolve(strict=True)==d and d.is_dir() and st.st_uid==1000090 and st.st_mode&0o077==0)\ndef verified(raw):\n    need(sha(raw)==EXTERNAL)\n    r=json.loads(raw)\n    need(pack(r)+b\'\\n\'==raw and r[\'root\']==str(ADMIN))\n    a,t=r[\'scope\'],r[\'ticket\']\n    need(a[\'owner_sha256\']==OWNER and a[\'request_sha256\']==REQUEST and a[\'package_sha256\']==PACKAGE)\n    need(a[\'delta_sha256\']==DELTA)\n    need(a[\'receipt_sha256\']==RECEIPT and a[\'site_review\']==REVIEW and a[\'resources\'][\'boot\']==BOOT)\n    need(t[\'context\']==sha(pack(a))==CONTEXT and t[\'attempt\']==ATTEMPT)\n    return r\n\nATTEMPT=\'E9-S5-125705-a01-r3\'\nOWNER=\'d19fe0df515e5810d3d3b7fb97fe34de6c67caf6ab9c71487961fd0dca2ee17b\'\nREQUEST=\'feaeb234b03aa7d962cf7b33c24a14c3560778f8947e4ff6c262f4773c197ae3\'\nPACKAGE=\'b6dfe63e19d39df5188bdaae8eda574161beca047d452a36bcf27663c323e604\'\nREADER=\'710656ec98e4f919e961687d5b7f179099fa06933a0c17a1ec05d8943b70014e\'\nRECEIPT=\'7f167f9cd3d13b2dda2dc8b9fb8b72cc621de4b891bd8049264a4198ce9e0216\'\nPY=\'/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python\'\nPY_SHA=\'181f1035a41fb4dcfe6b56fd0fc7bbe3bd80eb361b55a1d54ad44bcb36c508c8\'\nEXTERNAL=\'c314084e78c067871a7581c3b71270591f48ad1bbfc74ff6f98287478de2e819\'\nREVIEW=\'99204f32c64493f5e1c2c6a048b3323efba77c21608cf6f73753ba301d9a94db\'\nCONTEXT=\'090e56670d486a7bf8d98038b8dd1d7edae2d1006c3bb623c5b55dd113d186a0\'\nBOOT=\'a11acd87-d3ec-4314-b818-3d5377592b66\'\nDELTA=\'1f84f55a228b99936cd5fd0b745209b352cd305285adc7f2ccb8731cdd494a8b\'\nROOT=Path(\'/home/thsxw/cl1330_ndp_s5_E9-S5-125705-a01-r3\')\nCODE=ROOT/\'code\'\nADMIN=ROOT/\'admin\'\nGRANT=ROOT/\'grant.json\'\ndef supervise(entry):\n    environment()\n    verified(check(GRANT,EXTERNAL))\n    need(not any(ADMIN.iterdir()))\n    rec=dict(attempt=ATTEMPT,context=CONTEXT,grant_sha=EXTERNAL,package=PACKAGE,boot=BOOT,\n             supervisor=os.getpid(),supervisor_tick=proc(os.getpid()),launch_ns=time.time_ns())\n    p=subprocess.Popen([PY,\'-IB\',\'-u\',\'-c\',entry],cwd=ROOT,stdin=subprocess.DEVNULL,\n                       stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,close_fds=True)\n    rec.update(pid=p.pid,tick=proc(p.pid))\n    try:os.write(1,pack(rec)+b\'\\n\')\n    except OSError:pass\n    rc=p.wait()\n    rec.update(rc=rc,end_ns=time.time_ns())\n    fd=os.open(ADMIN/\'outer.exit.json\',os.O_WRONLY|os.O_CREAT|os.O_EXCL|os.O_NOFOLLOW,0o600)\n    with os.fdopen(fd,\'wb\') as f:\n        raw=pack(rec)+b\'\\n\'\n        need(f.write(raw)==len(raw))\n        f.flush()\n        os.fsync(f.fileno())\n    d=os.open(ADMIN,os.O_DIRECTORY)\n    try:os.fsync(d)\n    finally:os.close(d)\n    sys.exit(0 if rc==0 else 1)\nif __name__==\'__main__\':supervise(\'"""This template is rendered only for an externally issued grant. No arguments on import."""\\nimport os,sys,json,hashlib,time,base64,subprocess,signal,socket\\nfrom pathlib import Path\\ndef need(v):\\n    if not v:raise ValueError(\\\'S5 one-shot contract\\\')\\ndef sha(v):return hashlib.sha256(v).hexdigest()\\ndef pack(x):return json.dumps(x,sort_keys=True,separators=(\\\',\\\',\\\':\\\'),ensure_ascii=False,allow_nan=False).encode()\\ndef check(p,h):\\n    need(p.resolve(strict=True)==p and p.is_file())\\n    data=p.read_bytes()\\n    need(sha(data)==h)\\n    return data\\ndef boot():return Path(\\\'/proc/sys/kernel/random/boot_id\\\').read_text().strip()\\ndef proc(pid):\\n    status=(Path(\\\'/proc\\\')/str(pid)/\\\'stat\\\').read_bytes().rsplit(b\\\')\\\',1)[1].split()\\n    return int(status[19])\\ndef environment():\\n    need(sys.flags.isolated and sys.dont_write_bytecode and os.environ.get(\\\'CUDA_VISIBLE_DEVICES\\\')==\\\'\\\')\\n    need(socket.gethostname()==\\\'newslab-server-241\\\' and os.getuid()==os.geteuid()==1000090)\\n    need(sys.executable==PY and sha(Path(PY).read_bytes())==PY_SHA)\\n    need(ROOT.resolve(strict=True)==ROOT and ROOT==Path.cwd() and ROOT.name==\\\'cl1330_ndp_s5_\\\'+ATTEMPT)\\n    need(boot()==BOOT)\\n    for d in (ROOT,ADMIN,ROOT/\\\'restricted\\\',CODE):\\n        st=d.stat()\\n        need(d.resolve(strict=True)==d and d.is_dir() and st.st_uid==1000090 and st.st_mode&0o077==0)\\ndef verified(raw):\\n    need(sha(raw)==EXTERNAL)\\n    r=json.loads(raw)\\n    need(pack(r)+b\\\'\\\\n\\\'==raw and r[\\\'root\\\']==str(ADMIN))\\n    a,t=r[\\\'scope\\\'],r[\\\'ticket\\\']\\n    need(a[\\\'owner_sha256\\\']==OWNER and a[\\\'request_sha256\\\']==REQUEST and a[\\\'package_sha256\\\']==PACKAGE)\\n    need(a[\\\'delta_sha256\\\']==DELTA)\\n    need(a[\\\'receipt_sha256\\\']==RECEIPT and a[\\\'site_review\\\']==REVIEW and a[\\\'resources\\\'][\\\'boot\\\']==BOOT)\\n    need(t[\\\'context\\\']==sha(pack(a))==CONTEXT and t[\\\'attempt\\\']==ATTEMPT)\\n    return r\\n\\nATTEMPT=\\\'E9-S5-125705-a01-r3\\\'\\nOWNER=\\\'d19fe0df515e5810d3d3b7fb97fe34de6c67caf6ab9c71487961fd0dca2ee17b\\\'\\nREQUEST=\\\'feaeb234b03aa7d962cf7b33c24a14c3560778f8947e4ff6c262f4773c197ae3\\\'\\nPACKAGE=\\\'b6dfe63e19d39df5188bdaae8eda574161beca047d452a36bcf27663c323e604\\\'\\nREADER=\\\'710656ec98e4f919e961687d5b7f179099fa06933a0c17a1ec05d8943b70014e\\\'\\nRECEIPT=\\\'7f167f9cd3d13b2dda2dc8b9fb8b72cc621de4b891bd8049264a4198ce9e0216\\\'\\nPY=\\\'/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python\\\'\\nPY_SHA=\\\'181f1035a41fb4dcfe6b56fd0fc7bbe3bd80eb361b55a1d54ad44bcb36c508c8\\\'\\nEXTERNAL=\\\'c314084e78c067871a7581c3b71270591f48ad1bbfc74ff6f98287478de2e819\\\'\\nREVIEW=\\\'99204f32c64493f5e1c2c6a048b3323efba77c21608cf6f73753ba301d9a94db\\\'\\nCONTEXT=\\\'090e56670d486a7bf8d98038b8dd1d7edae2d1006c3bb623c5b55dd113d186a0\\\'\\nBOOT=\\\'a11acd87-d3ec-4314-b818-3d5377592b66\\\'\\nDELTA=\\\'1f84f55a228b99936cd5fd0b745209b352cd305285adc7f2ccb8731cdd494a8b\\\'\\nROOT=Path(\\\'/home/thsxw/cl1330_ndp_s5_E9-S5-125705-a01-r3\\\')\\nCODE=ROOT/\\\'code\\\'\\nADMIN=ROOT/\\\'admin\\\'\\nGRANT=ROOT/\\\'grant.json\\\'\\nif __name__==\\\'__main__\\\':\\n    environment()\\n    verified(check(GRANT,EXTERNAL))\\n    sys.path.insert(0,str(CODE))\\n    import site_entry\\n    site_entry.run(ROOT,EXTERNAL,PACKAGE)\\n\')\n')
ADMIN_ONLY
