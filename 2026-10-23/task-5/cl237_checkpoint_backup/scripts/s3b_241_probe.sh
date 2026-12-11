nvidia-smi --query-gpu=index,utilization.gpu --format=csv,noheader
ssh -o BatchMode=yes -o ConnectTimeout=10 thsxw@10.4.42.243 true < /dev/null; echo "probe_rc=$?"
