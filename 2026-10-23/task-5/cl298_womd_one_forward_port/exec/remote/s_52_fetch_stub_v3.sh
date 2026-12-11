N=/home/thsxw/cl131/cl298_womd_port; S=$N/v3stub
cd $S
date -Ins 1>&2
echo "=== listing (all files, size)" 1>&2
find . -type f -printf '%s\t%P\n' | sort -k2 1>&2
echo "=== sha256 (all files)" 1>&2
find . -type f -printf '%P\n' | sort | xargs sha256sum 1>&2
echo "=== dirs" 1>&2
echo "files=$(find . -type f | wc -l) bytes=$(du -sb . | cut -f1)" 1>&2
L=$(find . -type f ! -name '*.csv' -printf '%P\n' | sort)
tar -czf - $L | base64 -w0
echo
