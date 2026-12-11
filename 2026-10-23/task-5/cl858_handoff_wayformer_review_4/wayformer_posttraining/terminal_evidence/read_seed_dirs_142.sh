set -eu
cd /tmp3/thsxw_wf/cl788/full02_20261130_r6
date -Is
for seed in 20261007 20261008; do
  if test -d "seed_$seed"; then
    find "seed_$seed" -maxdepth 4 -type f \( -name INDEX.json -o -name COMPLETE.json -o -name access_check.json -o -name final_checkpoint.json \) -print
    echo "seed_$seed directory present"
  else
    echo "seed_$seed directory absent"
  fi
done
