set -euo pipefail
umask 077
test "$(hostname)" = newslab-server-241
test "$(id -u)" = 1000090
cd \home\thsxw\cl1330_ndp_s5
test "$(pwd -P)" = \home\thsxw\cl1330_ndp_s5
test ! -e cal.1.P0.0.0.used
test ! -L cal.1.P0.0.0.used
test ! -e grant.json
test ! -e timing.jsonl
test ! -e exit.rc
test "$(sha256sum code/FILES.json | cut -d' ' -f1)" = 773ede7b55796c45b99527fbe43e0834d2e5a2b865de9abb748dde88cb1babd2
test "$(sha256sum code/host5.py | cut -d' ' -f1)" = ef8f2e7d6e763b08e2989b5dcf04d300d8af403ac78e6d0fdc11f8296ed16f1e
test "$(sha256sum /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python | cut -d' ' -f1)" = 181f1035a41fb4dcfe6b56fd0fc7bbe3bd80eb361b55a1d54ad44bcb36c508c8
set -C
cat >grant.json <<'GRANT'
{"attempt":"NDPNet-CL1330-S5-cal.1.P0.0.0-a01","cpu":23,"expires_ns":1797859800000000000,"manifest_sha256":"773ede7b55796c45b99527fbe43e0834d2e5a2b865de9abb748dde88cb1babd2","owner_sha256":"3b010c80b5bca788e4845087c0c8e9ebcbbed5561c1891049c925f8fbc4f7e63","ram_gib":20}
GRANT
chmod 400 grant.json
test "$(sha256sum grant.json | cut -d' ' -f1)" = 7d13da737f66c07ba9329c6fa4eed830537c7845f73fff2eac023fd1a1170bdb
export CUDA_VISIBLE_DEVICES='' MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
nohup setsid bash --noprofile --norc -c '
set -Cu
nice -n 19 ionice -c3 taskset -c 23 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -IB -u code/host5.py one 7d13da737f66c07ba9329c6fa4eed830537c7845f73fff2eac023fd1a1170bdb </dev/null >timing.jsonl
rc=$?
echo "$rc" >exit.rc
exit "$rc"
' </dev/null >/dev/null 2>&1 &
echo controller_pid "$!"
sleep 8
test ! -e cal.1.P0.0.0.used || cat cal.1.P0.0.0.used
test ! -f timing.jsonl || cat timing.jsonl
test ! -f exit.rc || cat exit.rc
