nice -n 19 nvidia-smi --query-gpu=uuid --format=csv,noheader
set -eu
export CUDA_VISIBLE_DEVICES='' PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
exec nice -n 19 bash --noprofile --norc -s <<'CL1169_SCRIPT'
set -eu
date -Is
W=/mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203
X=/mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203/cl1169_recv_export
echo 'Expected export target new; source digests per CL1118; disk >=100000000000 B'
if test -e "$X" || test -L "$X"; then echo ALREADY_EXISTS; else echo ABSENT; fi
df -B1 --output=source,avail "$W"
command -v tmux
command -v python3
"$W/venv/bin/python" -B -c 'import sys,numpy,sqlite3,os; print(sys.version,numpy.__version__,sqlite3.sqlite_version,os.nice(0))'
sha256sum "$W/entry/shared_actions.py" "$W/entry/readback_ledger.py"
cat "$W/entry/shared_actions.py"
for p in "$W/ledger_ndpnet_20261006" "$HOME/ndpnet_densetnt_evalprep_20261203_s07_20261210/ledger_ndpnet_20261007" "${W}_s08_20261211/ledger_ndpnet_20261008"; do
stat -c '%s %n' "$p/predictions.sqlite"; sha256sum "$p/receipt.json"
done
CL1169_SCRIPT
