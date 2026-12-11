S=/home/thsxw/cl131/cl298_womd_port/v2stub
cd $S
L=$(find . -type f ! -path './refs/pass/*' ! -path './refs/identfail/*' ! -path './refs/cmpfail/*' ! -name 'PER_WINDOW*' ! -name 'PARAMS*' -printf '%P\n' | sort)
sha256sum $L 1>&2
tar -czf - $L | base64 -w0
echo
find . -type f \( -name 'PER_WINDOW*' -o -name 'PARAMS*' \) -printf '%s\t%P\n' 1>&2
