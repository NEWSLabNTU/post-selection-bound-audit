#!/bin/bash
# usage: env_record.sh <outfile>
{ echo "== date -u"; date -u; echo "== nvidia-smi"; nvidia-smi 2>&1; echo "== df -h /root/autodl-tmp"; df -h /root/autodl-tmp; df -B1 /root/autodl-tmp; echo "== free -g"; free -g; echo "== nproc"; nproc; } > "$1" 2>&1
