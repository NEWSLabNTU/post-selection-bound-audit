# 118, own folder, synthetic only: compile the one-thread vector distance and compare it byte for
# byte with the original distance under the timing interpreter (numpy 2.2.6).
cd /home/thsxw/k11_k6sim
mkdir c28
mkdir -p c28/cl1324_keyan10/dense c28/cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1328_dense c28/cl1328_keyan10/dense
ln -s /home/thsxw/k11_k6sim/treeA c28/cl1324_keyan10/dense/numeric_a02_r2
cp c28_compare28.py c28/cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1328_dense/compare28.py
cp c28_cl240_core.py c28/cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1328_dense/cl240_core.py
cp c28_menu28.c c28/cl1328_keyan10/dense/menu28.c
cp c28_test28_k11.py c28/cl1328_keyan10/dense/test28_k11.py
cd c28
gcc --version | head -n 1
gcc -O2 -mavx2 -ffp-contract=off -fopenmp -shared -fPIC cl1328_keyan10/dense/menu28.c -o cl1328_keyan10/dense/menu28.so -lm
sha256sum cl1328_keyan10/dense/menu28.c cl1328_keyan10/dense/menu28.so cl1328_keyan10/dense/test28_k11.py
grep -m1 -o 'avx512f' /proc/cpuinfo || echo "no avx512f"
/home/thsxw/cl820/venv/bin/python -I -B cl1328_keyan10/dense/test28_k11.py 2>&1 | tail -n 12
echo "test exit ${PIPESTATUS[0]}"
