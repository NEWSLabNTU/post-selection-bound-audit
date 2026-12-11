TAG=$1
cd "D:/Codex/2026-10-23/task-5/cl436_womd_reader_implementation/exec"
for it in $(seq 1 40); do
  out=$(timeout 400 python "D:/Codex/2026-10-23/task-5/cl131_post_seed2_tools/phase_b/ssh_log.py" 10.4.42.241 --script remote/s_28_wait${TAG}s.sh --timeout 330 2>&1)
  echo "== attempt $it $(date +%H:%M:%S)"; echo "$out" | tail -6
  echo "$out" | grep -q "^HRC${TAG}=[0-9]" && break
  echo "$out" | grep -q "rc=255" && sleep 60
done
