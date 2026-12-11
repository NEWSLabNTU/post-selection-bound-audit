# CL555: hash rate on 142, v2b (v2 left unrun: its pipe status was read after another command), v2 of the hash section of checks/s18_measure_142_v1.sh (reason: checks/s18_measure_hash_v2.reason.txt).
# Read-only: reads 1 GiB of one finished lzf file at nice 19 / ionice idle and hashes it; writes nothing.
F=/tmp3/thsxw_wf/repack/lzf/train-s02-batch-0001-wayformer-full-a2/0.h5
echo "FILE $(stat -c %s "$F") $F"
s=$(date +%s.%N); nice -n 19 ionice -c2 -n7 dd if="$F" bs=16M count=64 status=none | nice -n 19 sha256sum > /dev/null; rc="${PIPESTATUS[*]}"; e=$(date +%s.%N)
echo "HASH_1GIB start=$s end=$e pipe_rc=$rc"
echo END_HASH
