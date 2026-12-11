B=/home/thsxw/cl131/cl308_womd_noise_w1
ls $B; ls $B/code 2>/dev/null | head -20
sha256sum $B/code/cl308_common.py $B/code/sandbox.sh 2>/dev/null
grep -n "^SEEDS\|^LEDGER_SHA\|^CHECKPOINT\|^TRAIN_CONFIG\|^ALL_SEED_SLOTS" $B/code/cl308_common.py 2>/dev/null
for p in N1/a0 N1b/a3 N2/a1; do echo "$p launches=$(wc -l < $B/work/data/20261006/$p/LAUNCHES.jsonl) runs=$(wc -l < $B/work/data/20261006/$p/RUNS.jsonl)"; done
