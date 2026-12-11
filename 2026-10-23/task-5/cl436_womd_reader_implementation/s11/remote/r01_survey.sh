nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
date -Ins; uptime; free -g
echo "== file systems"
df -hT -x tmpfs -x devtmpfs -x squashfs | cat
echo "== own directories on the data disks"
for d in /home/thsxw /mnt/evo/thsxw /mnt/disk1/thsxw; do test -d $d && echo "present $d $(stat -c '%U' $d) writable=$(test -w $d && echo yes || echo no)" || echo "absent $d"; done
echo "== names to be created"
R=/home/thsxw/cl436_womd_reader
for p in tests_s11 t11 t11.log; do test -e $R/$p && echo "exists $p" || echo "free $p"; done
echo "== training side, top level only"
ls /mnt/evo/thsxw/womd_train
echo "== ledger metadata of the formal label-free ledgers (names and sizes of the named files only)"
for d in phase_b_r3/ledger_20261006 phase_b_r3/ledger_20261007 phase_b_s3/ledger_20261008; do
  for f in INDEX.json ACTION_IDENTITIES.jsonl HEADER.json; do stat -c '%s %n' /mnt/evo/thsxw/womd_eval/formal_v1/$d/$f; done
done
echo "== who runs on this host (own processes, top by RSS)"
ps -u "$(id -un)" -o pid,ni,etimes,rss,args --sort=-rss | head -12 | cut -c1-190
