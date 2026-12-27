nvidia-smi --query-gpu=index,memory.free,memory.used,utilization.gpu --format=csv,noheader
# read only: wait up to 100 minutes for the end line of the diagnosis step, then print what read_checks_s08.sh prints
for i in $(seq 1 600); do grep -q DIAG_ALL_END /home/thsxw/mtr_eval_118_20261212/prod_r1/diag_64_s08_w2/RUN.log 2>/dev/null && break; sleep 10; done
# read only: state of the checks of seed 08, then the lines judge08.py reads.  Aggregates only, no window names.
P=/home/thsxw/mtr_eval_118_20261212/prod_r1
O=/home/thsxw/labdrive_home/mtr_formal/nuplan/eval_4090_checks_20261212
PY=/home/thsxw/cl820/cl823/venv/bin/python
S=checks_gpu1_s08_w2
OLD=checks_gpu1_s08
D=$P/diag_64_s08_w2
date -Is
echo "== chain"; cat $P/log/$S/chain.log
test -f $P/log/$S/CHAIN_DONE && echo CHAIN_DONE
echo "== last progress"; for f in $P/log/$S/*.out; do grep -h '"event": "progress"\|"event": "card"' "$f" | tail -n 1 | cut -c1-300; done
echo "== diagnosis"; cat $D/RUN.log 2>/dev/null
grep -h '"event": "pass"\|^DIAG64_DONE' $D/DIAG_*.out 2>/dev/null
for k in K6b K5 K6a; do if [ -f $D/JUDGE_$k.out ]; then echo "-- JUDGE $k"; cat $D/JUDGE_$k.out; fi; done
echo "== errors"; for f in $P/log/$S/*.err $P/log/$S/cmp/*.err $D/PROFILE_*.err; do if [ -s "$f" ]; then echo "ERR $f $(wc -c < $f) bytes"; tail -n 1 "$f" | cut -c1-200; fi; done
echo "== judge08 lines"
grep -h '^RESULT ' $P/log/$S/*.out
for i in 3 5 6 7; do grep -h '^RESULT ' $P/log/$OLD/$i.out; done
grep -h '^CMP ' $P/log/$S/cmp/*.out $P/log/$OLD/K7.out 2>/dev/null
$PY -B $P/tools/print_heads.py $O | grep '_s08"'
echo "== digests of the ledgers"
for n in cert_off formal_batch64 formal_off formal_perm future128 future1 originals; do sha256sum $O/gpu1_${n}_s08/RESULT.json $O/gpu1_${n}_s08/HEADER.json 2>/dev/null | sed "s#$O/##"; done
echo "== processes"; ps -u thsxw -o pid,etime,args | grep '[c]hain_checks_s08\|[r]un_diag_s08\|[l]edger_4090_s08_pc.py supervise\|[d]iag_float64_s08\|[g]ap_profile' | cut -c1-150
echo "== two-card control"; cat $P/log/checks_gpu0_s08_w2/chain.log $P/log/checks_gpu0_s08_w2/K4_JUDGE.out 2>/dev/null; grep -h "^RESULT \|^CMP " $P/log/checks_gpu0_s08_w2/*.out $P/log/checks_gpu0_s08_w2/cmp/*.out 2>/dev/null | sed "s/^/GPU0 /"
echo READ_END
