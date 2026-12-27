nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
date '+%F %T'
cd /home/thsxw/cl1341_transfer_code
tail -n 6 govern.log | cut -c1-200; ls -la --time-style=full-iso . | tail -30 | cut -c20-160
echo "LIMIT: $(cat LIMIT 2>/dev/null)"
for s in cl1341gov cl1341recv; do echo "== $s"; tmux -L $s ls 2>&1 | head -5; done
for p in 2099191 2099192 2099193; do ps -o pid,stat,etime,time,pcpu,comm -p $p --no-headers || echo "$p gone"; done
pgrep -af 'receive241|govern241' | cut -c1-200
