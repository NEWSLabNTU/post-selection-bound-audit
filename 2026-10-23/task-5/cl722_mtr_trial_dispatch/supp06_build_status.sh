set -euo pipefail
nvidia-smi -L
date -Ins
case $(hostname) in
    *241*) root=/home/thsxw/cl722_supp06_20261129 ;;
    *243*) root=/mnt/disk1/thsxw/cl722_supp06_20261129 ;;
    *) exit 20 ;;
esac
cd "$root"
printf 'SUPP06_RUNNER_PID '; cat build.pid
launcher=$(cat build.pid)
ps -p "$launcher" --ppid "$launcher" -o pid=,ppid=,ni=,stat=,etime=,args= || true
printf 'SUPP06_BUILD_TAIL\n'
tail -n 14 build.log
printf 'SUPP06_DONE_COUNT '
find products -mindepth 2 -maxdepth 2 -name complete.json -type f -printf '%f\n' | wc -l
df -B1 --output=source,avail,target .
date -Ins
