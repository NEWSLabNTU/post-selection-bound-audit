nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
date -Ins; uptime; free -g | head -2
N=/home/thsxw/cl131/cl298_womd_port; V=$N/v2
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
C2=/home/thsxw/cl131/formal_s20261007
V12=/home/thsxw/cl131/policy_pipeline_v1_2_cl224/supp01/code
for d in real_b_v2 real_b_v2.started real_b_v2.rc c_run c_run.started c_run.rc real_v2.sh real_v2.log; do test -e $N/$d && { echo "STOP: $N/$d exists"; exit 3; }; done
pgrep -u thsxw -f "cl298_|stub_real_b|stub_guards_b" && { echo "STOP: a cl298 process is running"; exit 3; }
cd $V
chk() { got=$(sha256sum "$1" | cut -c1-64); echo "$got  $1"; [ "$got" = "$2" ] || { echo "STOP: SHA mismatch $1"; exit 4; }; }
chk deploy_v2.tar 17ef27daae17fff751e4c05664a04adeae85ecac239c454a4ef768b9ae767a35
chk cl298_core.py a197e7db61ed39fbb4892c5fd5087c33bb7f90d49deda76b003ea8ae34772fc6
chk cl298_b.py 65bcd016bec94730dc5dfd9736ff367c36dd6b54d13bab3827efde8924075d8e
chk cl298_c.py c8140c8cc1f51406d6c1b8da80c0322ce2768ce3da4861c6e67b5b74ba9dd1af
chk config_b_real.json 1d864b2c8d2f516c530d213298b68fafeac21c68471cde86ad06b3ba55bcedd3
chk config_c.json d2ce0ec6c87b62c3c79aa7aad30fca46b8e618a7b1c55c02b3802f80089281a7
grep -o '"access_entry_copy": "[^"]*"' config_b_real.json
test -e $N/access/ACCESS_ENTRY_CL298_V2_UNNUMBERED.md && { echo "STOP: v2 entry copy exists"; exit 3; }
chk $N/access/ACCESS_ENTRY_CL298_UNNUMBERED.md 0e0e98e37453bbac52759a5d89517d986861e48a67ed22f7769a325c46c83b7d
echo "__E64__" | base64 -d > $N/access/ACCESS_ENTRY_CL298_V2_UNNUMBERED.md
chk $N/access/ACCESS_ENTRY_CL298_V2_UNNUMBERED.md c8bb8b97da9ec86d200963208ea3496da8028dddcbe3175898c6fc2a38cb5275
{ declare -p N V PY C2 V12 | sed 's/^declare -[-a-z]* //'; cat <<'RUN'
cd $V
export CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=4 MKL_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4 TMPDIR=$N/tmp PYTHONDONTWRITEBYTECODE=1
export PYTHONPATH=$C2/code:$V12
date -Ins > $N/real_b_v2.started
/usr/bin/time -v -o $N/real_b_v2.time nice -n 19 ionice -c3 $PY -B $V/cl298_b.py real --config $V/config_b_real.json --out $N/real_b_v2 < /dev/null > $N/real_b_v2.stdout 2> $N/real_b_v2.stderr; echo $? > $N/real_b_v2.rc
date -Ins > $N/real_b_v2.done
if [ "$(cat $N/real_b_v2.rc)" = 0 ]; then
  date -Ins > $N/c_run.started
  /usr/bin/time -v -o $N/c_run.time nice -n 19 ionice -c3 $PY -B $V/cl298_c.py run --config $V/config_c.json --out $N/c_run < /dev/null > $N/c_run.stdout 2> $N/c_run.stderr; echo $? > $N/c_run.rc
  date -Ins > $N/c_run.done
fi
RUN
} > $N/real_v2.sh
cat $N/real_v2.sh
nohup setsid bash $N/real_v2.sh > $N/real_v2.log 2>&1 < /dev/null &
sleep 5; echo launched; ls $N; cat $N/real_b_v2.started
