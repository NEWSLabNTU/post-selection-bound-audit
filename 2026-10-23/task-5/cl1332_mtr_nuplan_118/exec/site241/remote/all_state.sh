nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
date -Is
W=/home/thsxw/cl829_mtr_scoring/site_20261225
echo "copy: $(tail -n 1 $W/copy.log)"
echo "index: $(grep -c INDEX_SAME $W/index_all.log) same; $(tail -n 1 $W/index_all.log)"
echo "keys: $(grep -c ^PASS $W/keys/keys.log) pass $(grep -c '^FAIL\|^Traceback' $W/keys/keys.log) fail; $(tail -n 1 $W/keys/keys.log | cut -c1-200)"
echo "chain: $(grep -c ' PASS ' $W/chain/chain.log) pass $(grep -c ' FAIL \|^Traceback' $W/chain/chain.log) fail; $(tail -n 1 $W/chain/chain.log | cut -c1-200)"
for s in 06 07; do echo "full$s: $(grep -c ^PASS $W/full_s$s.log) pass $(grep -c '^FAIL\|^Traceback' $W/full_s$s.log) fail; $(tail -n 1 $W/full_s$s.log | cut -c1-160)"; done
echo "disp: $(ls $W/disp | tr '\n' ' ')"
echo "host: $(cut -d' ' -f1-3 /proc/loadavg) free $(df -BG --output=avail /home | tail -1) mem $(free -g | awk 'NR==2{print $7}')"
echo ALL_END
