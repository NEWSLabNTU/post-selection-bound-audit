nvidia-smi --query-gpu=index,memory.free --format=csv,noheader
# read-only: the seed-08 checkpoints on the Lab Drive, is the last one complete, any receipt beside it
date -Is
D=/home/thsxw/labdrive_home/mtr_formal/nuplan/20261008/a0002
ls -la --time-style=full-iso $D | awk '{print $5, $6, substr($7,1,8), $9}' | tail -n 8
ls $D | grep -v 'ckpt.replica$' | head -20
ls -la --time-style=full-iso /home/thsxw/labdrive_home/mtr_formal/nuplan/20261007 | awk '{print $5, $6, substr($7,1,8), $9}' | tail -n 5
for f in $(ls $D | grep 'epoch=040' | grep -v 'ckpt.replica$'); do echo "== $f"; head -c 2500 $D/$f; echo; done
echo LOOK_DONE
