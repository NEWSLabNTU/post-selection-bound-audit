nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
W=/home/thsxw/cl829_mtr_scoring/site_20261225; e=""
grep -q "COUNT_END\|Traceback" $W/sup01/kept.log && e="$e kept"
grep -q "CHAIN_END" $W/chain/chain.log && e="$e chain"
grep -q "SUP_END" $W/sup01/sup.log && e="$e sup"
grep -q " FAIL \|RESULT: FAIL\|Traceback" $W/sup01/sup.log && e="$e SUPFAIL"
echo "EVENTS$e"
echo "$(date +%T) sup $(tail -n 1 $W/sup01/sup.log | cut -c1-110) | kept $(tail -n 1 $W/sup01/kept.log | cut -c1-90) | chain $(tail -n 1 $W/chain/chain.log | cut -c1-90) | free $(df -BG --output=avail /home | tail -1 | tr -d ' ') mem $(free -g | awk 'NR==2{print $7}')"
