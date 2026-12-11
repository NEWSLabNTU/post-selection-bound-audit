#!/usr/bin/env bash
set -euo pipefail
N="/c/Users/12254/Documents/Codex/2026-10-07/referenced-chatgpt-conversation-this-is-an-4/outputs/autobot_data_check_v1"
exec > >(tee -a "$N/logs/direct_transfer.log") 2>&1
date -u '+AGENT_START_REQUEST %FT%TZ'
command -v ssh ssh-agent ssh-add
ssh -V
AGENT_PID_TASK=''
cleanup(){
 if [[ -n "$AGENT_PID_TASK" ]]; then
  ssh-agent -k
  for attempt in 1 2 3 4 5; do if ! kill -0 "$AGENT_PID_TASK" 2>/dev/null; then echo AGENT_EXIT_CONFIRMED; break; fi; sleep 1; done
  if kill -0 "$AGENT_PID_TASK" 2>/dev/null; then echo AGENT_STILL_RUNNING; return 1; fi
 fi
 date -u '+TRANSFER_END %FT%TZ'
}
trap cleanup EXIT
eval "$(ssh-agent -s)"
AGENT_PID_TASK="$SSH_AGENT_PID"
echo "AGENT_PID=$AGENT_PID_TASK"
ssh-add -t 7200 /c/Users/12254/.ssh/id_ed25519
ssh-add -l
# Pin the target key from the already-trusted local record, public data only.
ssh-keygen -F '[connect.bjb2.seetacloud.com]:52950' -f /c/Users/12254/.ssh/known_hosts > "$N/item8_local_known_hosts.tmp"
grep -v '^#' "$N/item8_local_known_hosts.tmp" > "$N/relay/known_hosts_52950"
[[ -s "$N/relay/known_hosts_52950" ]]
ssh-keygen -lf "$N/relay/known_hosts_52950" -E sha256 > "$N/logs/local_target_fingerprints.txt"
scp -P 48329 -o BatchMode=yes -o StrictHostKeyChecking=yes "$N/relay/known_hosts_52950" root@connect.bjb1.seetacloud.com:/root/autodl-tmp/autobot_data_check_v1/item8/known_hosts
ssh -p 48329 -o BatchMode=yes -o StrictHostKeyChecking=yes root@connect.bjb1.seetacloud.com 'ssh-keyscan -p 52950 connect.bjb2.seetacloud.com 2>/dev/null > /root/autodl-tmp/autobot_data_check_v1/item8/scanned_keys; ssh-keygen -lf /root/autodl-tmp/autobot_data_check_v1/item8/scanned_keys -E sha256' > "$N/logs/scanned_target_fingerprints.txt"
# Compare all pinned fingerprints, ignoring the host/comment and ordering.
awk '{print $1,$2,$4}' "$N/logs/local_target_fingerprints.txt" | sort > "$N/logs/local_fingerprints_sorted.txt"
awk '{print $1,$2,$4}' "$N/logs/scanned_target_fingerprints.txt" | sort > "$N/logs/scanned_fingerprints_sorted.txt"
# At least every pinned key must match a scanned key; unpinned algorithms are never written to known_hosts.
while read -r line; do grep -Fqx "$line" "$N/logs/scanned_fingerprints_sorted.txt" || { echo HOSTKEY_MISMATCH; exit 91; }; done < "$N/logs/local_fingerprints_sorted.txt"
echo HOSTKEY_MATCH
ssh -p 52950 -o BatchMode=yes -o StrictHostKeyChecking=yes root@connect.bjb2.seetacloud.com 'test ! -e /root/autodl-tmp/autobot_data_check_v1/item8/speed_test.bin && nice -n 19 dd if=/dev/urandom of=/root/autodl-tmp/autobot_data_check_v1/item8/speed_test.bin bs=1000000 count=100 status=none'
ssh -A -o IdentityAgent="$SSH_AUTH_SOCK" -p 48329 -o BatchMode=yes -o StrictHostKeyChecking=yes root@connect.bjb1.seetacloud.com 'bash /root/autodl-tmp/autobot_data_check_v1/code/remote_transfer.sh'
