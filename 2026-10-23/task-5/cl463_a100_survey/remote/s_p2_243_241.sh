nvidia-smi -L
date -Iseconds; hostname
if timeout 3 bash -c '</dev/tcp/10.2.15.142/22' 2>/dev/null; then echo "142 PORT22=OPEN"; else echo "142 PORT22=CLOSED_OR_TIMEOUT rc=$?"; fi
