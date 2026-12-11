N=/home/thsxw/cl131/cl160_uncertainty
cd $N && sha256sum out/* tests.log stage.rc run.time run.stderr run.stdout run.sh 1>&2
tar -cf - out tests.log stage.rc run.time run.stderr run.stdout run.sh | base64 -w0
