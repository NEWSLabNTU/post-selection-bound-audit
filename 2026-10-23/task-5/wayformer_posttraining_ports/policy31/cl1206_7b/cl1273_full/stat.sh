set -euo pipefail
umask 077
ulimit -c 0
exec env -i PATH=/usr/bin:/bin LANG=C.UTF-8 CUDA_VISIBLE_DEVICES= /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -IBS -c 'import os,socket,stat,sys,time
if socket.gethostname()!='"'"'newslab-server-241'"'"':raise ValueError('"'"'host'"'"')
s=os.stat(sys.argv[1],follow_symlinks=False)
if not stat.S_ISREG(s.st_mode):raise ValueError('"'"'type'"'"')
print('"'"'stat'"'"',time.time_ns(),sys.argv[1],s.st_size,s.st_mtime_ns,s.st_ino,flush=True)' /mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl447_wayformer/real/h5/dev-v1-wayformer-full/0.h5
