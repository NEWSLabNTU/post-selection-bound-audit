nvidia-smi -L >/dev/null
nvidia-smi -L
LC_ALL=C nvidia-smi -q -i 0 | grep -n -i -A 32 'mig' | cut -c1-90 | head -90
