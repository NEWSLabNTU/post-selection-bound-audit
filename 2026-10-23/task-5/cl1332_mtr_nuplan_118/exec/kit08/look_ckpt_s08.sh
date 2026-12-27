nvidia-smi --query-gpu=index,memory.free --format=csv,noheader
# read-only: the seed-08 checkpoints on the Lab Drive, is the last one complete, any receipt beside it
date -Is
D=$(dirname $(ls -d /home/thsxw/labdrive_home/mtr_formal/nuplan/*/epoch=040-b6ed211df6bff4dea.ckpt.replica 2>/dev/null | head -1))
echo "dir $D"
ls -la --time-style=full-iso $D | awk '{print $5, $6, $7, $9}' | tail -n 6
sleep 8
ls -la --time-style=full-iso $D | awk '{print $5, $6, $7, $9}' | tail -n 3
echo LOOK_DONE
