#!/usr/bin/env bash
# CL1008 side B: put the 12-12 08:07 read-only waiter read into its own tmux session on 142 (owner, 12-12 00:29).
# The tmux session sleeps until 08:07 +0800, runs read_s08_waiter_142.sh (6955e1e0) once into a file, writes rc, exits.
# It reads only; it touches no waiter or training process.
set -u
nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
date -Is
B=/tmp3/thsxw_wf/womd_v1/launch/cl1008_s08_waiter
D="$B/morning_read_20261212"
S=s08read_1212
command -v tmux || { echo "STOP no tmux"; exit 2; }
test -e "$D" && { echo "STOP $D exists"; exit 3; }
tmux has-session -t "$S" 2>/dev/null && { echo "STOP tmux $S exists"; exit 4; }
mkdir "$D"
echo 'IyEvdXNyL2Jpbi9lbnYgYmFzaAojIENMMTAwOCBzaWRlIEI6IG1vcm5pbmcgcmVhZC1iYWNrIG9mIHRoZSBzZWVkLTA4IHdhaXRlciAocmVhZC1vbmx5KS4gIFByaW50cyB0aGUgd2FpdGVyJ3MgZXZlbnRzLCBpdHMgc3RvcCBvcgojIGFiYW5kb24gcmVjb3JkLCB3aGV0aGVyIGl0cyBwcm9jZXNzIGlzIHN0aWxsIHRoZXJlICgvcHJvYyksIEdQVTEncyBjb21wdXRlIHByb2Nlc3NlcywgdGhlIHRhaWwgb2YgZWFjaCBzdGVwCiMgb3V0cHV0LCBhbmQgdGhlbiB0aGUgMDggZm9ybWFsIHN0YXR1cyBzY3JpcHQncyBvdXRwdXQuCnNldCAtdQpCPS90bXAzL3Roc3h3X3dmL3dvbWRfdjEvbGF1bmNoL2NsMTAwOF9zMDhfd2FpdGVyClI9IiRCL3J1bl9yMSIKZGF0ZSAtSXMKbHMgLWxhICIkUiIKY3V0IC1jMS03MDAgIiRSL2V2ZW50cy5qc29ubCIKZm9yIGYgaW4gU1RPUC5qc29uIEFCQU5ET05FRC5qc29uOyBkbyB0ZXN0IC1lICIkUi8kZiIgJiYgeyBlY2hvICI9PSAkZiI7IGNhdCAiJFIvJGYiOyB9OyBkb25lCnBpZD0kKGhlYWQgLTEgIiRSL2V2ZW50cy5qc29ubCIgfCBzZWQgJ3MvLioicGlkIjogXChbMC05XSpcKS4qL1wxLycpCmlmIHRlc3QgLXIgIi9wcm9jLyRwaWQvc3RhdCI7IHRoZW4gZWNobyAiV0FJVEVSX0xJVkUgJHBpZCAkKGN1dCAtZCcgJyAtZjMgL3Byb2MvJHBpZC9zdGF0KSI7IHRyICdcMCcgJyAnIDwgIi9wcm9jLyRwaWQvY21kbGluZSI7IGVjaG87IGVsc2UgZWNobyAiV0FJVEVSX0FCU0VOVCAkcGlkIjsgZmkKbnZpZGlhLXNtaSAtaSAxIC0tcXVlcnktY29tcHV0ZS1hcHBzPXBpZCx1c2VkX21lbW9yeSAtLWZvcm1hdD1jc3Ysbm9oZWFkZXIsbm91bml0cwpmb3IgZiBpbiAiJFIiL1cxX3AxX3ZlcmlmaWVkLm91dCAiJFIiL1cxX3AxX2xhc3Qub3V0ICIkUiIvVzNfcmVhZGNoZWNrLm91dCAiJFIiL1c0X2xhdW5jaC5vdXQgIiRSIi9XNl9zdGF0dXMub3V0OyBkbwogIHRlc3QgLWUgIiRmIiAmJiB7IGVjaG8gIj09ICRmIjsgdGFpbCAtbiAxMiAiJGYiIHwgY3V0IC1jMS00MDA7IH0KZG9uZQplY2hvICI9PSAwOCBmb3JtYWwgc3RhdHVzIG5vdyIKYmFzaCAiJEIvc2NyaXB0cy9yZWFkX3MwOF9mb3JtYWxfc3RhdHVzXzE0Mi5zaCIKZGF0ZSAtSXMK' | base64 -d > "$D/read_s08_waiter_142.sh"
sha=$(sha256sum "$D/read_s08_waiter_142.sh" | cut -d' ' -f1)
echo "READ_SHA $sha"
test "$sha" = 6955e1e0a9629525e5a0ff2dccb0210e71ee06db0a6a06a63e8c50273dce2c1e || { echo "STOP sha mismatch"; exit 5; }
cat > "$D/runner.sh" <<'RUN'
#!/usr/bin/env bash
D=/tmp3/thsxw_wf/womd_v1/launch/cl1008_s08_waiter/morning_read_20261212
T=$(date -d '2026-12-12 08:07:00 +0800' +%s)
echo "RUNNER_START $(date -Is) pid $$ target $T" >> "$D/runner.log"
while [ "$(date +%s)" -lt "$T" ]; do sleep 30; done
echo "READ_BEGIN $(date -Is)" >> "$D/runner.log"
bash "$D/read_s08_waiter_142.sh" > "$D/read_output.txt" 2>&1
echo "READ_END $(date -Is) rc $?" >> "$D/runner.log"
RUN
tmux new-session -d -s "$S" "bash $D/runner.sh"
sleep 2
tmux ls
cat "$D/runner.log"
ls -la "$D"
date -Is
