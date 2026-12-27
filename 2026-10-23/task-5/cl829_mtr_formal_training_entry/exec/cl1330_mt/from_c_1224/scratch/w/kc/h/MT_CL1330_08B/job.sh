set -uC
umask 077
ulimit -c 0
cd /c/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/kc/h/MT_CL1330_08B || exit 5
exec </dev/null >receipt 2>errors
trap 'rc=$?; trap - EXIT; printf "%s\n" "$rc" >EXIT; exit "$rc"' EXIT
date -Is
sha256sum --quiet -c checksums || exit 4
env -i HOME=/c/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/kc/h PATH=/usr/bin:/bin LC_ALL=C.UTF-8 PYTHONNOUSERSITE=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1 CUDA_VISIBLE_DEVICES= /usr/bin/nice -n 19 /c/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/kc/bin/ionice -c 3 /c/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/kc/vt/thsxw_mtr_womd07_139_20261210/runtime/bin/python -IB "$PWD/entry08.py" 149e3c349c7110eb3bc4dc80ce7acf3d839bc7ca0b7d78ded356eb77dcd3b683 d9fddf7de4fe443ce061b17bada2a186c895959687c22ae010f0aeb3c07f192b
