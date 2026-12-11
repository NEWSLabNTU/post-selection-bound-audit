# CL471 read-only: formal state after the rehearsal, GPUs, /home.
nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
date -Iseconds
cd /home/thsxw/wf_train
sha256sum daemon_state.json GATES_PASSED.json tools/formal_daemon.py tools/make_config.py tools/make_frozen.py
ls frozen configs | grep -E 'f20|formal-s|application_formal' || echo "no formal frozen/config files"
test -e /tmp3/thsxw_wf/train && echo "train root exists" || echo "no train root"
pgrep -fa '[f]ormal_daemon[.]py|[r]epack_daemon[.]sh' | cut -c1-120
df -B1 --output=avail /home | tail -1
