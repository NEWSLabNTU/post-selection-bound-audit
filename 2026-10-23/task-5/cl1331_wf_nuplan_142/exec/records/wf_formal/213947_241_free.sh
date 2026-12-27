nvidia-smi -L >/dev/null
echo FREE $(df -B1 --output=avail /home | tail -n 1)
