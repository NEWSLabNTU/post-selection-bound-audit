nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader
# CL1148 on 118: go on after the first start (11:14:03, approval CL1167) ended with exit 8 before any forward: a data check of mine refused right data.
# Puts two corrected programs in (dense_input.py, ego_arrays.py), keeps the first ones under first_start_0/, checks every digest, then starts wait_full.sh resume in tmux cl1148_full. wait_full.sh and full_job.sh are the approved bytes. Deletes nothing.
set -eu
J=/home/thsxw/cl1148_ctrain; O=/mnt/renegade/thsxw/cl1148_ctrain/full_v1; echo "START $(date -Is)"; cd "$J"
if test -e first_start_0 || tmux has-session -t "=cl1148_full" 2>/dev/null || test -e YIELD; then echo "REFUSED: gone on before, session present or YIELD"; exit 1; fi
tail -1 full.log | grep -q 'ALL_END densetnt rc=8 ndpnet rc=8 tables rc=not_run' || { echo "REFUSED: the first start did not end as expected"; exit 1; }
n=$(find "$O" -type f 2>/dev/null | wc -l); if test "$n" != 0; then echo "REFUSED: $n files in full_v1"; exit 1; fi
sha256sum -c --quiet <<'SUMS'
0fcdc329031039e73a0110510b14e25de8ec501390b800ee38e802175528d334  code/dense_input.py
e84ebf8ed971ed8d28bb7b7be507cdbbff9865de484990e643a8bd876117b85f  code/ego_arrays.py
96b3cd0c250e474e04c26c405763ebdd333c1f0a6a3f02bf809913df484deb11  diag/code_06/dense_input.py
dc67be365ec27457c6ba0090ad713c76b32c71ee79bb56a4a8a257091ac99b4a  diag/code_06/ego_arrays.py
SUMS
mkdir first_start_0; mv SUMS_FULL code/dense_input.py code/ego_arrays.py first_start_0/; cp diag/code_06/dense_input.py diag/code_06/ego_arrays.py code/
sha256sum -c --quiet <<'SUMS'
82d910bb632a093a83440454d69e32e4cc6059a0f74e76ca2f21f46d45b7cbd2  code/build_table.py
9b34c82fde1940b0614becf6b95144426b74a6861c7c41881872a924e1e94c3f  code/check_format.py
79896fd4e51c8da8bd6afd467f1e124cccbe3e69cb8d739da1d4bab2c76b7bb1  code/check_silence.py
652321ca8b28c704efa1c0727c11e5cffae1ef08a19c9f9864ca0ef3d1472129  code/ctrain_lib.py
96b3cd0c250e474e04c26c405763ebdd333c1f0a6a3f02bf809913df484deb11  code/dense_input.py
dc67be365ec27457c6ba0090ad713c76b32c71ee79bb56a4a8a257091ac99b4a  code/ego_arrays.py
87a9f35515f90d329f48018acefa498823dbee174941bfb44decfb4079989810  code/forward_train.py
7af8e884e33cbc629720c656a8212dfeb38196d23ccd7b172625ecf509fd5c76  code/full_job.sh
5f8143e98ee1da7d591251f4c4c2e9730158e4410a40fc0cf0f8a0b0226ee097  code/recompute_table.py
de347bac8590829c290553b6d944fbe260e7f99d78ef91b2706e3699a1b12196  code/start_check.py
609fae1980ee3dfc00d24672de3cad94ff73f8feadad2b0cac09b514502dec39  code/wait_full.sh
e6ccfd1e2d11c7076b5107999a913108e8185ee63cd3c97ddb72d3dab0eaa51e  /mnt/renegade/thsxw/cl1148_ctrain/trial_03/pred/densetnt/20261006/training-00008.npz
35301fe8322a56e7a1c9d9ba19dd756379bcf8de73ea47b0c8156a4bff4021dd  /mnt/renegade/thsxw/cl1148_ctrain/trial_03/pred/densetnt/20261007/training-00008.npz
72bc583d37c5fb13da73148007bf671457940ce85e1f55bdc5cab4f44cb730bb  /mnt/renegade/thsxw/cl1148_ctrain/trial_03/pred/densetnt/20261008/training-00008.npz
6824a0c13c2ea65d3ea8716e00c8c52c488cede25da5b961d6bb18a7224f0250  /mnt/renegade/thsxw/cl1148_ctrain/trial_03/pred/ndpnet/20261006/training-00008.npz
5934ce5a2668524f068f31e099400af63c065ae622167e901ebaab3b88d0a433  /mnt/renegade/thsxw/cl1148_ctrain/trial_03/pred/ndpnet/20261007/training-00008.npz
fd962a78857ba336ebd44ed8ae756074bdf8ac804d6ff961e84e8b9266f35d90  /mnt/renegade/thsxw/cl1148_ctrain/trial_03/pred/ndpnet/20261008/training-00008.npz
f29a6fd89b3e0b8fa98c7154c5b6f0e75a391170f1b690138a737833a8c41215  /mnt/renegade/thsxw/cl1148_ctrain/trial_03/common/training-00008.npz
SUMS
echo "DIGESTS_OK 18 files"
cat > SUMS_FULL <<'SUMS'
82d910bb632a093a83440454d69e32e4cc6059a0f74e76ca2f21f46d45b7cbd2  code/build_table.py
9b34c82fde1940b0614becf6b95144426b74a6861c7c41881872a924e1e94c3f  code/check_format.py
79896fd4e51c8da8bd6afd467f1e124cccbe3e69cb8d739da1d4bab2c76b7bb1  code/check_silence.py
652321ca8b28c704efa1c0727c11e5cffae1ef08a19c9f9864ca0ef3d1472129  code/ctrain_lib.py
96b3cd0c250e474e04c26c405763ebdd333c1f0a6a3f02bf809913df484deb11  code/dense_input.py
dc67be365ec27457c6ba0090ad713c76b32c71ee79bb56a4a8a257091ac99b4a  code/ego_arrays.py
87a9f35515f90d329f48018acefa498823dbee174941bfb44decfb4079989810  code/forward_train.py
7af8e884e33cbc629720c656a8212dfeb38196d23ccd7b172625ecf509fd5c76  code/full_job.sh
5f8143e98ee1da7d591251f4c4c2e9730158e4410a40fc0cf0f8a0b0226ee097  code/recompute_table.py
de347bac8590829c290553b6d944fbe260e7f99d78ef91b2706e3699a1b12196  code/start_check.py
609fae1980ee3dfc00d24672de3cad94ff73f8feadad2b0cac09b514502dec39  code/wait_full.sh
SUMS
tmux new-session -d -s cl1148_full "bash $J/code/wait_full.sh resume >> $J/full.log 2>&1"
sleep 25; tail -8 full.log; tmux ls; bash code/wait_full.sh check; echo "END $(date -Is)"
