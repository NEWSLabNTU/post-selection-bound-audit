nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
W=/home/thsxw/cl829_mtr_scoring/site_20261225
grep "^REHEARSAL\|^COST\|^PACKING\|REHEARSE_RC" $W/small_s06_b.log | cut -c1-300
grep -c "^PASS R03" $W/small_s06_b.log
grep "^PASS R1[0-9]\|^PASS R0[1-9]" $W/small_s06_b.log | cut -c1-200 | grep -v "R03\|R09" 
echo == keys; cut -c1-900 $W/keys/keys.log
echo == chain; tail -n 5 $W/chain/chain.log | cut -c1-300
echo C12_END
