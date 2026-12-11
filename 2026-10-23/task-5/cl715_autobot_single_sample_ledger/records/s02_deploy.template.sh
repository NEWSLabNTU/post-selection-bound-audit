# CL715 s02: deploy own scripts to a NEW dir on 241 and run the CPU-only self-tests (no GPU, no model, no truth).
# Margin for the df gate: the B ledgers (xy30) are ~2.7 GB per seed by the tool's own estimate (1,688,922 actions x 1,603 B),
# ~8.1 GB for three seeds plus ~14 MB of comparison output each; 100 GB is reserved.
nvidia-smi
date -Iseconds
D=/home/thsxw/cl131/cl715_batch_shape
df -B1 /home
avail=$(df -B1 --output=avail /home | tail -1)
[ "$avail" -ge 100000000000 ] || { echo "STOP: /home free below 100 GB"; exit 5; }
test -e $D && { echo "STOP: $D exists"; exit 3; }
mkdir -p $D/code $D/out $D/work/mpl
cat <<'B64' | base64 -d > $D/code.tar
__B64__
B64
sha256sum $D/code.tar
tar -xf $D/code.tar -C $D/code
cd $D/code && sha256sum *.py
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
C2=/home/thsxw/cl131/formal_s20261007
export MPLCONFIGDIR=$D/work/mpl CUDA_VISIBLE_DEVICES=
$PY -B cl715_selftest.py numpy $D/out/selftest_numpy.json; echo "selftest_numpy rc=$?"
PYTHONPATH=$C2/code $PY -B cl715_selftest.py ledger $D/out/selftest_ledger.json $C2/ledger $D/selftest_ledger; echo "selftest_ledger rc=$?"
PYTHONPATH=$C2/code $PY -B cl715_make_lists.py $C2/cache_v2 $D/out/first50.txt $D/out/counts.json; echo "lists rc=$?"
sha256sum $D/out/*
du -sb $D
find $D -maxdepth 2 | sort
date -Iseconds
echo "=== end"
