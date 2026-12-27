nvidia-smi --query-gpu=index,memory.used,memory.free,utilization.gpu --format=csv,noheader
# CL1180 section 3 item 2 on 243: S0 rows of the three formal NDPNet ledgers to small files, in tmux cl1180_s0; 07 first (/home), then 06 and 08 (/mnt/disk1). Ledgers opened read-only. Writes only under J.
set -eu
A=/mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203; B=${A}_s08_20261211; H=/home/thsxw/ndpnet_densetnt_evalprep_20261203_s07_20261210; J=/mnt/disk1/thsxw/cl1180_ndpnet_n1zero243; R=/mnt/disk1/thsxw/cl1167_ndpnet_repeat243
test -e "$J/s0" && { echo REFUSED_exists; exit 1; }
grep -c "FORMAL_EXIT 20261006 p2 0" $R/job.log; mkdir -p "$J/s0" "$J/code_s0" "$J/tmp"; cd "$J/code_s0"
base64 -d > extract_s0.py <<'B64'
@@B64:code/extract_s0.py@@
B64
sha256sum extract_s0.py
cat > run_s0.sh <<'SH'
set -u
A=/mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203; B=${A}_s08_20261211; H=/home/thsxw/ndpnet_densetnt_evalprep_20261203_s07_20261210; J=/mnt/disk1/thsxw/cl1180_ndpnet_n1zero243
export CUDA_VISIBLE_DEVICES= TMPDIR="$J/tmp" OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
x() { nice -n 10 $A/venv/bin/python -B $J/code_s0/extract_s0.py "$@" $J/s0; echo "$(date -Is) EXIT $1 $?"; }
x 20261007 $H/ledger_ndpnet_20261007 2d76c56ab7caee4bb34e91ec1c8f1c464432f41df9c0a7f830d398cbc4140f96 $A/native_v1/windows.jsonl 6bfadb0329ab2de0f7bb7417088b9bb65935e6c862760f9ae531cf6b12e33f8e
x 20261006 $A/ledger_ndpnet_20261006 c40360c86bda6c5d31efcc179f14af00b241176af9c2725c90bd0362ec265dd9 $A/native_v1/windows.jsonl acf535295ab8535c826174e8bffb4393de57e02eaf60b7c045c273d4f0ef534b
x 20261008 $B/ledger_ndpnet_20261008 3a19ff0f93e96840f3e074bbba69da40d1b88de57adfc728c8cfe50dca4d1dfb $A/native_v1/windows.jsonl 91260117e385fa9890dec66427989df4972b29407c3b026cec5db7ed03477d17
echo "$(date -Is) S0_END"
SH
tmux new-session -d -s cl1180_s0 "bash $J/code_s0/run_s0.sh >> $J/s0/extract.log 2>&1"; sleep 5; tmux ls; cat $J/s0/extract.log
