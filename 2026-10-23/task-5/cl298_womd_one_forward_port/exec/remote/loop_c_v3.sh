cd "D:/Codex/2026-10-23/task-5/cl298_womd_one_forward_port/exec"
for it in $(seq 1 14); do
  out=$(python "D:/Codex/2026-10-23/task-5/cl131_post_seed2_tools/phase_b/ssh_log.py" 10.4.42.241 --script remote/s_54_wait_c_v3.sh --timeout 700 2>&1)
  echo "== iteration $it"; echo "$out" | tail -10
  echo "$out" | grep -q "^C_RC=[0-9]" && break
done
