#!/usr/bin/env python3
"""CL447 supplement 14: emit the remote install script (archive as hex, SHA from the file).  argv: <archive> <out .sh>"""
import hashlib
import sys
b = open(sys.argv[1], 'rb').read()
s = '''# CL447 supplement 14: install the frozen archive into this task's new directory on 241 (refuses existing paths)
set -u -C
nvidia-smi
T=/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl447_wayformer
date -Iseconds
test -e $T && { echo "STOP exists: $T"; exit 4; }
mkdir $T || exit 4
python3 -c "import sys,binascii; sys.stdout.buffer.write(binascii.unhexlify(sys.stdin.read().strip()))" > $T/deploy_s14.tar.gz <<'HEXEOF'
%s
HEXEOF
echo "%s  $T/deploy_s14.tar.gz" | sha256sum -c || { echo STOP archive; exit 3; }
tar -C $T --no-same-owner --keep-old-files -xzf $T/deploy_s14.tar.gz || { echo STOP extract; exit 3; }
mkdir $T/records $T/real/h5
(cd $T/code && sha256sum -c FROZEN) || { echo STOP frozen; exit 3; }
(cd /home/thsxw/cl133/src && sha256sum -c --quiet $T/code/cl133_src.sha256) || { echo STOP sources; exit 3; }
echo "SOURCES_OK n=$(wc -l < $T/code/cl133_src.sha256)"
cd /
CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -I -B $T/code/host_info_v1.py $T/records/host.json || { echo STOP host; exit 3; }
echo INSTALLED
date -Iseconds
''' % (b.hex(), hashlib.sha256(b).hexdigest())
open(sys.argv[2], 'x', newline='\n').write(s)
