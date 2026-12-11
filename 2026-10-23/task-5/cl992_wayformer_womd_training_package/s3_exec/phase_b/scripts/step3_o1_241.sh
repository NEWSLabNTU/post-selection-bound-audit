set -u
# CL992-S3 phase B step 3, first 241 wrapper call (review 033e4d7f O1; plan r3 order item 4). Read-only: writes nothing.
# O1: df -B1 and the mount source of /mnt/evo/thsxw/womd_train/cl992_s3.  Also the P2m manifest's digest and line count
# (prep record 04: 7c0bddd1..., 48,879 files) and the top-level entry count of converted_v2, which the relay reads.
export LC_ALL=C
B=/mnt/evo/thsxw/womd_train
echo "CLOCK $(date '+%F %T %z') epoch $(date +%s.%N)"
echo "== O1 df -B1 $B/cl992_s3"; df -B1 "$B/cl992_s3"
echo "== O1 mount source"; findmnt -n -o SOURCE,TARGET,FSTYPE,OPTIONS --target "$B/cl992_s3"; df --output=source,fstype,target "$B/cl992_s3"
echo "== df -B1 $B/converted_v2"; df -B1 "$B/converted_v2"
echo "== free -b"; free -b
echo "== loadavg"; cat /proc/loadavg
echo "== P2m manifest"; sha256sum "$B/cl992_s3/manifests/converted_v2.sha256"; echo "lines $(wc -l < "$B/cl992_s3/manifests/converted_v2.sha256")"
echo "== converted_v2 top-level entries $(ls -A "$B/converted_v2" | wc -l)"
echo "CLOCK_END $(date '+%F %T %z')"
