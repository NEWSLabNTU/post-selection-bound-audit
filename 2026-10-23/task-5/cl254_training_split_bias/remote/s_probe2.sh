date -Iseconds
echo "--- payload search"
nice -n 19 find /home/thsxw/unitraj_formal /home/thsxw/cl131 /home/thsxw/cl133 -maxdepth 8 -name '*payload*' 2>/dev/null | head -60
echo "--- 20261006 dirs"
ls -d /home/thsxw/unitraj_formal/code/* /home/thsxw/unitraj_formal/runtime/* 2>/dev/null | head -40
ls /home/thsxw/cl131/formal_s20261006 | head -40
echo "--- sha payloads"
sha256sum /home/thsxw/unitraj_formal/code/task_CL125_formal_s20261007/job/job_payload.json /home/thsxw/unitraj_formal/code/task_CL129_formal_s20261008/job/job_payload.json
echo "--- h5_trainorder"
ls /mnt/evo/thsxw/unitraj_av2_v1/data/h5_trainorder | head -60
D=/mnt/evo/thsxw/unitraj_av2_v1/data/h5_trainorder/train-s02-batch-0001-autobot-full
ls -la $D | head -20
find $D -maxdepth 3 | head -30
echo "--- dev h5 dir"
ls -la /mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133/h5_b1 | head
df -h /home/thsxw /mnt/evo
