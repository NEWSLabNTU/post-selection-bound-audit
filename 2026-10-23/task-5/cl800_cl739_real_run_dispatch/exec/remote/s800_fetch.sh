nvidia-smi --query-gpu=index,memory.used --format=csv,noheader 1>&2
# CL800 step 5 fetch (dispatch r2 section 3 step 5): read-only.  Every file under real_v13/ outside code/, except *.npy
# arrays and the package tar.  stdout = base64 of a gzip tar of those files (nothing else on stdout); stderr = the
# SHA-256 list computed here (lines "SHA <hash>  <path>") and counts.  Writes nothing on 241.
set -u
D=/home/thsxw/cl131/planted_signal_cl739/real_v13
cd $D
LIST=$(find . -path ./code -prune -o -type f ! -name '*.npy' ! -name '*.tar' -print | sed 's|^\./||' | LC_ALL=C sort)
echo "FILES $(echo "$LIST" | wc -l)" 1>&2
echo "$LIST" | tr '\n' '\0' | xargs -0 sha256sum | sed 's/^/SHA /' 1>&2
echo "$LIST" | tr '\n' '\0' | tar --null -T - -czf - | base64 -w 76
echo "=== end" 1>&2
