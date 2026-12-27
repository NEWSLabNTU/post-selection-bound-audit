set -eu
J=/mnt/disk1/thsxw/cl1180_ndpnet_n1zero243
cd "$J"
date -Is
PY=/mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203/venv/bin/python
sha256sum SUMS switch_n2_06/SUMS
sha256sum -c --quiet SUMS
(cd switch_n2_06 && sha256sum -c --quiet SUMS)
cat SUMS switch_n2_06/SUMS
"$PY" -B "$J/code/runner.py" "$J/switch_n2_06/config_N2_06.json" check
tail -2 job_N1.log|cut -c1-160
f=$(ls -t runs/N1_20261006_*/timing.jsonl|head -1)
stat -c '%n %y %s' "$f"
grep -c window_setup "$f" || :
test ! -e parallel06_01
date -Is
