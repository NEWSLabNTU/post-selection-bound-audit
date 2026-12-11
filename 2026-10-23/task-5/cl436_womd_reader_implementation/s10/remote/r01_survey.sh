nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
R=/home/thsxw/cl436_womd_reader
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
date -Ins; uptime; free -g; df -h /home /mnt/evo | cat
echo "== R"; ls $R | tr '\n' ' '; echo
echo "== dev_29 digest list present"; ls -la $R/dev_29 | head -20
echo "== harness_29"; cat $R/harness_29.rc; grep -E "Elapsed|Maximum resident" $R/harness_29.time
ls $R/harness_29 | tr '\n' ' '; echo
du -sh $R/harness_29 $R/harness_29/base $R/harness_29/item11_large 2>/dev/null
echo "== stored base products naming a code path (count of files)"
grep -rlF "/dev_29" $R/harness_29/base/run | wc -l
echo "== stored base products naming the run root (count of files)"
grep -rlF "$R/harness_29/base/run" $R/harness_29/base/run | wc -l
echo "== stored cohort timings"
for c in base two_pass_no_ref item11_large; do
  d=$R/harness_29/$c
  echo "$c config $(stat -c %y $d/config.json) last $(find $d/run -type f -printf '%TT\n' | sort | tail -1)"
done
echo "== interpreter"
$PY -I -B -c 'import sys, numpy; print(sys.version.split()[0], numpy.__version__, sys.prefix, numpy.__file__)'
