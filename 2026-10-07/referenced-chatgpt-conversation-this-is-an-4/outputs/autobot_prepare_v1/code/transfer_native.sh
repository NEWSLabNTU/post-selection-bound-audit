#!/bin/sh
set -eu
cd /mnt/c/Users/12254/Documents/Codex/2026-10-07/referenced-chatgpt-conversation-this-is-an-4
exec nice -n 19 rsync -rt --partial --append-verify --info=stats2,name1 \
  --files-from=outputs/autobot_prepare_v1/manifests/TRANSFER_PATHS.txt \
  -e '/mnt/c/Windows/System32/OpenSSH/ssh.exe -T -p 52950 -o BatchMode=yes -o StrictHostKeyChecking=yes -o UserKnownHostsFile=C:/Users/12254/Documents/Codex/2026-10-07/referenced-chatgpt-conversation-this-is-an-4/work/known_hosts' \
  /home/thsxw/Wayformer-Nuplan-dataset/ \
  root@connect.bjb2.seetacloud.com:/root/autodl-tmp/autobot_prepare_v1/raw/
