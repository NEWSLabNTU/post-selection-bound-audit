set -eu
test "$(hostname)" = newslab-118-server
test "$(id -un)" = thsxw
date -Is
/usr/bin/python3 -IBS - <<'PY'
import os,stat
from pathlib import Path
uid=os.getuid()
base=Path('/home/thsxw')
assert uid==os.geteuid()==1000090 and base.resolve()==base and base.stat().st_uid==uid
dev=base.stat().st_dev
# Fixed own disk metadata only. Exclude venv, models, store, home listing and all links.
for rel in ('.cache/pip','cl820/wheels','cl820/wheelhouse','cl820/staging','cl820/cache',
            'cl820/cl823/wheels','cl820/cl823/wheelhouse','cl820/cl823/staging','cl820/cl823/cache',
            'dense_x118_20261211','dense_s0pre118_20261213','cl1147_118_abd','ndp_hours118_20261211'):
    p=base/rel
    def owned(s):
        return s.st_uid==uid and s.st_dev==dev and not stat.S_ISLNK(s.st_mode)
    try:
        here=base
        for part in Path(rel).parts:
            here=here/part
            a=here.lstat()
            if not owned(a) or not stat.S_ISDIR(a.st_mode):break
        else:
            total=single=files=skip=0
            todo=[p]
            while todo:
                path=todo.pop()
                with os.scandir(path) as entries:
                    for item in entries:
                        s=item.stat(follow_symlinks=False)
                        if not owned(s):skip+=1
                        elif stat.S_ISDIR(s.st_mode):todo.append(item.path)
                        elif stat.S_ISREG(s.st_mode):
                            files+=1
                            total+=512*s.st_blocks
                            if s.st_nlink==1:single+=512*s.st_blocks
                        else:skip+=1
            print(rel,'files',files,'allocated',total,'single_link',single,'excluded',skip)
            continue
        print(rel,'excluded')
    except OSError as exc:print(rel,'metadata_errno',exc.errno)
for path in (base,Path('/mnt/renegade/thsxw')):
    v=os.statvfs(path)
    print(path,'free_B',v.f_bavail*v.f_frsize,'inodes',v.f_favail)
PY
date -Is
cd /home/thsxw/dense_B1_cl1306/all && { for f in 20261006.0/windows 20261006.1/windows 20261007.0/windows 20261007.1/windows 20261008.0/windows 20261008.1/windows; do if test -f "$f"; then LC_ALL=C awk -F'[][]' '/"placement":\[/ { c=split($2,x,",");if(c!=5 || x[3]!~/^[0-9]+$/ || x[5]!~/^[01]$/){bad++;next} w++;a+=x[3]; b[x[5]]+=4096*int((5845*x[3]+4095)/4096)} END {printf "%s w=%d a=%d disk0=%.0f disk1=%.0f other=%d\n",FILENAME,w,a,b[0],b[1],bad}' "$f"; fi; done; for f in 20261006.0/exit 20261006.1/exit 20261006.2/exit 20261007.0/exit 20261007.1/exit 20261007.2/exit 20261008.0/exit 20261008.1/exit 20261008.2/exit complete; do if test -f "$f"; then ls -l "$f";fi; done; };
df -B1 --output=source,avail,target /home /mnt/renegade
date -Is
