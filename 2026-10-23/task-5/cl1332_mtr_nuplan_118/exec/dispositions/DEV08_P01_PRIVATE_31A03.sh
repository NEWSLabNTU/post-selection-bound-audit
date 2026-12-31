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
phase='private'
try:
    def require(ok):
        if not ok:raise ValueError()
    dst=Path(dst)
    phase='mount'
    require(dst.parent.resolve(strict=True)==dst.parent)
    fs,root,source,opts=subprocess.check_output(['findmnt','-n','-o','FSTYPE,TARGET,SOURCE,OPTIONS','-T',str(dst.parent)],text=True,stderr=subprocess.DEVNULL).strip().split()
    require((fs,root,source)==(mount['fstype'],mount['path'],mount['source']) and ('user_id='+str(os.geteuid())) in opts.split(','))
    ds=dst.lstat()
    print('P01 PRIVATE',oct(stat.S_IMODE(ds.st_mode)),stat.S_ISDIR(ds.st_mode),ds.st_uid==os.geteuid(),'allow_other' in opts.split(','),'default_permissions' in opts.split(','),Path.home().stat().st_uid==os.geteuid(),oct(stat.S_IMODE(Path.home().stat().st_mode)),dst.is_relative_to(Path.home()))
    print('P01 PARENTS',*(oct(stat.S_IMODE(x.stat().st_mode)) for x in (dst.parent,Path(root))))
except BaseException as exc:
    print('P01 HOLD',phase,type(exc).__name__,getattr(exc,'errno',None))
    sys.exit(1)
END_ACTION_08
