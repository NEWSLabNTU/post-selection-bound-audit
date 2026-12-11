date -Ins
ulimit -n; cat /proc/sys/fs/mount-max; cat /proc/sys/user/max_mnt_namespaces
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
$PY -I -B - <<'PY'
import json, os, subprocess, threading
idx='/mnt/evo/thsxw/womd_eval/formal_v1/cache/WINDOWS.jsonl'
rows=[json.loads(l) for l in open(idx) if l.strip()]
paths=[]
for r in rows:
    paths += ['/mnt/evo/thsxw/womd_eval/formal_v1/cache/'+r['meta_file'], '/mnt/evo/thsxw/womd_eval/formal_v1/cache/'+r['npz_file']]
base=['--unshare-all','--die-with-parent','--ro-bind','/usr','/usr','--symlink','usr/lib','/lib','--symlink','usr/lib64','/lib64','--symlink','usr/bin','/bin','--proc','/proc','--dev','/dev']
for n in (1000, 2000, 4000, 8000, 11716):
    a=list(base)
    for p in paths[:n]: a += ['--ro-bind', p, p]
    r,w=os.pipe(); blob=b'\0'.join(x.encode() for x in a)+b'\0'
    def wr():
        mv=memoryview(blob)
        while len(mv):
            k=os.write(w,mv); mv=mv[k:]
        os.close(w)
    t=threading.Thread(target=wr); t.start()
    p=subprocess.run(['bwrap','--args',str(r),'/bin/true'],pass_fds=(r,),capture_output=True); os.close(r); t.join()
    print(n, p.returncode, p.stderr.decode()[:200])
PY
date -Ins
