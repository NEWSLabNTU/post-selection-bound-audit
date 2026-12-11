nvidia-smi --query-gpu=index,uuid --format=csv,noheader
date +%Y-%m-%dT%H:%M:%S%:z
echo "== MTR source paths named in the 06 formal config"
grep -o '"[^"]*\(src\|source\|unitraj\)[^"]*"' /tmp3/thsxw_mtr_formal/control/cl829-mtr-nuplan-s20261006/MTR_NUPLAN_S20261006_NAS_A0002.json | sort -u | head -20
echo "== MTR model source digests on 142 (candidate trees)"
for d in $(find /home/thsxw/cl464 /tmp3/thsxw_cl722_mtr_trial_20261128 /tmp3/thsxw_mtr_formal -maxdepth 6 -type d -path '*unitraj/models/mtr' 2>/dev/null | head -6); do
  echo "TREE $d"
  find "$d" -maxdepth 1 -name '*.py' | sort | xargs -r sha256sum | sed "s#$d/##"
done
echo PROBE_142_SRC_DONE
