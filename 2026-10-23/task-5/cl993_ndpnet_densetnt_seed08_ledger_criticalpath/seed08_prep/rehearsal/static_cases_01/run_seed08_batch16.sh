set -eu
# NDPNet seed 20261008 runner on 118 GPU1. Same as two_seed_launcher/run_serial.sh (ee6905c0...) except:
# GPU1 by UUID instead of GPU0; TMPDIR and caches private under the output root; one seed. Started by ndp08_waiter.py.
R=/home/thsxw/ndpnet_womd_prep_20261202
PY=/home/thsxw/cl820/cl823/venv/bin/python
L="$R/two_seed_launcher"
STORE=/mnt/renegade/thsxw/ndpnet_womd_prep_20261202/store
OUT=$1
C=$2
shift 2
cd "$R"
mkdir -p "$OUT/tmp" "$OUT/cache/torch" "$OUT/cache/mpl"
export TMPDIR="$OUT/tmp" XDG_CACHE_HOME="$OUT/cache" TORCH_HOME="$OUT/cache/torch" MPLCONFIGDIR="$OUT/cache/mpl" PYTHONPATH="$R/deps" PYTHONDONTWRITEBYTECODE=1
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
export CUDA_VISIBLE_DEVICES=GPU-911e7491-9515-5b40-860a-2a3e24c60be8
for seed do
    echo "BEGIN_SEED $seed $(date --iso-8601=seconds)"
    "$PY" -u "$L/train_seed.py" "$STORE" "$C" "$seed" "$OUT/$seed" --batch-size 16 --accumulate 4 --workers 2 --accelerator gpu >"$OUT/$seed.log" 2>&1 &
    child=$!
    echo "$child" >"$OUT/$seed.pid"
    if wait "$child"; then
        "$PY" -u "$L/train_seed.py" verify "$OUT/$seed"
    else
        code=$?
        echo "FAILED_SEED $seed $code"
        exit "$code"
    fi
done
