nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader
# Read-only: what the shared NDPNet tmp/cache hold (to decide whether seed 08 can use private, empty ones), CPU count
# without the OMP_NUM_THREADS override of the transport (nproc honours it), and the deps import paths. Writes nothing.
echo "=== time $(date --iso-8601=seconds)"; echo "nproc --all $(nproc --all)"; grep -c ^processor /proc/cpuinfo
R=/home/thsxw/ndpnet_womd_prep_20261202
for d in "$R/cache" "$R/tmp"; do echo "=== $d"; du -sb "$d"; find "$d" -maxdepth 3 -printf '%y %s %TY-%Tm-%Td_%TH:%TM %p\n' | head -40; echo "entries $(find "$d" | wc -l)"; done
echo "=== env of the running NDPNet 07 trainer"; tr '\0' '\n' < /proc/4026837/environ | grep -E '^(TMPDIR|XDG_CACHE_HOME|TORCH_HOME|MPLCONFIGDIR|PYTHONPATH|CUDA_VISIBLE_DEVICES|CUDA_CACHE_PATH|HOME)=' || true
ls -la "$HOME/.nv" 2>/dev/null | head -5; du -sb "$HOME/.nv/ComputeCache" 2>/dev/null
