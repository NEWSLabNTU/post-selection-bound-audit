# CL471 read-only: /home space trend (two readings 120 s apart), our own share, run log growth, stray lzf dirs, inodes.
nvidia-smi -L >/dev/null
echo "reading1 $(date -Iseconds) avail=$(df -B1 --output=avail /home | tail -1)"
sleep 120
echo "reading2 $(date -Iseconds) avail=$(df -B1 --output=avail /home | tail -1)"
df -i /home /tmp3
echo "--- our usage under /home"
du -s -B1 /home/thsxw 2>/dev/null
du -s -B1 /home/thsxw/cl464 /home/thsxw/wf_train /home/thsxw/.cache 2>/dev/null
echo "--- gate2b log bytes (300 steps)"
wc -c /home/thsxw/wf_train/logs/gate2b_s1_pin.out /home/thsxw/wf_train/logs/gate2b_s1_pin.err
echo "--- lzf root listing"
ls /tmp3/thsxw_wf/repack/lzf
