nvidia-smi --query-gpu=uuid,memory.free --format=csv,noheader,nounits
set -eu
date -Is
cd /mnt/disk1/thsxw/cl1134_wf_xhost
test "$(pwd -P)" = /mnt/disk1/thsxw/cl1134_wf_xhost
if test -d comparison60 && test ! -L comparison60; then
 echo "comparison60 present"
 for s in 20261006 20261007 20261008; do
  n=0
  for i in {0..30}; do if test -f "comparison60/A_${s}_${i}.npz.sha"; then n=$((n+1)); fi; done
  echo "$s A saved $n / 31"
  for phase in A B; do
   if test -s "comparison60/${phase}_${s}.json"; then echo "$phase $s statistics present"; fi
  done
 done
else echo "comparison60 not observed"; fi
date -Is
