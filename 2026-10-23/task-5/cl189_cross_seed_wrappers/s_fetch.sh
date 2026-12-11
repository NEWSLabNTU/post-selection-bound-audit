N=/home/thsxw/cl131/cl189_wrappers
cd $N && find real REAL_TESTS.json tests.log stage.rc real.time real.stdout real.stderr run.sh -type f | sort | xargs sha256sum 1>&2
tar -cf - real REAL_TESTS.json tests.log stage.rc real.time real.stdout real.stderr run.sh | base64 -w0
