N=/home/thsxw/cl131/formal_s20261008/cl167/scoring
cd $N && sha256sum out/windows.csv out/SUMMARY.json scoring.time scoring.rc run.sh scoring.stderr 1>&2
tar -cf - out/windows.csv out/SUMMARY.json scoring.time scoring.rc run.sh scoring.stderr | base64 -w0
echo
