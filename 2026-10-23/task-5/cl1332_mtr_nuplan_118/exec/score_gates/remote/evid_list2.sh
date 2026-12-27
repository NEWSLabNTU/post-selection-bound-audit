nvidia-smi --query-gpu=index,memory.free --format=csv,noheader
cd /home/thsxw/mtr_eval_118_20261212/prod_r1/score_gates_r2
cat index_formal_s06.out index_formal_s07.out receipts_s06.out receipts_s07.out | cut -c1-400
ls view bundle local_r1 cause_r1 near_r1 | head -60
sha256sum bundle/*/cl807_forward.py bundle/*/wfledger/ledger.py bundle/cl807_forward.py bundle/wfledger/ledger.py 2>/dev/null
cat cause_r1/cause_s06/SUMMARY.json; echo; cat near_r1/f2_s06/SUMMARY.json; echo; cat near_r1/geo/SUMMARY.json; echo
cat packing_s06/RECEIPT.json; echo
echo EL_END
