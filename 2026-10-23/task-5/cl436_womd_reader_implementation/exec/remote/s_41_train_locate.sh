echo "== womd_train"; ls -la /mnt/evo/thsxw/womd_train 2>&1 | head -20
echo "== converted_v2"; ls -la /mnt/evo/thsxw/womd_train/converted_v2 2>&1 | head -8
echo "== cl417_evo_relocated"; ls -la /home/thsxw/cl417_evo_relocated 2>&1 | head -12
for d in /home/thsxw/cl417_evo_relocated/*; do echo "-- $d"; ls $d 2>&1 | head -4; done 2>/dev/null | head -40
