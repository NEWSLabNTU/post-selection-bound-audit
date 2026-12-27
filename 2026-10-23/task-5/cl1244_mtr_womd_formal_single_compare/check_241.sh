set -eu
date -Is
df -T /home/thsxw /home/thsxw/mtr_formal_241/throughput06_20261206/production_s06_joined_20261212/certificate
test ! -e /home/thsxw/cl1244_mtr_pair_v1
OPENBLAS_NUM_THREADS=1 /usr/bin/python3 -IB - <<'PY'
from pathlib import Path as P
import sys,hashlib,shutil,subprocess,os,sysconfig
import numpy as np
from concurrent.futures import ThreadPoolExecutor
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
print("ENV",sys.version.split()[0],np.__version__)
files={P(sys.executable),P('/usr/bin/tmux'),P('/bin/bash'),P('/usr/bin/nice'),P('/usr/bin/sha256sum')}
for m in list(sys.modules.values()):
    p=getattr(m,'__file__',None)
    if p and P(p).is_file() and p.endswith(('.so','.py')):files.add(P(p))
for p in sorted(files):print(sha(p),'',p)

PY
