N=/home/thsxw/cl131/cl169_posthoc_s3
cd $N
cat stage.rc 1>&2
ls -la store 1>&2
F=$(find . -type f ! -name '*.npz' ! -path './tmp/*' ! -name 'deploy_cl169.tar' ! -name '*.pyc' | sort)
sha256sum $F 1>&2
tar --sort=name --mtime='2026-11-14 00:00:00' --owner=0 --group=0 --numeric-owner -cf - $F | base64 -w 0
echo
