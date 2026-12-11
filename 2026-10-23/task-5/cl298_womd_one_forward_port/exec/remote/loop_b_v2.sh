cd "D:/Codex/2026-10-23/task-5/cl298_womd_one_forward_port/exec"
for it in 1 2 3 4 5 6 7 8 9 10 11 12; do
  out=$(python "D:/Codex/2026-10-23/task-5/cl131_post_seed2_tools/phase_b/ssh_log.py" 10.4.42.241 --script remote/s_41_wait_b_v2.sh 2>&1)
  echo "== iteration $it"; echo "$out" | tail -14
  echo "$out" | grep -q "^B_RC=[0-9]" && break
done
