date -Is
W=/home/thsxw/cl829_mtr_scoring/site_20261225
nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
grep -nE 'FAIL|Traceback|Error|error' $W/chain/chain.log | tail -40
echo ---- tail
tail -40 $W/chain/chain.log
echo ---- files
ls -la $W/chain | head -60
echo C40_END
