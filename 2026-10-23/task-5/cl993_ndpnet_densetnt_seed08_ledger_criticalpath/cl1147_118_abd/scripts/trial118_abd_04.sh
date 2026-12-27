nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader
# CL1147 on 118: the read-only trial before approval. Starts no batch, uses no card; writes only its temporary folder under J.
set -u
cd /home/thsxw/cl1147_118_abd
sha256sum -c --quiet <<'SUMS'
fb3fd819611187fc0ecf43cd77216016a7e8e7fcc58ba55ebbaba6a7b65d7c3f  code/check_n1zero.py
749aa52bdd8fab6af9c05d32cbfb3bcb5cea644e4c334a35e3ba4f860174acb1  code/check_zero_arms_r2.py
13adcdef775c748138f2319d6925a5848891b7bd8b749934b4ec06a87b5fd864  code/compare_repeat.py
e5687402c1969de35d7eea5a1e312ae531c88c3680e4cf9eba5bdadea4145a18  code/dryrun_abd.py
3e31bfd7f83ceff11b448d77fed4f06e2655edc30d483fa37efc735d7a2b19a4  code/dryrun_dense.py
bbda643a361d19fb05ab9c121482e3995a2e2ad520ef547957454842499ae260  code/expected.json
63d71f329db4ae66221fe048e2ff4c747c036d533ccb178310744e0d0cc0f1bb  code/job.sh
b0364fad81ce9bbd583f92cdbfef07aebac874859c0e074f7c3ee6314266d461  code/n0_ledger_r4.py
883ff241e19f2c32423ed2c84f35ab8ce16e5a03183afd61f0018587a50fc8b4  code/run_audited.py
1054346bcaabf4e3b93d93358a26f10daa8661d513da249751ca9b9fe7fac522  code/speed_d.py
cfe259241a7887b6b3c17415b8008ac4b6a4c4e27e1686aa189040c6b1a66f83  code/summary.py
aeaa614db3d5ff7bfa5b6398aa24b80308c220acd9cd31b3d3890f8c5a80e02b  code/waiter.sh
821565376b0b6e5cbd3a01a9bc242455a0a65cf56f333a3f03e37c889e57db89  lists/b_0.txt
d221cf3beb1c501366f5794a9533cd798f04c878ef984a5a19856b4bb20c8795  lists/b_1.txt
72d9ec59d86a8c17eb1c9bdbb9e3fe487aac246a2ea462dd49075e28cd7350c2  lists/b_2.txt
55d08c4fd4d9ca48da39ef4bbc3fedd000759248e522f6e65d832bdd9db93e80  lists/b_3.txt
b100706101f97e92a54cf97b944b2b0822c8255c89d553db5c7984fe11d95a17  lists/b_4.txt
24e8b772cc74397805ef7687a23bb4021919d72d5c170d4f19aa1648e2c066c2  lists/first_hour_windows.txt
b3bb197a6c67f242b85cb6811c4bea8fa09a62f444e0bfdd2667b50357345c69  lists/smoke_windows.txt
SUMS
echo "DIGESTS_OK 19 files"
echo "START $(date -Is)"; find . -type f | wc -l
echo "== waiter, check mode"; bash code/waiter.sh check; echo "WAITER_CHECK_EXIT $?"
echo "== CPU dry run under the file audit"
T=/home/thsxw/cl1147_118_abd/tmp_trial_04; mkdir "$T"
ls -ld --time-style=full-iso /tmp/layers.attention_layer_AttentionLayer_propagate_*.py /tmp/torchinductor_thsxw /home/thsxw/.cache/matplotlib /home/thsxw/.config/matplotlib
env TMPDIR="$T" XDG_CACHE_HOME="$T" XDG_CONFIG_HOME="$T" MPLCONFIGDIR="$T" TORCH_HOME="$T" CUDA_VISIBLE_DEVICES= PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 nice -n 10 /home/thsxw/cl820/cl823/venv/bin/python -B code/run_audited.py - code/dryrun_abd.py 2>&1
echo "DRYRUN_EXIT $?"
env TMPDIR="$T" XDG_CACHE_HOME="$T" XDG_CONFIG_HOME="$T" MPLCONFIGDIR="$T" TORCH_HOME="$T" CUDA_VISIBLE_DEVICES= PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 nice -n 10 /home/thsxw/cl820/cl823/venv/bin/python -B code/run_audited.py - code/dryrun_dense.py 2>&1
echo "DRYRUN_DENSE_EXIT $?"
echo "files now: $(find . -type f | wc -l)"; tmux ls; echo "END $(date -Is)"
