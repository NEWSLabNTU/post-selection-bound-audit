set -u
date -Is
for d in /home/thsxw/{dense_subset118,ndp_n1zero118,dense_main118,dense_n2zero118}_20261214; do
 echo "$d"; if [ -e "$d" ]; then tail -n 3 "$d"/job.log | cut -c1-190; else echo ABSENT; fi
done
tmux ls
df -h / /mnt/renegade
