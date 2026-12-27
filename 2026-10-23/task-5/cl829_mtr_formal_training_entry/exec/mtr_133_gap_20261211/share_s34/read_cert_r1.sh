# Read-only: last line of the running certificate part, memory per process on the card (own or other), tmux windows.
R=/var/tmp/thsxw_mtr_womd08_139_20261212/production/certificate_A; [ -d /mnt/wd/thsxw ] || R=/var/tmp/thsxw_mtr_womd08_133_20261212/production/certificate_B
echo "NOW $(date -Iseconds) $(hostname)"; tail -n 1 $R/PART_PROGRESS.jsonl | cut -c1-300
nvidia-smi --query-compute-apps=pid,used_memory --format=csv,noheader | while IFS=, read -r p m; do u=$(ps -o user= -p "${p// /}" 2>/dev/null | tr -d ' '); [ "$u" = thsxw ] && o="own $(ps -o args= -p "$p" | grep -oE 'production_s08.py [a-z_]*|noise_[a-z0-9_]*.py' | head -n 1)" || o=other; echo "APP $m $o"; done
nvidia-smi --query-gpu=memory.used,memory.free --format=csv,noheader; echo READ_CERT_END
