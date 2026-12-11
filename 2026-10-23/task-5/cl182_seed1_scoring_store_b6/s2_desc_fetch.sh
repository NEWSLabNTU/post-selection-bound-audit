W=/home/thsxw/cl131/formal_s20261006/cl182; R=$W/desc
date -Iseconds 1>&2
cat $R/stage.rc 1>&2; grep -E "Elapsed|Maximum resident|Exit status" $R/run.time 1>&2; tail -2 $R/run.stderr 1>&2
cd $W && ls desc 1>&2 && sha256sum desc/out/* desc/PREFLIGHT.json desc/run.time desc/run.stderr desc/run.stdout desc/stage.rc desc/run.sh desc/preflight.stderr tests.log stage.rc run.sh unlock_scoring.json 1>&2
tar -cf - desc/out desc/PREFLIGHT.json desc/run.time desc/run.stderr desc/run.stdout desc/stage.rc desc/run.sh desc/preflight.stderr tests.log stage.rc run.sh unlock_scoring.json | base64 -w0
echo
