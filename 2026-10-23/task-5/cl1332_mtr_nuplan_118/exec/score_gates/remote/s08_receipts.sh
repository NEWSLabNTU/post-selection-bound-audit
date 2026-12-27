nvidia-smi --query-gpu=index,uuid,memory.free,memory.used,utilization.gpu --format=csv,noheader
date -Is
P=/home/thsxw/mtr_eval_118_20261212/prod_r1
O=/home/thsxw/labdrive_home/mtr_formal/nuplan/eval_4090_checks_20261212
L=/home/thsxw/labdrive_home/mtr_formal/nuplan/ledgers_4090_20261212
cd $P
echo "== logs"; ls log | grep s08; ls log/checks_gpu1_s08_w2 log/checks_gpu0_s08_w2 log/checks_gpu1_s08_w2/cmp log/checks_gpu0_s08_w2/cmp | cut -c1-120
echo "== diag"; ls diag_64_s08_w2
echo "== K4 file"; cat log/checks_gpu0_s08_w2/K4_PASS.txt; cat log/checks_gpu0_s08_w2/K4_JUDGE.out
echo "== digests"
sha256sum log/checks_gpu0_s08_w2/K4_PASS.txt log/checks_gpu0_s08_w2/K4_JUDGE.out log/checks_gpu0_s08_w2/cmp/*.json log/checks_gpu1_s08_w2/cmp/*.json diag_64_s08_w2/JUDGE_*.out diag_64_s08_w2/DIAG64_*.json diag_64_s08_w2/PROFILE_K*.json diag_64k7_s08_a02/SUMMARY.json
for j in gpu1_future128 gpu1_future1 gpu1_formal_off gpu1_cert_off gpu1_formal_perm gpu1_formal_batch64 gpu1_originals gpu0_formal_off gpu0_cert_off; do sha256sum $O/${j}_s08/RESULT.json; done
echo "== production not started"
for k in prod_formal_s08 prod_certificate_s08; do for f in $L/$k ctl/$k release/$k.json spool/$k; do [ -e $f ] && echo "EXISTS $f" || echo "ABSENT $f"; done; done
ls -d jobs/prod_s08_gpu1 log/prod_s08_gpu1 full_compare_s08 cause_full_s08 2>&1 | cut -c1-160
echo "== room"; df -BG --output=avail,target $L $P | tail -2; awk '/^MemAvailable:/{printf "mem GiB %d\n", $2/1048576}' /proc/meminfo
sha256sum tools/ledger_4090_s08_pc.py payload/EVAL_08_118_GPU1.json payload/EVAL_08_118_GPU0.json ../payload/WEIGHTS_08_E40.json ../payload/A1_DERIVED_FROM_06_SEED08.json
ls -l --time-style=long-iso ckpt_s08_local
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader
echo RECEIPTS_END
