export PYTHONDONTWRITEBYTECODE=1
echo "== date/host"; date -Iseconds; hostname; uptime; nproc
echo "== nvidia-smi"; nvidia-smi
nvidia-smi --query-compute-apps=gpu_bus_id,pid,used_memory,process_name --format=csv,noheader
echo "== df -h"; df -h 2>/dev/null | grep -v -E "tmpfs|loop|overlay"
echo "== nuplan search (names, depth<=6)"
for r in /mnt /home/thsxw /data /datasets; do [ -d $r ] && timeout 240 find $r -maxdepth 6 \( -iname '*nuplan*' -o -iname '*nu_plan*' \) -not -path '*/site-packages/*' 2>/dev/null | head -40; done
echo "== nuplan sizes"
for r in /mnt /home/thsxw /data /datasets; do [ -d $r ] && timeout 120 find $r -maxdepth 6 -type d -iname '*nuplan*' -not -path '*/site-packages/*' 2>/dev/null | head -10; done | while read d; do timeout 120 du -sh "$d" 2>/dev/null; echo "  db files: $(timeout 60 find "$d" -name '*.db' 2>/dev/null | wc -l)"; done
echo "== autobot code"
for r in /mnt/wd/thsxw /mnt/disk1/thsxw /home/thsxw; do [ -d $r ] && timeout 120 find $r -maxdepth 7 -path '*unitraj/models/autobot/autobot.py' -not -path '*/site-packages/*' 2>/dev/null; done | head -20 | while read f; do sha256sum "$f"; done
echo "== python envs"
for py in $(ls -d /mnt/wd/thsxw/unitraj_av2_v1/env/miniforge3/envs/*/bin/python /mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/*/bin/python 2>/dev/null); do echo "-- $py"; timeout 120 $py -B -c "import sys,torch;print(sys.version.split()[0],'torch',torch.__version__,'cuda_build',torch.version.cuda,'cuda_available',torch.cuda.is_available(),'devices',torch.cuda.device_count())" 2>&1 | tail -2; done
echo "== checkpoints (*.ckpt, names)"
for r in /mnt/wd/thsxw /mnt/disk1/thsxw /home/thsxw; do [ -d $r ] && timeout 240 find $r -maxdepth 9 -name '*.ckpt' 2>/dev/null; done | grep -E "067089d|32f9d93|64f61b3|epoch=100" | head -30 | while read f; do ls -la "$f"; done
echo "== end"; date -Iseconds
