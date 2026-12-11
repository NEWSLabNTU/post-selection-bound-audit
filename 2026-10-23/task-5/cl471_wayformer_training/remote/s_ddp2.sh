nvidia-smi -L >/dev/null
uptime; free -g | head -2
cd /tmp; s=$(date +%s.%N); timeout 120 /home/thsxw/cl464/venv310/bin/python -X importtime -c "import torch" 2>/tmp3/thsxw_wf/cl471/importtime_torch.txt; echo "torch rc=$? secs=$(echo $(date +%s.%N) $s | awk "{print \$1-\$2}")"
sort -t"|" -k2 -n /tmp3/thsxw_wf/cl471/importtime_torch.txt | tail -5
ps -eo pid,user,stat,pcpu,etime,args --sort=-pcpu | head -12 | cut -c1-150
cat /proc/pressure/io 2>/dev/null; cat /proc/pressure/cpu 2>/dev/null
