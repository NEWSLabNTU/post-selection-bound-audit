nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
W=$HOME/cl829_mtr_scoring/site_20261225; e=""
grep -q "^RESULT\|Traceback" $W/n6/n6.log && e="$e n6"
grep -q "FULL_END" $W/full_s06.log && e="$e full06"
grep -q "FULL_END" $W/full_s07.log && e="$e full07"
grep -q "CHAIN_END" $W/chain/chain.log && e="$e chain"
cat $W/n6/n6.log $W/full_s06.log $W/full_s07.log $W/chain/chain.log | grep -q "^FAIL\| FAIL \|RESULT FAIL\|RESULT: FAIL\|Traceback" && e="$e FAIL"
echo "EVENTS$e"
echo "$(date +%T) n6 $(tail -n 1 $W/n6/n6.log | cut -c1-90) | 06 $(tail -n 1 $W/full_s06.log | cut -c1-60) | 07 $(tail -n 1 $W/full_s07.log | cut -c1-60) | chain $(tail -n 1 $W/chain/chain.log | cut -c1-90) | $(tail -n 1 $W/restore_chain.log | cut -c1-40) | free $(df -BG --output=avail /home | tail -1 | tr -d ' ') mem $(free -g | awk 'NR==2{print $7}')"
