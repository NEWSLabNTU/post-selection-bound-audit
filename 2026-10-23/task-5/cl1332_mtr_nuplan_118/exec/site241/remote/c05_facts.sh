nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
D=/home/thsxw/cl829_mtr_dev_input_20261212/all_01
ls $D | head; cut -c1-900 $D/RECEIPT.json; echo; sha256sum $D/WINDOWS.jsonl $D/RECEIPT.json
head -c 300 $D/WINDOWS.jsonl; echo
F=/home/thsxw/cl788/wayformer_nuplan_policy31_bind_20261211
ls -la $F/features; sha256sum $F/folds.csv $F/features/MANIFEST.json; head -2 $F/features/eval_windows.csv
stat -c '%h %a %U %n' /home/thsxw/cl829_mtr_scoring/ledgers_20261225/prod_formal_s06/LEDGER.jsonl
cat /home/thsxw/cl829_mtr_scoring/site_20261225/index_all.log | tail -4
tail -n 1 /home/thsxw/cl829_mtr_scoring/site_20261225/copy.log
echo C05_END
