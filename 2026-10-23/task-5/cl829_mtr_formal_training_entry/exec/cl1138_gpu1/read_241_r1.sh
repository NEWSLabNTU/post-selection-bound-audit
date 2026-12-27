# CL1138: one reading of the preparation on 241. Reads only.
R=/home/thsxw/mtr_formal_241/cl1138_gpu1; echo "READ $(date -Iseconds)"; cat "$R/prepare_job.log"
echo "--- decisions of the real-chain case"; cat "$R/rehearsal_01/real_chain/wait_decisions.jsonl"
echo "--- start case"; cat "$R/rehearsal_01/start/run_s06/queue.log"; cat "$R/rehearsal_01/start/wait_decisions.jsonl"
echo "--- folder"; ls -la "$R" "$R/rt06" "$R/rt06/shared" "$R/rt06/tools" "$R/ref_cert" | cut -c1-200; du -sh "$R" | cut -f1
echo "--- plan"; df -B1 --output=avail,target /home/thsxw/mtr_formal_241 | tail -n 1
nvidia-smi -i GPU-3eb3c46a-7a0c-61c4-0e7a-ff83d439a581 --query-gpu=index,uuid,memory.used,memory.free --format=csv,noheader; nvidia-smi -i GPU-3eb3c46a-7a0c-61c4-0e7a-ff83d439a581 --query-compute-apps=pid,used_memory --format=csv,noheader
tmux ls 2>/dev/null | grep -c mtr06; sha256sum "$R"/pkg/{wait_241.py,run_241.sh,PACKAGE_SHA256.txt}; echo "READ_END $(date -Iseconds)"
