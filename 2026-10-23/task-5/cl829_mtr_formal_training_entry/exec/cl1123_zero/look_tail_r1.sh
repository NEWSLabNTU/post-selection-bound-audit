set -u
# Read-only on 133: where the tail windows 5108 to 5857 of the seed-06 certificate lie on the NAS, and the replay folder of 12-10 (file names only, its result lines).
N=/home/thsxw/labdrive_home/mtr_formal/womd_241_20261205; echo "READ_START $(date -Iseconds)"
find $N/s06_133_tail_5109_5858_20261210 -maxdepth 3 | grep -v '\.npz$' | head -20; echo "NPZ $(find $N/s06_133_tail_5109_5858_20261210 -name '*.npz' | wc -l)"; ls $N/s06_133_middle_stage_20261210 | head -20
find $N/s06_133_replay_20261210 -maxdepth 2 | head -30; nvidia-smi --query-gpu=memory.used,memory.free,utilization.gpu --format=csv,noheader; echo "READ_END $(date -Iseconds)"
