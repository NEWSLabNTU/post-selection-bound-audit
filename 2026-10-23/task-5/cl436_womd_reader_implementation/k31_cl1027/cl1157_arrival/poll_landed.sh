nvidia-smi --query-gpu=index --format=csv,noheader
set -eu
date -Is
f=/home/thsxw/womd_recv_v1/densetnt/LANDED_CL1156.json
if test -L "$f"; then echo MARKER_SYMLINK; exit 2; fi
if ! test -f "$f"; then echo WAITING_FOR_LANDED; exit 0; fi
test "$(realpath -e "$f")" = "$f"
echo LANDED_PRESENT
nice -n 19 sha256sum "$f"
nice -n 19 head -c 8000 "$f"
echo
