N=/home/thsxw/cl131/cl176_cross_seed/run
for i in $(seq 1 60); do grep -q "^all_done=1$" $N/stage.rc 2>/dev/null && break; sleep 10; done
cd $N
cat stage.rc 1>&2
cat r1.stderr r2.stderr 1>&2
grep -h "Elapsed\|Maximum resident" r1.time r2.time 1>&2
F=$(ls stage.rc run.sh r1.sha256 r2.sha256 r1.time r2.time r1.stderr r2.stderr r1/*)
sha256sum $F 1>&2
tar --sort=name --mtime='2026-11-14 00:00:00' --owner=0 --group=0 --numeric-owner -cf - $F | gzip -n -9 | base64 -w 0
echo
