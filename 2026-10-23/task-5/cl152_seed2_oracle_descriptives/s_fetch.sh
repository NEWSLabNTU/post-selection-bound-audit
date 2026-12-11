N=/home/thsxw/cl131/cl152_desc
cd $N && sha256sum out/* PREFLIGHT.json tests.log stage.rc run.time run.stderr run.stdout run.sh preflight.stderr unlock_scoring.json 1>&2
tar -cf - out PREFLIGHT.json tests.log stage.rc run.time run.stderr run.stdout run.sh preflight.stderr unlock_scoring.json | base64 -w0
