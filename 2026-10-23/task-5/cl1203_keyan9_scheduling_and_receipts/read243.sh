set -eu
date -Is
cd /mnt/disk1/thsxw/cl1180_ndpnet_n1zero243
if [ -e switch_n2_06 ]; then echo EXISTS; else echo ABSENT; fi
sha256sum SUMS
tail -n 6 job_N1.log | cut -c1-260
ls done | grep -c 'N1_20261006'
tmux ls
df -h /mnt/disk1
