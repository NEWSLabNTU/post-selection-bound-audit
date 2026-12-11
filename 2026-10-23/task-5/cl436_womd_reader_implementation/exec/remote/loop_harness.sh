TAG=$1
cd "D:/Codex/2026-10-23/task-5/cl436_womd_reader_implementation/exec"
sed "s/__TAG__/$TAG/" remote/s_21_wait_harness.template.sh > remote/s_21_wait_harness_$TAG.sh
for it in $(seq 1 12); do
  out=$(python "D:/Codex/2026-10-23/task-5/cl131_post_seed2_tools/phase_b/ssh_log.py" 10.4.42.241 --script remote/s_21_wait_harness_$TAG.sh --timeout 700 2>&1)
  echo "== iteration $it"; echo "$out" | tail -40
  echo "$out" | grep -q "^HRC=[0-9]" && break
done
