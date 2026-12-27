nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
cd /tmp3/thsxw_mtr_formal/nuplan_short_20261202_a/entry
ls -la | head -40
echo B64_BEGIN
tar -cz *.py | base64 -w 200
echo B64_END
