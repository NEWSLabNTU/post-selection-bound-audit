# 243, READ-ONLY, research 11: what my own reading processes are doing
D=/mnt/disk1/thsxw/k11_ndp_tables2_20261220
date -Is; uptime; free -g | sed -n 2p; cat $D/ledger_20261008.log | tail -3
ps -u thsxw -o pid,stat,etimes,time,pcpu,rss,args --sort=pid | grep -E 'tables5|k11_tables' | grep -v grep | cut -c1-170
P=$(pgrep -u thsxw -f 'tables5.py ledger' | tail -8)
a=$(for p in $P; do grep -h read_bytes /proc/$p/io; done 2>/dev/null | awk '{s+=$2} END {print s}'); sleep 8; b=$(for p in $P; do grep -h read_bytes /proc/$p/io; done 2>/dev/null | awk '{s+=$2} END {print s}')
echo "read MiB total $((b/1048576)) rate MiB/s $(((b-a)/8388608))"
date -Is
