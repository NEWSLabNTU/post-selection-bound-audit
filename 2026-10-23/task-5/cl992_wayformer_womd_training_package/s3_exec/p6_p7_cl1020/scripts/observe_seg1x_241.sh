# read-only: waits up to 50 min for the new waiter's launch, then reads the card every 20 s until segment 1 ends, then the hand-over's result (CL1028 section 5.2)
R=/mnt/evo/thsxw/womd_eval/wf_p7_cl1020
E=$R/waiter_s06_x
F=/home/thsxw/cl788/wayformer_nuplan_policy31_fit_cl1019_a01/EXIT.json
card() {
  echo "CARD $1 $(date '+%F %T %z')"
  nvidia-smi -i 1 --query-gpu=memory.used,memory.free,utilization.gpu --format=csv,noheader
  nvidia-smi -i 1 --query-compute-apps=pid,used_memory --format=csv,noheader | while IFS=, read -r q m; do echo "PROC $q $(ps -o user:20= -p $q) $m"; done
}
card now
T0=$(date +%s)
while ! grep -q '"kind": "launch"' $E/events.jsonl; do
  if [ $(( $(date +%s) - T0 )) -ge 3000 ]; then
    ls -l --time-style=full-iso $F 2>/dev/null; tail -n 1 $E/events.jsonl; tail -n 1 $R/handover_s06/events.jsonl; echo "STATE waiting"; exit 0
  fi
  sleep 10
done
grep '"kind": "launch"' $E/events.jsonl
while [ ! -e $E/EXIT.json ]; do card running; sleep 15; done
card after
ls -l --time-style=full-iso $F
cat $E/events.jsonl $E/EXIT.json; echo
cat $E/console_00_reference.txt
S=$R/sets/s06_reference_xy30
ls -l $S
cat $S/HEADER.json $S/FAILED.json 2>/dev/null; echo
sha256sum $S/SEAL.json
sleep 150
H=$R/handover_s06
cat $H/events.jsonl
cat $H/arm_console.txt
( cd $R/RELEASE && ls -l && sha256sum RELEASE_P7_S06_LATER.json && cat RELEASE_P7_S06_LATER.json ); echo
cat $R/waiter_s06_later/events.jsonl
card later
echo "STATE finished"
