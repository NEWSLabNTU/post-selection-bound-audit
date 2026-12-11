# CL436 supplement 12, read-only: the S1 files that test 2 wrote on dev32 for its small boundary ledgers.
set -u
R=/home/thsxw/cl436_womd_reader
cd $R || exit 3
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
LIST="$(find t32/boundary -type f -name 'PROJECTION_SIGN*.json' | LC_ALL=C sort)"
test -n "$LIST" || exit 4
echo "== count $(echo "$LIST" | wc -l)"
echo "== FILE_SHA_BEGIN"
sha256sum $LIST || exit 4
echo "== FILE_SHA_END"
echo "== B64_BEGIN"
tar -cf - $LIST | gzip -n | base64 -w0
echo
echo "== B64_END"
