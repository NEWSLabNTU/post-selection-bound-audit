set -u
# read only: what lies on 241 for the positive rows of seed 06
R=/home/thsxw/mtr_formal_241; X=$R/cl1138_gpu1; N=/home/thsxw/labdrive_home/mtr_formal/womd_241_20261205; echo "LOOK $(date -Iseconds) $(hostname)"
nvidia-smi --query-gpu=index,uuid,memory.used,memory.free,utilization.gpu --format=csv,noheader; nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader
pgrep -u thsxw -af 'cl1005_multiobj/[w]omd' | cut -c1-200; tmux ls 2>/dev/null | cut -c1-120
tail -n 3 $X/run_s06/queue.log | cut -c1-260; tail -n 3 $X/run_s06_gpu0/queue.log | cut -c1-260; ls -la $X $X/run_s06_gpu0 $X/run_s06/claims $X/out/s06_zero/zero 2>&1 | cut -c1-140
D=$X/rt06; sha256sum $D/tools/*.py $D/tools/*.txt 2>/dev/null | cut -c1-180
df -B1 --output=avail,target /home | tail -n 1; timeout 20 df -B1 --output=avail,target $N | tail -n 1; timeout 20 ls $N | head -n 80
for a in amp1_0p3m amp2_1p0m amp3_3p0m; do echo "NAS $a: $(timeout 20 ls $N/s06_noise_curves_20261212/$a 2>&1 | tr "\n" " ")"; done; g=$N/s06_noise_curves_20261212/amp1_0p3m/seg_0000_0750; timeout 20 ls $g $g/n1 | head -n 20; timeout 20 wc -l $g/n1/LEDGER.jsonl $g/n1b/LEDGER.jsonl; head -c 400 $g/n1/LEDGER.jsonl; ls -la $X/rt06 $X/fix_cert32_r2 $X/pkg; echo "LOOK_END $(date -Iseconds)"
