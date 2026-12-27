set -uC
umask 077
ulimit -c 0
cd /c/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/i6/h/MT_CL1330_08B || exit 5
# Standard input stays on the terminal: tmux ends a session whose program has left the terminal completely.
exec >receipt 2>errors
trap 'rc=$?; trap - EXIT; printf "%s\n" "$rc" >EXIT; exit "$rc"' EXIT
date -Is
sha256sum --quiet -c checksums || exit 4
env -i HOME=/c/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/i6/h PATH=/usr/bin:/bin LC_ALL=C.UTF-8 PYTHONNOUSERSITE=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1 CUDA_VISIBLE_DEVICES= /usr/bin/nice -n 19 /c/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/i6/bin/ionice -c 3 /c/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/i6/vt/thsxw_mtr_womd07_139_20261210/runtime/bin/python -IB "$PWD/entry08.py" b6e28aec07c67bb79273ef5ac19f4f2bd75f7de2a4871021720556407463e209 caf22744114360067192ef53c836eadc1ac9562be6e12179d8fc92f420231376 </dev/null
