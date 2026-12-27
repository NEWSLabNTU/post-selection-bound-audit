set -uC
umask 077
ulimit -c 0
cd /c/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/ka/h/MT_CL1330_08B || exit 5
exec </dev/null >receipt 2>errors
trap 'rc=$?; trap - EXIT; printf "%s\n" "$rc" >EXIT; exit "$rc"' EXIT
date -Is
sha256sum --quiet -c checksums || exit 4
env -i HOME=/c/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/ka/h PATH=/usr/bin:/bin LC_ALL=C.UTF-8 PYTHONNOUSERSITE=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1 CUDA_VISIBLE_DEVICES= /usr/bin/nice -n 19 /c/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/ka/bin/ionice -c 3 /c/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/ka/vt/thsxw_mtr_womd07_139_20261210/runtime/bin/python -IB "$PWD/entry08.py" 9e2a636ac195c4c1572ecda41ce65b59a317e3928db3e0680c776bb4188a0f90 c0d47e4bba36fa00950c60d276f56e1f9f33c5790ce374a3e0a6ff8121c2a91a
