O=/home/thsxw/cl436_womd_reader/harness_29
echo "== gate states of stored stand-in cohorts (harness_29)"
for c in base release_granted item11_large two_pass_no_ref one_pass zero_pass; do
  f=$O/$c/run/joint/THRESHOLDS.json
  echo "$c $(tr -d '\n ' < $f | grep -o '"gates":{[^}]*}')"
  for s in 20261006 20261007 20261008; do
    a=$O/$c/run/seed/$s/SEED_AGGREGATES.json
    echo "   $s empty_pool $(tr -d '\n ' < $a | grep -o '"empty_pool":[0-9]*' | sort -u | tr '\n' ' ')"
  done
done
echo "== run roots and completed joints in harness_29"
cd $O && find . -path '*/run/STATUS.json' | sed 's#/run/STATUS.json##' | sort | while read -r d; do
  j=no; test -f "$d/joint/DONE" && j=yes
  echo "$d joint_done=$j"
done
