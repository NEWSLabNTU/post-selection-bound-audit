nvidia-smi --query-gpu=index,memory.free --format=csv,noheader
cd /home/thsxw/mtr_eval_118_20261212/prod_r1
for f in original32.1.npz formula64.1.npz formula32.1.npz; do sha256sum diag_64k7_s08_a01/$f diag_64k7_s08_a02/$f; done
ls -la diag_64k7_s08_a02 | grep SUMMARY; sha256sum diag_64k7_s08_a02/*.json
ps -u thsxw -o pid,etime,args | grep "mtr_eval_118_20261212" | grep -v grep | cut -c1-160
echo K7TWO_END
