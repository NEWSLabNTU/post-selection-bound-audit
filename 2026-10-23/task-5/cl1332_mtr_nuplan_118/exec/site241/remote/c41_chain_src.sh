nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
W=/home/thsxw/cl829_mtr_scoring/site_20261225
cat $W/chain/run_chain.sh
ls -la $W/chain/tools
wc -l $W/chain/tools/*
grep -n "top1\|kept" $W/chain/tools/check_dev_chain.py | head -80
echo C41_END
