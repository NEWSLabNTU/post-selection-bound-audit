W=/home/thsxw/cl131/cl178_b6
cd $W && sha256sum s2/run1/SUMMARY.json s3/run1/SUMMARY.json s2/PREFLIGHT.json s3/PREFLIGHT.json s2/stage.rc s3/stage.rc s2/run.sh s3/run.sh s2/apps_at_start.txt s3/apps_at_start.txt s2/*.time s3/*.time s2/run1/records.csv s3/run1/records.csv unlock_scoring.json cl178_b6.py 1>&2
stat -c '%s %n' s2/run1/records.csv s3/run1/records.csv 1>&2
tar -cf - s2/run1/SUMMARY.json s3/run1/SUMMARY.json s2/PREFLIGHT.json s3/PREFLIGHT.json s2/stage.rc s3/stage.rc s2/run.sh s3/run.sh s2/apps_at_start.txt s3/apps_at_start.txt s2/preflight.time s2/run1.time s2/run2.time s3/preflight.time s3/run1.time s3/run2.time s2/run1.stderr s3/run1.stderr unlock_scoring.json | base64 -w0
echo
