set -uC
umask 077
ulimit -c 0
cd /home/thsxw/MT_CL1330_08B || exit 5
exec </dev/null >receipt 2>errors
trap 'rc=$?; trap - EXIT; printf "%s\n" "$rc" >EXIT; exit "$rc"' EXIT
date -Is
sha256sum --quiet -c checksums || exit 4
env -i HOME=/home/thsxw PATH=/usr/bin:/bin LC_ALL=C.UTF-8 PYTHONNOUSERSITE=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1 CUDA_VISIBLE_DEVICES= /usr/bin/nice -n 19 /usr/bin/ionice -c 3 /var/tmp/thsxw_mtr_womd07_139_20261210/runtime/bin/python -IB "$PWD/entry08.py" c35637f44e5919f7e8233b2429cf62d12f6a9f3169efedefa21c917fcd8f552c a4095b73c0eb18a112eefad29d92b2d6692806f6a4ee4e256905cff7ed412da9
