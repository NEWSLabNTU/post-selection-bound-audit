# 118, own folder, synthetic only: assemble timing tree C from tree B, then run the 300-window
# probe under it and compare its result cells with the tree B probe (record probe118_02).
set -o pipefail
cd /home/thsxw/k11_k6sim
cp -r treeB treeC
D=treeC/cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/cl298
cp c_cl240_core.py $D/cl240_core.py
cp c28/cl1328_keyan10/dense/menu28.so $D/menu28.so
cp c28/cl1328_keyan10/dense/menu28.c $D/menu28.c
cp c_main.py treeC/cl436_womd_reader_implementation/k31_cl1027/cl1257_main/main_candidate_CL1318.py
sha256sum $D/cl240_core.py $D/menu28.so treeC/cl436_womd_reader_implementation/k31_cl1027/cl1257_main/main_candidate_CL1318.py
diff -rq treeB treeC || true
PY=/home/thsxw/cl820/venv/bin/python
$PY -I -B mkprobe.py treeC probeC 300 54100 160
$PY -I -B k6synth_01.py probeC runs/probeC_01.jsonl 300 160 1280 2100 46 2>&1 | grep -E '"event": "(group|memory|end)"|Traceback|Error' | cut -c1-2600
echo "probe exit ${PIPESTATUS[0]}"
for f in probeB_02 probeC_01; do echo "$f cells $(grep -c '"cells"' runs/$f.jsonl) $(grep '"cells"' runs/$f.jsonl | sha256sum)"; done
