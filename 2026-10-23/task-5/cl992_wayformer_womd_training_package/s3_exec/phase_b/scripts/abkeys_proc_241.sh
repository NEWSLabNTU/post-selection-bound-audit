set -u
# CL992-S3 phase B step 7 inputs: read-only progress of the AutoBot key reader (ab_keys_241.py, python -I -B -) on 241,
# by /proc only (owner 2026-12-07 22:47: status by /proc).  Writes nothing, signals nothing.
export LC_ALL=C
echo "CLOCK $(date '+%F %T %z')"
for p in $(pgrep -u "$(id -u)" -f 'env_stage0_py39_plan2/bin/python -I -B - /mnt/evo/thsxw/womd_train/cl992_s3/code'); do
  echo "== pid $p"
  grep -E '^(State|VmRSS):' /proc/$p/status | tr -s ' \t' ' '
  echo "etimes=$(ps -o etimes= -p $p) cputime=$(ps -o time= -p $p) wchan=$(cat /proc/$p/wchan)"
  grep -E '^(rchar|read_bytes|syscr):' /proc/$p/io | tr '\n' ' '; echo
  ls -l /proc/$p/fd | grep -c 'cache_v2' | sed 's/^/open_cache_files=/'
  ls -l /proc/$p/fd | grep 'cache_v2' | sed 's/.*-> //' | head -n 3
done
echo "== 00008 root"; stat -c '%n %s' /mnt/evo/thsxw/womd_train/cache_v2/training-00008/0.h5
echo "== load"; cat /proc/loadavg
echo "CLOCK_END $(date '+%F %T %z')"
