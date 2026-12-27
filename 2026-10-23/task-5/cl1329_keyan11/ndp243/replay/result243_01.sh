# Research 11, read-only: end state and readings of the twelve replays on 243. Prints counts and differences only.
set -u
B=/mnt/disk1/thsxw/k11_ndp_replay_20261219
date -Is
echo '#### chain'; cat $B/chain.log
echo '#### passes'; grep -E 'JOB_START|INPUTS_OK|ORIGINAL_FILES|PASS_RC|CHECK|COMPARE|JOB_END|WAIT|STOP|LIMIT|AGAIN' $B/real.log | cut -c1-900
echo '#### compare.txt'; [ -f $B/real/compare.txt ] && cat $B/real/compare.txt || echo absent
echo '#### digests'; sha256sum $B/chain.log $B/real.log $B/rehearsal.log $B/rehearsal_02.log $B/tests.txt $B/real/spec.json $B/real/compare.json $B/real/compare.txt 2>&1
echo '#### size'; du -sh $B | cut -f1; df -h /mnt/disk1 | tail -1
echo '#### mine still running'; pgrep -u "$(id -u)" -af 'k11_ndp_replay_20261219' | grep -v pgrep | cut -c1-160 || true
echo '#### card'; nvidia-smi --query-gpu=index,memory.used,memory.free,utilization.gpu --format=csv,noheader; nvidia-smi --query-compute-apps=pid,used_memory --format=csv,noheader
date -Is
