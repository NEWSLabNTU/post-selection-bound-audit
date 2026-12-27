# 118, own folder, no study data: the entry's own digest gate main.code() on the special edition.
# treeS1 = treeE2 (tree E with D3 withdrawn) + the three derived files (member table, release
# binding, main with the compiled library in its member list). Then one-byte variants that must
# be refused. Short processes only; starts no run, touches no other user's work, no GPU.
set +e
cd /home/thsxw/k11_k6sim
date +%Y-%m-%dT%H:%M:%S%z
test -e treeS1 && { echo "treeS1 exists already"; exit 3; }
test -d treeE2 || { echo "treeE2 missing"; exit 4; }
DEV=cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35
MAIN=cl436_womd_reader_implementation/k31_cl1027/cl1257_main/main_candidate_CL1318.py
cp -r treeE2 treeS1
cp s1_dev35.tar.sha256 treeS1/$DEV.tar.sha256
cp s1_projection_bindings.py treeS1/$DEV/womdr/projection_bindings.py
cp s1_main.py treeS1/$MAIN
echo "== treeE2 against treeS1"; diff -rq treeE2 treeS1 | sed 's#cl436_womd_reader_implementation#cl436#g' | cut -c1-200
sha256sum treeS1/$DEV.tar.sha256 treeS1/$DEV/womdr/projection_bindings.py treeS1/$MAIN treeS1/$DEV/cl298/menu28.so | sed 's#treeS1/cl436_womd_reader_implementation/##'
for v in x y z b; do cp -r treeS1 treeS1$v; done
printf '\n' >> treeS1x/$DEV/cl298/cl240_core.py
printf '\0' >> treeS1y/$DEV/cl298/menu28.so
printf '\n' >> treeS1z/$DEV/womdr/draws.py
cp treeA/$DEV/womdr/projection_bindings.py treeS1b/$DEV/womdr/projection_bindings.py
PY=/home/thsxw/cl820/venv/bin/python
echo "== main.code() per tree"
for t in treeA treeE2 treeS1 treeS1x treeS1y treeS1z treeS1b; do
  CUDA_VISIBLE_DEVICES= PYTHONDONTWRITEBYTECODE=1 $PY -I -B code_check_01.py $t 2>&1 | tail -n 9 | cut -c1-420
done
echo "variants: x = one byte added to cl240_core.py, y = one byte added to menu28.so, z = one byte added to draws.py, b = release binding file of tree A put back"
pgrep -u "$(id -u)" -af 'k6groups_0|k6synth_01|k6fault_01' | cut -c1-140
cat /proc/loadavg
date +%Y-%m-%dT%H:%M:%S%z
exit 0
