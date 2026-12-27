nvidia-smi --query-gpu=index,memory.free --format=csv,noheader
P=/home/thsxw/mtr_eval_118_20261212/prod_r1
O=/home/thsxw/labdrive_home/mtr_formal/nuplan/eval_4090_checks_20261212
cd $P || exit 2
F="log/checks_gpu0_s08_w2/K4_PASS.txt log/checks_gpu0_s08_w2/K4_JUDGE.out log/checks_gpu0_s08_w2/cmp/K4c.json log/checks_gpu0_s08_w2/cmp/K4f.json log/checks_gpu1_s08_w2/cmp/K5.json log/checks_gpu1_s08_w2/cmp/K6a.json log/checks_gpu1_s08_w2/cmp/K6b.json log/checks_gpu1_s08_w2/cmp/K7.json diag_64_s08_w2/JUDGE_K6a.out diag_64_s08_w2/JUDGE_K6b.out diag_64k7_s08_a02/SUMMARY.json diag_64k7_s08_a02/report.1.out"
R=""; for j in gpu1_future128 gpu1_future1 gpu1_formal_off gpu1_cert_off gpu1_formal_perm gpu1_formal_batch64 gpu1_originals gpu0_formal_off gpu0_cert_off; do R="$R ${j}_s08/RESULT.json"; done
wc -c $F | tail -13; (cd $O; wc -c $R | tail -1)
# window names (64 hex) that are no digest would show here as a count per file
for f in $F; do echo "HEX $(grep -oE '"[0-9a-f]{64}"' $f | sort -u | wc -l) $f"; done
sha256sum $F | sed 's/^/SUM /'; (cd $O; sha256sum $R | sed 's/^/SUM /')
echo TAR_BEGIN; tar -czf - $F -C $O $R | xxd -p | tr -d '\n' | fold -w 4000; echo; echo TAR_END
