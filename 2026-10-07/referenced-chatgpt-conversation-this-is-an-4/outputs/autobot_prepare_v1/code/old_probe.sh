df -B1 /root/autodl-tmp /
command -v rsync
command -v python3
ls -d /root/autodl-tmp/autobot* /root/autodl-tmp/envs/* /root/miniconda3/envs/* 2>/dev/null
test ! -e /root/autodl-tmp/autobot_prepare_v1
