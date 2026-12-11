# CL715 supplement 01 s12: deploy the K scripts to a NEW dir on 241, run the K self-test (CPU only), and record the digests of every
# stored, label-derived file the K runs will read (no content printed except digests and sizes).
date -Iseconds
D=/home/thsxw/cl131/cl715_batch_shape
B=/home/thsxw/cl131
test -e $D/code_supp01 && { echo "STOP: $D/code_supp01 exists"; exit 3; }
mkdir -p $D/code_supp01 $D/out_supp01
cat <<'B64' | base64 -d > $D/code_supp01.tar
__B64__
B64
sha256sum $D/code_supp01.tar
tar -xf $D/code_supp01.tar -C $D/code_supp01
cd $D/code_supp01 && sha256sum *.py
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
export CUDA_VISIBLE_DEVICES= MPLCONFIGDIR=$D/work/mpl
$PY -B cl715_k_selftest.py $D/out_supp01/k_selftest.json; echo "k_selftest rc=$?"
echo "==== stored inputs of the K runs (digests, sizes)"
for f in $B/cl151_scoring/out/actions.csv $B/cl151_scoring/out/windows.csv \
         $B/formal_s20261008/cl167/scoring/out/actions.csv $B/formal_s20261008/cl167/scoring/out/windows.csv \
         $B/formal_s20261006/cl182/scoring/out/actions.csv $B/formal_s20261006/cl182/scoring/out/windows.csv \
         $B/cl152_desc/out/T1_B1.csv $B/formal_s20261008/cl167/desc/out/T1_B1.csv $B/formal_s20261006/cl182/desc/out/T1_B1.csv \
         $B/policy_real_cl231/runs/own/report_P7.json \
         $B/policy_real_cl231/runs/own/actions/G_direct_s20261006.csv $B/policy_real_cl231/runs/own/actions/G_direct_s20261007.csv \
         $B/policy_real_cl231/runs/own/actions/G_direct_s20261008.csv $B/policy_real_cl231/runs/own/actions/H_cv_s20261006.csv \
         $B/policy_real_cl231/runs/own/actions/H_cv_s20261007.csv $B/policy_real_cl231/runs/own/actions/H_cv_s20261008.csv \
         $B/policy_real_cl231/runs/own/actions/P_del_s20261006.csv $B/policy_real_cl231/runs/own/actions/P_del_s20261007.csv \
         $B/policy_real_cl231/runs/own/actions/P_del_s20261008.csv; do
  echo "$(sha256sum $f | cut -d' ' -f1)  $(stat -c %s $f)  $f"
done
cat $D/b/chain.rc
date -Iseconds
echo "=== end"
