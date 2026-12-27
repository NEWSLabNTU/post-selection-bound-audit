#!/bin/bash
R=/d/Codex/2026-10-23/task-5/cl1332_mtr_nuplan_118/exec/kit08/scratch/real08_release/ts3/killed
F=$1; shift
sed -e "s#PY=/home/thsxw/cl820/cl823/venv/bin/python#PY=\"bash $R/stub.sh\"#; s#/home/thsxw/cl820/cl823/venv/bin/python#bash $R/stub.sh#g; s#/home/thsxw/mtr_eval_118_20261212#$R#g; s#/home/thsxw/labdrive_home/mtr_formal/nuplan#$R/lab#g; s#nice -n 10 ##g; s#^flock .*#true#; s/^\( *\)sleep [0-9]*/\1sleep 1/; s/; sleep [0-9]*;/; sleep 1;/g; s/PAUSE=[0-9]*/PAUSE=1/; s#bash run.sh#bash $R/shim.sh run.sh#; s#/proc/meminfo#$R/meminfo#g" $F > $F.$$.local
exec bash $F.$$.local "$@"
