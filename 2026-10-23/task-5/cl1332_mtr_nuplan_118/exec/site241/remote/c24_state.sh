nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
date -Is
W=$HOME/cl829_mtr_scoring/site_20261225
ls $W/disp_r2; grep -v "^PROGRESS" $W/disp_r2/disp_s06.log | cut -c1-260; echo ----; grep -v "^PROGRESS" $W/disp_r2/disp_s07.log | cut -c1-260
echo "== full"; tail -n 3 $W/full_s06.log | cut -c1-300; tail -n 3 $W/full_s07.log | cut -c1-300
echo "== chain"; tail -n 3 $W/chain/chain.log | cut -c1-200
uptime; free -g | sed -n 2p; df -BG /home | tail -1
echo C24_END
