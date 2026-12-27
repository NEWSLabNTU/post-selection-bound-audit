set -uC
umask 077
ulimit -c 0
cd /c/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/g2/h/MT_CL1330_08B || exit 5
exec </dev/null >receipt 2>errors
trap 'rc=$?; trap - EXIT; printf "%s\n" "$rc" >EXIT; exit "$rc"' EXIT
date -Is
sha256sum --quiet -c checksums || exit 4
env -i HOME=/c/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/g2/h PATH=/usr/bin:/bin LC_ALL=C.UTF-8 PYTHONNOUSERSITE=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1 CUDA_VISIBLE_DEVICES= /usr/bin/nice -n 19 /c/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/g2/bin/ionice -c 3 /c/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/g2/vt/thsxw_mtr_womd07_139_20261210/runtime/bin/python -IB "$PWD/entry08.py" 91d990939c2ffd77228af6962c48bef02f18e7ad2a73ca164425c990d84929a0 186fa71f3a7265cb560b49a7c224475c64d162d0ad5ead6e830ddfda729e042b
