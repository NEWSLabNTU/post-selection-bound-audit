nvidia-smi -L
# CL992-S3 phase B, supplement 02 (3b9f17f6), read-only probe on 142 before the r3 gate check is written.
# Reads: names, types, sizes and modification times under /tmp3/thsxw_wf/cl807 (top level, and depth 1 of the seed-07/08
# gate, shard-test, prep and production roots, with file counts per subfolder); the command line, elapsed time, nice
# value and working directory of processes whose command line names cpu-shard, cpu-merge or cl807.  Opens no file under
# /tmp3/thsxw_wf/cl807; names containing truth/sealed/confirmation/judgement are left out.  Writes nothing.
set -u
export LC_ALL=C
date '+%F %T %z'
B=/tmp3/thsxw_wf/cl807
BAD='truth|sealed|confirmation|judgement'
echo "== top level of $B (name, type, mtime)"
find $B -mindepth 1 -maxdepth 1 -printf '%f\t%y\t%TY-%Tm-%Td %TH:%TM:%TS\n' | grep -v -i -E "$BAD" | sort
for g in s07_gates_r1 s07_shard_test_r1 s07_production_prep_r1 s08_gates_r1 s08_shard_test_r1 s08_production_prep_r1 production_s20261007_r1 production_s20261008_r1; do
  if [ ! -d "$B/$g" ]; then echo "== $g absent"; continue; fi
  echo "== $g depth 1 (name, type, size, mtime)"
  find "$B/$g" -mindepth 1 -maxdepth 1 -printf '%f\t%y\t%s\t%TY-%Tm-%Td %TH:%TM:%TS\n' | grep -v -i -E "$BAD" | sort
  echo "== $g subfolders: file count, newest mtime"
  find "$B/$g" -mindepth 1 -maxdepth 1 -type d | grep -v -i -E "$BAD" | sort | while read -r d; do
    printf '%s\t%s files\t%s\n' "${d##*/}" "$(find "$d" -type f | wc -l)" "$(find "$d" -type f -printf '%TY-%Tm-%Td %TH:%TM:%TS\n' | sort | tail -1)"
  done
done
echo "== processes naming cpu-shard, cpu-merge or cl807 (pid ppid etime ni args), then cwd"
ps -eo pid=,ppid=,etime=,ni=,args= | awk '($0 ~ /cpu-shard|cpu-merge|cl807/) && ($5 !~ /(^|\/)(awk|grep|ps|bash)$/)' | while read -r pid rest; do
  printf '%s %s\n' "$pid" "$rest" | cut -c1-600
  printf '   cwd=%s\n' "$(readlink /proc/$pid/cwd 2>/dev/null)"
done
uptime
grep MemAvailable /proc/meminfo
df -B1 /tmp3
date '+%F %T %z'
