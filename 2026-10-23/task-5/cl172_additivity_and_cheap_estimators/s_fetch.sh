N=/home/thsxw/cl131/cl172_additivity/run
cd $N
cat stage.rc 1>&2
ls -la s2_r1 s3_r1 1>&2
F=$(ls stage.rc run.sh tests.log s2_r1.sha256 s2_r2.sha256 s3_r1.sha256 s3_r2.sha256 s2_r1.time s2_r2.time s3_r1.time s3_r2.time s2_r1.stderr s2_r2.stderr s3_r1.stderr s3_r2.stderr s2_r1/* s3_r1/*)
sha256sum $F 1>&2
tar --sort=name --mtime='2026-11-14 00:00:00' --owner=0 --group=0 --numeric-owner -cf - $F | gzip -n -9 | base64 -w 0
echo
