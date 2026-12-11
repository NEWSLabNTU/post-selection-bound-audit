# CL447 supplement 14: what the build wrote on stderr so far (no data is printed there), and 0013's WRITE receipt is not read here
nvidia-smi -L
O=/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl447_wayformer/real/run
cat $O/build.stderr
echo
echo "--- rehearsal build.stderr"
cat /mnt/evo/thsxw/cl447_s14_rehearsal/pipe/run/build.stderr
date -Iseconds
