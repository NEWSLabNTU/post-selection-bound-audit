nvidia-smi --query-gpu=index,uuid,memory.used --format=csv,noheader
# Run the rehearsal of follow133_08.py on 133 (CPU).
python3 -B /var/tmp/thsxw_dense08_root_20261211/follow_tmux_20261213/rehearse_follow_02.py
