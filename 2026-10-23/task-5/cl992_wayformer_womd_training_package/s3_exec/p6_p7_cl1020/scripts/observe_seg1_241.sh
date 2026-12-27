# read-only: waits up to 50 min for the first waiter's launch, then reads the card every 20 s until the segment ends (30c 2.3)
E=/mnt/evo/thsxw/womd_eval/wf_p7_cl1020/waiter_s06
card() {
  echo "CARD $1 $(date '+%F %T %z')"
  nvidia-smi -i 1 --query-gpu=memory.used,memory.free,utilization.gpu --format=csv,noheader
  nvidia-smi -i 1 --query-compute-apps=pid,used_memory --format=csv,noheader | while IFS=, read -r p m; do echo "PROC $p $(ps -o user:20= -p $p) $m"; done
}
card now
T0=$(date +%s)
while ! grep -q '"kind": "launch"' $E/events.jsonl; do
  if [ $(( $(date +%s) - T0 )) -ge 3000 ]; then echo "STATE waiting"; tail -n 1 $E/events.jsonl; exit 0; fi
  sleep 15
done
grep '"kind": "launch"' $E/events.jsonl
while [ ! -e $E/EXIT.json ]; do card running; sleep 20; done
card after
cat $E/events.jsonl $E/EXIT.json
cat $E/console_00_reference.txt
S=/mnt/evo/thsxw/womd_eval/wf_p7_cl1020/sets/s06_reference_xy30
ls -l $S
cat $S/HEADER.json
sha256sum $S/SEAL.json
echo "STATE finished"
