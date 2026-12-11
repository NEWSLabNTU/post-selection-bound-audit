W=/home/thsxw/cl131/formal_s20261008/cl167; R=$W/desc; n=0
while ps -p $(cat $R/run.pid) > /dev/null && [ $n -lt 160 ]; do sleep 15; n=$((n+1)); done
date -Iseconds 1>&2
cat $R/stage.rc 1>&2; grep -E "Elapsed|Maximum resident|Exit status" $R/run.time 1>&2; tail -2 $R/run.stderr 1>&2
cd $W && sha256sum desc/out/* desc/PREFLIGHT.json desc/run.time desc/run.stderr desc/run.stdout desc/stage.rc desc/run.sh desc/preflight.stderr tests.log stage.rc t2.json t2.stderr t1_compare.json t1_compare.py t1/run.time run.sh unlock_scoring.json 1>&2
tar -cf - desc/out desc/PREFLIGHT.json desc/run.time desc/run.stderr desc/run.stdout desc/stage.rc desc/run.sh desc/preflight.stderr tests.log stage.rc t2.json t2.stderr t1_compare.json t1_compare.py t1/run.time run.sh unlock_scoring.json | base64 -w0
echo
