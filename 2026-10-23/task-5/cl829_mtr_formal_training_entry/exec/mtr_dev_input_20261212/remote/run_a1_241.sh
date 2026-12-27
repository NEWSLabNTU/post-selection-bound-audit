nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
set -u
umask 077
D=/home/thsxw/cl829_mtr_dev_input_20261212
P=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python3.10
df -B1 --output=avail /home/thsxw | tail -1
cd $D
E="env -i HOME=$D PATH=/usr/bin:/bin LANG=C.UTF-8 CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1"
F="--facts package_r1/FACTS.json --facts-sha256 011814d93db1290eec0b88fef79832be92529607fa927b62de3c48cac3c9b0d8"
date -Is
$E nice -n 19 $P -s -B package_r1/tools/build_dev_inputs.py packet $F --out packet_01; echo "packet rc $?"
$E nice -n 19 $P -s -B package_r1/tools/build_dev_inputs.py run $F --registration package_r1/BUILD_REGISTRATION.json --registration-sha256 3684806cbe4749a42ea4e16eb31300572efaef88e708ce2512f68f45ccac8e8c --select a1 --out a1_01; echo "a1 rc $?"
cat a1_01/WINDOWS.jsonl
echo; echo BEGIN_FILES
for f in packet_01/history.npz packet_01/PACKET.json a1_01/windows/*/history.npz a1_01/windows/*/INPUT.json; do echo "FILE $f $(sha256sum < $f | cut -c1-64)"; xz -c $f | base64 -w 0; echo; done
echo A1_DONE
