nvidia-smi -i 1 --query-gpu=index --format=csv,noheader,nounits || exit $?
set -eu
umask 077
ulimit -c 0
exec /home/thsxw/cl820/cl823/venv/bin/python -IB -X utf8 - <<'END_ACTION_08'
src='/home/thsxw/mtr_eval_118_20261212/prod_r1/DEV08_CHECK27_A01/P01/packing_s08'
dst='/home/thsxw/labdrive_home/mtr_formal/nuplan/P06_SCORE_31A03_P01'
mount={'fstype': 'fuse.sshfs', 'path': '/home/thsxw/labdrive_home', 'source': 'thsxw@140.112.28.100:/home'}
pins={'DIFFERENCES.jsonl': '8ea0a6856d50adb59f86d7cf786bab569bb5b7af954cc5f395f7ae3846ef57b1', 'RECEIPT.json': '780bd939fc7add1b33d89068c4d77d58e42542d5605e2e1d717b1bde824f68ac'}
import hashlib,os,stat,pwd,socket,subprocess,sys
from pathlib import Path
phase='original'
try:
    def require(ok):
        if not ok:raise ValueError()
    def digest(path,out=None):
        h=hashlib.sha256()
        with path.open('rb') as f:
            for b in iter(lambda:f.read(1024*1024),b''):
                h.update(b)
                if out is not None:require(out.write(b)==len(b))
        return h.hexdigest()
    require(socket.gethostname().split('.')[0]=='newslab-118-server' and pwd.getpwuid(os.geteuid()).pw_name=='thsxw')
    src,dst=Path(src),Path(dst)
    for name,pin in pins.items():
        f=src/name
        require(f.resolve(strict=True)==f and f.is_file() and digest(f)==pin)
    phase='mount'
    require(dst.parent.resolve(strict=True)==dst.parent)
    fs,root,source,opts=subprocess.check_output(['findmnt','-n','-o','FSTYPE,TARGET,SOURCE,OPTIONS','-T',str(dst.parent)],text=True,stderr=subprocess.DEVNULL).strip().split()
    require((fs,root,source)==(mount['fstype'],mount['path'],mount['source']) and ('user_id='+str(os.geteuid())) in opts.split(','))
    phase='exclusive'
    require(not any(os.path.lexists(dst/k) for k in pins))
    ds=dst.lstat()
    require(stat.S_ISDIR(ds.st_mode) and stat.S_IMODE(ds.st_mode)==0o700)
    require('allow_other' not in opts.split(',') and ds.st_uid==os.geteuid())
    print('P01 PRIVATE_DIRECTORY',flush=True)
    for name,pin in pins.items():
        phase='copy_'+name
        f=dst/name
        with f.open('xb') as out:
            os.chmod(f,0o600)
            st=f.lstat()
            require(stat.S_ISREG(st.st_mode) and stat.S_IMODE(st.st_mode)==0o600 and st.st_uid==ds.st_uid)
            require(digest(src/name,out)==pin)
        phase='readback_'+name
        require(stat.S_IMODE(f.lstat().st_mode)==0o600 and digest(f)==pin)
        print('P01 MATCH',name,flush=True)
except BaseException as exc:
    print('P01 HOLD',phase,type(exc).__name__,getattr(exc,'errno',None))
    sys.exit(1)
END_ACTION_08
