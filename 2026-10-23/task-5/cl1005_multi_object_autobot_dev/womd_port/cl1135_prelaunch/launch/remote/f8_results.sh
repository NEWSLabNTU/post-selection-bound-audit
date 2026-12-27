K=/home/thsxw/cl131/cl1005_multiobj/womd/formal/root
for f in RESULTS_MAIN.json RESULTS_DESCRIPTIVE.json run/DONE.json; do echo "FILE $f $(sha256sum $K/$f | cut -c1-64) $(base64 -w0 $K/$f)"; done
ps -u thsxw -o pid,args | grep -E "wmo_(label|child)" | grep -v grep; echo "own processes listed above, if any"
