# CL471 supplement 04, read-only: one /home reading.
nvidia-smi -L >/dev/null
echo "$(date -Iseconds) home_avail=$(df -B1 --output=avail /home | tail -1)"
