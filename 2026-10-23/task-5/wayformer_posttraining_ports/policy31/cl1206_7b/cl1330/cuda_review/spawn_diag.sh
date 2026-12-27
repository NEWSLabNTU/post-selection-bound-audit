set -eu
for exe in /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python /usr/bin/python3; do
"$exe" -IBS - <<'DIAG'
import os,sys,socket,hashlib
from pathlib import Path
if socket.gethostname()!='newslab-server-241' or os.getuid()!=1000090:raise ValueError('host')
print(sys.executable,sys.version,Path(sys.executable).resolve(),hashlib.sha256(Path(sys.executable).resolve().read_bytes()).hexdigest())
with socket.socket(socket.AF_UNIX,socket.SOCK_SEQPACKET) as s:
    try:
        pid=os.posix_spawn('/usr/bin/true',['/usr/bin/true'],{'PATH':'/usr/bin:/bin','LANG':'C.UTF-8'},
            file_actions=[(os.POSIX_SPAWN_OPEN,i,'/dev/null',os.O_RDWR,0) for i in (0,1,2)]+[
                    (os.POSIX_SPAWN_DUP2,s.fileno(),61),(os.POSIX_SPAWN_CLOSE,s.fileno())],
            setsid=True,setsigdef=(1,2,3,13,15,17),setsigmask=())
    except NotImplementedError as e:print('unsupported',str(e))
    else:print('wait expected 0 observed',os.waitpid(pid,0)[1])
DIAG
done
