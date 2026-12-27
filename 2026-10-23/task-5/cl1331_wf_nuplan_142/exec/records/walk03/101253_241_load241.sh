nvidia-smi -L >/dev/null
date '+NOW %F %T'; uptime; cat /proc/pressure/io | head -n 2; df -h /home | tail -n 1
