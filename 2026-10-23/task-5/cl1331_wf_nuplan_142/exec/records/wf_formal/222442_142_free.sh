nvidia-smi -L >/dev/null
echo FREE $(df -B1 --output=avail /tmp3 | tail -n 1)
