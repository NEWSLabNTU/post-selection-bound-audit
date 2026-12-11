nvidia-smi --query-gpu=index,memory.free --format=csv,noheader
# CL539 section 1: the two facts the reviewer left unchecked (wave-2 stage.sh bytes; the seal enters through it).  Read-only.
T=/home/thsxw/cl131/cl308_womd_noise_w1
echo "NOW $(date -Ins)"
echo "D stage.sh $(sha256sum < "$T/code/stage.sh" | cut -c1-64)"
echo "D chain.sh $(sha256sum < "$T/code/chain.sh" | cut -c1-64)"
echo "D plan $(sha256sum < "$T/ctl/plan_W2B.txt" | cut -c1-64)"
echo "STAGE_LINE9 $(sed -n 9p "$T/code/stage.sh" | base64 -w0)"
for p in $(pgrep -u thsxw -f '[c]l308_womd_noise_w1/code/(chain|stage)\.sh'); do
  echo "PROC $(ps -o pid=,ppid=,args= -p "$p" | cut -c1-330)"
done
if [ -d "$T/work/status" ]; then echo "STATUS_DIR present $(stat -c '%U %a' "$T/work/status")"; else echo "STATUS_DIR absent"; fi
echo "STOPS $(ls "$T/work/status" | grep -cE '^STOP|^YIELD')"
echo "=== end"
