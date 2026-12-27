# owner's words of 12-13 00:47 (waiting tasks into the server's tmux): state before, the read-only GPU1 recorder in tmux for 72 hours, state after
set -u
nvidia-smi --query-gpu=index,memory.used,memory.free --format=csv
date '+BEFORE %F %T %z'
W=/mnt/evo/thsxw/womd_eval/wf_p7_cl1020
state() {
  tmux ls -F '#{session_name} created #{t:session_created}' | grep -E '^(wfp7|c38|c55|c58)'
  for p in /proc/[0-9]*; do c=$(tr '\0' ' ' < $p/cmdline 2>/dev/null) || continue; case "$c" in *python*wf_p7_cl1020*) echo "PROC ${p#/proc/} parent $(ps -o comm= -p $(ps -o ppid= -p ${p#/proc/} 2>/dev/null) 2>/dev/null) | $(echo "$c" | grep -o 'wf_p7_cl1020/[^ ]*' | head -n 2 | tr '\n' ' ')";; esac; done 2>/dev/null
}
state
for d in waiter_s06_x handover_s06; do tail -n 1 $W/$d/events.jsonl | cut -c1-300; done
O=$W/observer_gpu1_a01
if [ -e $O ] || tmux has-session -t '=wfobs_gpu1' 2>/dev/null; then echo "STOP exists"; exit 2; fi
df -B1 $W | tail -n 1
mkdir $O
echo IyEvYmluL2Jhc2gKIyBSZWFkLW9ubHkgcmVjb3JkZXIgZm9yIDI0MSBHUFUxLCBpbiB0bXV4LiAgdXNhZ2U6IGdwdTFfcmVjb3JkZXIuc2ggTE9HIFNFQ09ORFMKIyBPbmUgbGluZSB3aGVuIGEgY29tcHV0ZSBwcm9jZXNzIGNvbWVzLCBnb2VzIG9yIGNoYW5nZXMgYnkgNjQgTWlCIG9yIG1vcmUsIGFuZCBhdCBsZWFzdCBldmVyeSA2MCBzOiB0aW1lLCBmcmVlIE1pQiwgdGhlbiBwaWQgdXNlciBNaUIgb2YgZXZlcnkgcHJvY2Vzcy4KIyBJdCBzdGFydHMgbm90aGluZyBvbiB0aGUgY2FyZCwgc2VuZHMgbm8gc2lnbmFsLCBhbmQgd3JpdGVzIG9ubHkgTE9HLiAgSXQgZW5kcyBhZnRlciBTRUNPTkRTLCBvciB3aGVuIGEgZmlsZSBMT0cuZW5kIGlzIHB1dCBiZXNpZGUgdGhlIGxvZy4KTD0kMTsgVDA9JChkYXRlICslcyk7IGxhc3Q9bm9uZTsgYmVhdD0wCmVjaG8gIiMgc3RhcnQgJChkYXRlICcrJUYgJVQgJXonKSBwaWQgJCQgc2Vjb25kcyAkMiIgPj4gIiRMIgp3aGlsZSBbICQoKCAkKGRhdGUgKyVzKSAtIFQwICkpIC1sdCAiJDIiIF0gJiYgWyAhIC1lICIkTC5lbmQiIF07IGRvCiAgYT0kKHRpbWVvdXQgNjAgbnZpZGlhLXNtaSAtaSAxIC0tcXVlcnktY29tcHV0ZS1hcHBzPXBpZCx1c2VkX21lbW9yeSAtLWZvcm1hdD1jc3Ysbm9oZWFkZXIsbm91bml0cyAyPiYxKTsgcj0kPwogIGY9JCh0aW1lb3V0IDYwIG52aWRpYS1zbWkgLWkgMSAtLXF1ZXJ5LWdwdT1tZW1vcnkuZnJlZSAtLWZvcm1hdD1jc3Ysbm9oZWFkZXIsbm91bml0cyAyPiYxKQogIG49JChkYXRlICslcyk7IG5vdz0kKGRhdGUgJyslRiAlVCcpCiAgaWYgWyAkciAtbmUgMCBdOyB0aGVuIGVjaG8gIiRub3cgRVJST1IgcmMgJHIiID4+ICIkTCI7IHNsZWVwIDU7IGNvbnRpbnVlOyBmaQogIGs9JChlY2hvICIkYSIgfCBzb3J0IC1uIHwgYXdrIC1GJywgJyAnTkY9PTJ7cHJpbnRmICIlczolZCAiLCAkMSwgJDIvNjR9JykKICBpZiBbICIkayIgIT0gIiRsYXN0IiBdIHx8IFsgJCgoIG4gLSBiZWF0ICkpIC1nZSA2MCBdOyB0aGVuCiAgICBlY2hvICIkbm93IGZyZWUgJGYgfCQoZWNobyAiJGEiIHwgc29ydCAtbiB8IHdoaWxlIElGUz0nLCAnIHJlYWQgLXIgcSBtOyBkbyBbIC1uICIkcSIgXSAmJiBlY2hvIC1uICIgJHEgJChwcyAtbyB1c2VyOjIwPSAtcCAiJHEiIDI+L2Rldi9udWxsIHx8IGVjaG8gZ29uZSkgJG07IjsgZG9uZSkiID4+ICIkTCIKICAgIGxhc3Q9JGs7IGJlYXQ9JG4KICBmaQogIHNsZWVwIDUKZG9uZQplY2hvICIjIGVuZCAkKGRhdGUgJyslRiAlVCAleicpIiA+PiAiJEwiCg== | base64 -d > $O/gpu1_recorder.sh
echo "c63b19a1462ee377b1a9a384c4f3911a45de080775ebc188ce98dd6b9753489e  $O/gpu1_recorder.sh" | sha256sum -c || { echo "STOP differs"; exit 2; }
tmux new-session -d -s wfobs_gpu1 "exec nice -n 19 bash $O/gpu1_recorder.sh $O/gpu1_readings.log 259200"
sleep 20
date '+AFTER %F %T %z'
state
P=$(head -n 1 $O/gpu1_readings.log | sed 's/.* pid \([0-9]*\) .*/\1/')
echo "RECORDER $P parent $(ps -o comm= -p $(ps -o ppid= -p $P))"
cat $O/gpu1_readings.log
