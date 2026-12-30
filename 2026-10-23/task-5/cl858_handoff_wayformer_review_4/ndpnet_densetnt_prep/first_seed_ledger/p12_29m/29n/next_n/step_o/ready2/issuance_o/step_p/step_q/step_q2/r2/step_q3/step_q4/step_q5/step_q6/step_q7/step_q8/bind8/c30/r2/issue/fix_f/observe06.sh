set -eu
umask 077
ulimit -c 0
exec /usr/bin/env -i PATH=/usr/bin:/bin LANG=C.UTF-8 HOME=/home/thsxw /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -IB -X utf8 - <<'ND_ADMIN_ONLY'
import json,os,stat,sys
from pathlib import Path
def need(v):
    if not v:raise ValueError()
def observe():
    need(os.uname().nodename.split('.')[0]=='newslab-server-241' and os.getuid()==os.geteuid()==1000090)
    root=Path('/home/thsxw/P12_ND_29O01')
    need(root.resolve(strict=True)==root)
    work=root/'P12_ND_29Q06'
    fg=work/'foreground'
    def probe(path,folder=False):
        try:s=path.lstat()
        except FileNotFoundError:return False
        need(s.st_uid==os.getuid() and (stat.S_ISDIR(s.st_mode) if folder else stat.S_ISREG(s.st_mode) and s.st_nlink==1))
        return True
    def read():
        need(probe(root,True))
        present=probe(work,True)
        flags={'work':present}
        flags['programs']=present and probe(work/'programs',True)
        flags['view']=present and probe(work/'view.json')
        flags['foreground']=present and probe(fg,True)
        for n in ('reserved','began','limits','hold','end'):
            flags[n]=flags['foreground'] and probe(fg/(n+'.json'))
        return flags
    flags=read()
    need(flags==read())
    print(json.dumps(flags,sort_keys=True))
try:observe()
except BaseException:
    print('ADMIN_HOLD')
    sys.exit(1)
ND_ADMIN_ONLY
