nvidia-smi --query-gpu=index,memory.free --format=csv,noheader
# read-only: read rates of my own gate processes over 20 s
date -Is
snap() { for p in $(pgrep -u thsxw -f 'gate_evidence_mtr.py|index_mtr_ledger'); do echo "$p $(awk '/rchar/{print $2}' /proc/$p/io 2>/dev/null) $(tr '\0' ' ' < /proc/$p/cmdline | cut -d' ' -f3-5)"; done; }
snap > /dev/shm/thsxw_rates_a.txt
sleep 20
snap > /dev/shm/thsxw_rates_b.txt
paste -d' ' /dev/shm/thsxw_rates_a.txt /dev/shm/thsxw_rates_b.txt | awk '{split($3,n,"/"); g=$3" "$4; if ($4!="") {tot[g]+=$2; r[g]+=($7-$2)/20/1e6; c[g]++}} END {for (g in r) printf "%s procs %d read_so_far %.1f GB rate %.1f MB/s\n", g, c[g], tot[g]/1e9, r[g]}'
head -3 /dev/shm/thsxw_rates_b.txt
date -Is
