nvidia-smi
for i in 0 1; do echo "===== GPU $i: nvidia-smi -q -i $i (full)"; nvidia-smi -q -i $i; done > /home/thsxw/cl464/logs/nvidia_smi_q.txt 2>&1
wc -l /home/thsxw/cl464/logs/nvidia_smi_q.txt
for i in 0 1; do echo "===== GPU $i sections"; nvidia-smi -q -i $i -d ECC,PAGE_RETIREMENT,ROW_REMAPPER 2>&1 | grep -v '^$'; nvidia-smi -q -i $i 2>&1 | sed -n '/Inforom Version/,/^    [A-Z]/p' | head -20; nvidia-smi -q -i $i 2>&1 | grep -iE 'inforom|img version|oem object|ecc object|power management object|corrupt|checksum'; done
