R=/home/thsxw/cl436_womd_reader
for p in $(pgrep -u thsxw -f 'standin.real_preaccess|standin.harness'); do
  echo "pid $p $(tr '\0' ' ' < /proc/$p/cmdline | cut -c1-140)"; grep -E 'rchar|read_bytes' /proc/$p/io; ps -o etime=,pcpu=,rss= -p $p
done
for t in 24 25; do echo "run $t: HRC=$(cat $R/harness_$t.rc 2>/dev/null) PRC=$(cat $R/preaccess_$t.rc 2>/dev/null)"; done
date -Ins
