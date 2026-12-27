# 243, READ-ONLY, research 11: whose processes wait for the disk or the CPU; counts and program names only
date -Is; cat /proc/loadavg
ps -eLo user:16,stat,comm | awk '$2 ~ /^[DR]/ {c[$1" "substr($2,1,1)" "$3]++} END {for (k in c) print c[k], k}' | sort -rn | head -20
ps -eo user:16,etimes,pcpu,comm --sort=-pcpu | head -8
awk '$3=="sda" {print "sda reads", $4, "sectors", $6, "writes", $8, "io ms", $13}' /proc/diskstats; sleep 10; awk '$3=="sda" {print "sda reads", $4, "sectors", $6, "writes", $8, "io ms", $13}' /proc/diskstats
cat /sys/block/sda/queue/rotational /sys/block/sda/queue/scheduler /sys/block/sda/queue/read_ahead_kb
date -Is
