# CL539 section 2: the root file system's free space; to be read once before and once after the start of training.  Also for prerequisites
# 2 and 3: whether the paths the runtime touches exist, and what cleans /tmp.  Read-only; named paths only.
nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
echo "NOW $(date -Iseconds)"
for m in / /tmp /var/tmp /dev/shm /home /tmp3; do
  echo "SPACE $m $(df -B1 --output=target,size,avail $m | tail -n 1 | tr -s ' ') iavail=$(df --output=iavail $m | tail -n 1 | tr -d ' ')"
done
for p in /tmp /var/tmp /tmp3 /tmp3/thsxw_wf /tmp/torchinductor_thsxw /home/thsxw/.cache/matplotlib /home/thsxw/.config/matplotlib /home/thsxw/.nv/ComputeCache /home/thsxw/wf_train/entry /home/thsxw; do
  if [ -e "$p" ]; then echo "PATH $(stat -c '%a %U %Y %F %n' "$p")"; else echo "PATH absent $p"; fi
done
for f in /etc/tmpfiles.d/tmp.conf /usr/lib/tmpfiles.d/tmp.conf; do
  if [ -f "$f" ]; then echo "TMPFILES $f"; grep -vE '^[[:space:]]*(#|$)' "$f"; else echo "TMPFILES absent $f"; fi
done
echo "tmp.mount $(findmnt -n /tmp || echo 'not a mount of its own')"
echo END_ROOT_SPACE
