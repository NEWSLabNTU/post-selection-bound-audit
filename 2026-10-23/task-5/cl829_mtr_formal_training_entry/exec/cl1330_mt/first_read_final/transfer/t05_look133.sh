nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
date -Is; tail -12 /var/tmp/thsxw_mtr_cl1341_pull_20261223/pull.log; tmux -L cl1341pull list-panes -t pull -F '#{pane_pid} #{pane_dead}'
ls -l /home/thsxw/labdrive_home/mtr_formal/womd_241_20261205/cl1341_ledgers_139_to_241_20261223/07_O_CERT/ledger/w 2>/dev/null | wc -l; uptime
