nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
df -B1 /tmp3 | tail -1
V=/home/thsxw/cl464/venv310
ls -d $V/lib/python3.10/site-packages/torch-*.dist-info $V/lib/python3.10/site-packages/pytorch_lightning-*.dist-info
grep -n "AcceleratorError" $V/lib/python3.10/site-packages/torch/__init__.py | head -3
grep -rn "class AcceleratorError\|AcceleratorError:" $V/lib/python3.10/site-packages/torch/_C/__init__.pyi | head
grep -il "launch timed out" /tmp3/thsxw_mtr_formal/control/*/runner-*/stderr.log /tmp3/thsxw_mtr_formal/nuplan_short_20261202_a/*/stderr.log 2>/dev/null
ls -la /tmp3/thsxw_mtr_formal/mtr0708_chain/state_08 /tmp3/thsxw_mtr_formal/mtr0708_chain/state_07
tail -n 2 /tmp3/thsxw_mtr_formal/mtr0708_chain/state_0*/chain.log
which tmux setsid
