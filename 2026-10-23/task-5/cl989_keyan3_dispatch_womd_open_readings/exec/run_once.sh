set -eu
umask 077
cd /home/thsxw/cl436_womd_reader/post_read_a05_cl986
mkdir formal
cd formal
cp ../r3/post_read.py ../r3/FORMAL_CONFIG.json .
echo '3dc9ca80e1e63decd5787132eb4d2a35f93c8fceffb9fcd50006f3ee0caa6bf7  post_read.py' | sha256sum -c - >&2
echo '1eca6e2d8678da943eb76a801c85d4291fc2e419567f540f05cb1fb78b8bc8e1  FORMAL_CONFIG.json' | sha256sum -c - >&2
export OPENBLAS_NUM_THREADS=2 OMP_NUM_THREADS=2 MKL_NUM_THREADS=2 CUDA_VISIBLE_DEVICES= PYTHONDONTWRITEBYTECODE=1
exec nice -n 19 ionice -c2 -n7 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B post_read.py FORMAL_CONFIG.json --root /home/thsxw/cl436_womd_reader/formal_dev35_evo20/run-root
