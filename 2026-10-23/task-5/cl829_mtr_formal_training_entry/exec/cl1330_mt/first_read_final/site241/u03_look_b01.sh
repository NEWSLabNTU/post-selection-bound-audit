nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
cd /home/thsxw/cl1341_first_read_b01/probe || exit 1
date -Is; cat console.txt; ls | tr '\n' ' '
for f in *.txt; do [ $f = console.txt ] || grep -q "^FAIL\|^WRONG\|Traceback" $f && { echo "== $f"; grep -A2 "^FAIL\|^WRONG" $f | cut -c1-400 | head -12; tail -4 $f | cut -c1-500; }; done
C=/home/thsxw/cl1341_transfer_code; echo "== transfer"; tail -3 $C/receive_r2.log | cut -c1-500; ls /home/thsxw/cl1341_mtr_ledgers_from139_20261223/admin
timeout 9 ls /home/thsxw/labdrive_home/mtr_formal/womd_241_20261205/cl1341_ledgers_139_to_241_20261223/markers | tail -4
ps -u thsxw -o pid=,etimes=,cputimes=,args= | grep -a -E 'p01/code/entry5' | grep -v grep | cut -c1-60; uptime; df -B1G --output=avail,target /home
