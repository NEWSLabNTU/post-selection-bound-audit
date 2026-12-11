N=/home/thsxw/cl131/cl158_posthoc2
cd $N && sha256sum out/* tests.log stage.rc run.time run.stderr run.stdout run.sh unlock_scoring.json 1>&2
tar -cf - out tests.log stage.rc run.time run.stderr run.stdout run.sh unlock_scoring.json | base64 -w0
