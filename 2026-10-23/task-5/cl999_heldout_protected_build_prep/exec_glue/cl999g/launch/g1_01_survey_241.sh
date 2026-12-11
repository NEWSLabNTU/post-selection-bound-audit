set -u
# CL999G supplement 01, g1_01: read-only survey (code only, no data): code_r3 listing, dev read path source, rehearsal root
echo "241 clock: $(date '+%F %T %z')"
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv
free -g | head -2
df -Pk /home /mnt/evo | tail -2
W=/home/thsxw/cl999_ho7b_decision
R=/home/thsxw/cl999_glue_rehearsal
echo "== W top level (names, sizes)"
ls -la "$W" | awk 'NR>1{print $1, $5, $9}'
echo "== W/inputs (names, sizes)"
ls -la "$W/inputs" | awk 'NR>1{print $1, $5, $9}'
echo "== code_r3 files"
( cd "$W/code_r3" && find . -type f | sort )
sha256sum -- "$W/code_r3/apply_heldout_r3.py" "$W/code_r3/cl131/scoring.py" "$W/code_r3/cl131/common.py"
echo "== scoring.py outline"
grep -n "^class \|^def \|    def \|h5py\|center_gt\|provenance\|group_name\|check_split\|import" "$W/code_r3/cl131/scoring.py" | head -150
echo "== scoring.py class H5Truth (full)"
awk '/^class H5Truth/{p=1; print NR": "$0; next} p && /^(class|def) /{p=0} p{print NR": "$0}' "$W/code_r3/cl131/scoring.py"
echo "== R top level"
ls -la "$R" | awk 'NR>1{print $1, $5, $9}'
if test -e "$R/join_build"; then echo "join_build exists"; ls -la "$R/join_build" | awk 'NR>1{print $1, $5, $9}'; else echo "join_build absent"; fi
echo "== tools"
command -v strace; python3 --version 2>&1
ls /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages | grep -i "^h5py\|^numpy" | grep -i "info$"
echo "== end $(date '+%F %T %z')"
