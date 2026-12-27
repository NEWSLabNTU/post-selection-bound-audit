cd /home/thsxw/cl131/cl1005_multiobj/real
sha256sum out/* run.time run.rc started done >&2
grep -c . run.stderr >&2
tar -cf - out/SUMMARY.json out/RUN_CHECKS.json out/PER_WINDOW_s20261006.csv out/PER_WINDOW_s20261007.csv out/PER_WINDOW_s20261008.csv run.time run.rc started done | base64 -w0
echo
