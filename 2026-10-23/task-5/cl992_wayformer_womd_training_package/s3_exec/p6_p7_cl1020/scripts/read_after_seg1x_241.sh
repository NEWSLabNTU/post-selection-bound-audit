nvidia-smi
date '+%F %T %z'
R=/mnt/evo/thsxw/womd_eval/wf_p7_cl1020
echo FITEXIT; cat /home/thsxw/cl788/wayformer_nuplan_policy31_fit_cl1019_a01/EXIT.json; echo
cd $R
echo SHA; sha256sum RELEASE/RELEASE_P7_S06_LATER.json sets/s06_reference_xy30/SEAL.json sets/s06_reference_xy30/HEADER.json
echo SUMS; cat RELEASE/RELEASE_P7_S06_LATER.json.sha256
echo SEAL; cat sets/s06_reference_xy30/SEAL.json; echo
echo ALLOC; grep -n ALLOCATOR handover_s06/arm_console.txt
echo LATER; tail -n 6 waiter_s06_later/events.jsonl; ls -l --time-style=full-iso waiter_s06_later
for f in waiter_s06_later/console_*; do echo "== $f"; tail -c 1500 $f; done
ls -l --time-style=full-iso sets/s06_full_actions | tail -n 12
echo TMUX; tmux ls | grep -E 'wfp7_|wfobs'
echo REC; tail -n 4 observer_gpu1_a01/gpu1_readings.log
date '+%F %T %z'
