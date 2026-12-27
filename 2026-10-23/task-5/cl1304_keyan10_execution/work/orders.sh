date -Is
cd /mnt/disk1/thsxw/cl1180_ndpnet_n1zero243 || exit 1
ls done |cut -c1-11 |sort |uniq -c
for f in job_N1.log job_N2_06.log; do
echo "$f"
grep -nE ' JOB_START | JOB_END | SEED_DONE ' "$f" |cut -c1-230
done
date -Is
