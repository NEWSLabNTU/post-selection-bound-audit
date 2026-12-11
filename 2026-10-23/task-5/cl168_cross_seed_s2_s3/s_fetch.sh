N=/home/thsxw/cl131/cl168_cross_seed
cd $N && sha256sum out/* tests.log stage.rc run.time run.stderr run.stdout run.sh deploy_cl168.tar 1>&2
tar -cf - out tests.log stage.rc run.time run.stderr run.stdout run.sh | base64 -w0
