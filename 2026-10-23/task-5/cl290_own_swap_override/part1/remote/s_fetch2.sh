cd /home/thsxw/cl131/cl290_ownswap/real
sha256sum out/* run.stderr run.stdout run.time run2.sh started done run.rc >&2
tar -cf - out run.stderr run.stdout run.time run2.sh started done run.rc | gzip -n | base64 -w0
