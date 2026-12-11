nvidia-smi -L
set -e
S=/home/thsxw/cl464/src/UniTraj_dea7c744_worker_patch
T=/home/thsxw/cl464/src_patched/UniTraj_dea7c744_worker_patch
F=unitraj/models/wayformer/wayformer.py
test ! -e $T
mkdir -p /home/thsxw/cl464/src_patched
cp -a $S $T
echo "--- before"; sha256sum $S/$F $T/$F; sed -n 156p $T/$F
sed -i '156s/out_dists\.detach()\.cpu()\.numpy()/out_dists.detach().float().cpu().numpy()/' $T/$F
echo "--- after"; sha256sum $S/$F $T/$F; sed -n 156p $T/$F
diff $S/$F $T/$F || true
echo "--- whole-tree diff (names only)"; diff -rq $S $T || true
