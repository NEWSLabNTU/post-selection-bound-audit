# On the PC: the six test programs of CL1123, CL1124, CL1132 and CL1133 side by side, each in a new folder below $1 (must not exist).
# Output of each with its exit code into its task's records folder under the tag $2. Deletes nothing.
set -u; W=${1:?new work folder}; TAG=${2:?tag}; E=$(cd "$(dirname "$0")/.." && pwd)
[ -e "$W" ] && { echo "exists: $W"; exit 3; }; mkdir -p "$W"; cd "$E" || exit 3
one() { o=$2/records/$3_$TAG.txt; [ -e "$o" ] && { echo "exists: $o"; return; }; { echo "START $(date -Iseconds)"; sha256sum "$1" cl1123_zero/*.py cl1124_order/*.py cl1132_ordercert/*.py | sort -u -k2; python -B "$1" "$W/$3" 2>&1; echo "RC $? $(date -Iseconds)"; } > "$o"; }
one cl1123_zero/test_zero_pc.py cl1123_zero TEST_ZERO_PC & one cl1124_order/test_order_pc.py cl1124_order TEST_ORDER_PC & one cl1123_zero/test_queue_pc.py cl1123_zero TEST_QUEUE_PC &
one cl1132_ordercert/test_ordercert_pc.py cl1132_ordercert TEST_ORDERCERT_PC & one cl1132_ordercert/test_host_check_pc.py cl1132_ordercert TEST_HOST_CHECK_PC &
one cl1132_ordercert/test_transfer_pc.py cl1132_ordercert TEST_TRANSFER_PC &
wait; for f in cl1123_zero cl1124_order cl1132_ordercert; do grep -HE "^TEST_|^CASE FAIL|Traceback|^RC " $f/records/TEST_*_$TAG.txt; done | cut -c1-420
