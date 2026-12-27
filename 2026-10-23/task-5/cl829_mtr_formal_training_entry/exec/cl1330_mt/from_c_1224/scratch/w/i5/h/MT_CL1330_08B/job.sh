set -uC
umask 077
ulimit -c 0
cd /c/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/i5/h/MT_CL1330_08B || exit 5
# Standard input stays on the terminal: tmux ends a session whose program has left the terminal completely.
exec >receipt 2>errors
trap 'rc=$?; trap - EXIT; printf "%s\n" "$rc" >EXIT; exit "$rc"' EXIT
date -Is
sha256sum --quiet -c checksums || exit 4
env -i HOME=/c/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/i5/h PATH=/usr/bin:/bin LC_ALL=C.UTF-8 PYTHONNOUSERSITE=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1 CUDA_VISIBLE_DEVICES= /usr/bin/nice -n 19 /c/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/i5/bin/ionice -c 3 /c/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/i5/vt/thsxw_mtr_womd07_139_20261210/runtime/bin/python -IB "$PWD/entry08.py" eaa821642a22c6715820215043fd8c37e64fb6132c6cf366f44ff320e9bc330b 19f53ac5bcc5608fe797ae4233f2f64eec4ed5af32c46ce93971f2e8aaf4b310 </dev/null
