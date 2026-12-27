set -u
P=/home/thsxw/mtr_eval_118_20261212/prod_r1
E=/home/thsxw/mtr_eval_118_20261212
W=$(cd "$(dirname "$0")" && pwd)
L=/home/thsxw/labdrive_home/mtr_formal/nuplan/ledgers_4090_20261212
IN=/home/thsxw/labdrive_home/mtr_formal/nuplan/dev_input_20261212
PY=/home/thsxw/cl820/cl823/venv/bin/python
CARD=GPU-911e7491-9515-5b40-860a-2a3e24c60be8
WL=9f42cd5859dbb137eee35a75ce68f9ff6f0a2d90a4201452594b32a3429ea931
OS=f24504915c7e316937a41d7c9450a6c74de3d9ad0c16acd906c77f45d2ad39d6
CS=7f5ba0c4f391312b862e34e53a885e9d707e7a82efe6b1038bde8a2619ebd90d
cd "$W"
envv() { echo "CUBLAS_WORKSPACE_CONFIG=:4096:8 CUDA_DEVICE_ORDER=PCI_BUS_ID PYTHONHASHSEED=202610$1 PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True HOME=$E/home TMPDIR=$E/tmp XDG_CACHE_HOME=$E/cache MPLCONFIGDIR=$E/cache TORCH_HOME=$E/cache OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 WANDB_MODE=disabled PYTHONDONTWRITEBYTECODE=1"; }
bind() {
  case $1 in
    06) F=ed2d0e906540879b453f2f38730cbbe1483909988a154afd9efa12f5cdc57d10; C=9de87ca7cb457f57824ccbff4b8968b5d4ab95a049d72277c5783442cf2597c8
        PG=$P/tools/ledger_4090_r2.py; PS=6bcf1ea2594c0a972611db50c0c867cec08b0ea86c106f216b936a7f9f43d86e
        J=$P/jobs/checks_gpu1/gpu1_cert_off_s06.json; JS=caceea624ada5202ac048efac40a7f6bab20d540462d265af012f635a471cdd8;;
    07) F=3041d2afab8b45cd68b08a0a21fe61919736062f63debda9fdc9aed239b28c15; C=387ac43b8ed28530978189e33acb4234a73fedcf14514d1815921794c624ebcf
        PG=$P/tools/ledger_4090_s07_pc.py; PS=9a565d5a47d2df677bbb09a79443405e42882cbbb2b89d489573889ca4decd79
        J=$P/jobs/checks_gpu1_s07/gpu1_cert_off_s07.json; JS=25e295fc43458347431c3b67a74c24a7a7baa26deee12978760303f16c2da276;;
  esac
}
say() { echo "$(date -Is) $*"; }
rank() { bind $1; env $(envv $1) CUDA_VISIBLE_DEVICES= $PY -B gate_evidence_mtr.py rank --windows $IN/WINDOWS.jsonl --windows-sha $WL --inputs $IN/windows --ledger $L/prod_formal_s$1 --ledger-sha $F --workers $2 --limit $3 --out $4 > $4.out 2> $4.err; }
b10() { bind $1; echo "$PS  $PG" | sha256sum -c --quiet && env $(envv $1) CUDA_VISIBLE_DEVICES=$CARD $PY -B gate_evidence_mtr.py b10 --program $PG --job $J --job-sha $JS --orders B10_ORDERS.json --orders-sha $OS --cert $L/prod_certificate_s$1 --cert-sha $C --workers $2 --limit $3 --out $4 > $4.out 2> $4.err; }
index() { bind $1; S=$F; [ $2 = certificate ] && S=$C; mkdir -p view/prod_$2_s$1
  for x in w HEADER.json LEDGER.jsonl; do ln -s $L/prod_$2_s$1/$x view/prod_$2_s$1/$x; done
  env $(envv $1) CUDA_VISIBLE_DEVICES= PYTHONPATH=$W/bundle $PY -B bundle/index_mtr_ledger.py view/prod_$2_s$1 $S $2 $W/cache $CS > index_$2_s$1.out 2> index_$2_s$1.err; }
packing() { env $(envv $1) CUDA_VISIBLE_DEVICES= PYTHONPATH=$W/bundle $PY -B bundle/compare_packing.py view/prod_formal_s$1/index $2 view/prod_certificate_s$1/index $3 $W/packing_s$1 > packing_s$1.out 2> packing_s$1.err; }

FREE=$(nvidia-smi -i $CARD --query-gpu=memory.free --format=csv,noheader,nounits)
say "card free $FREE MiB"
rank 06 4 8 smoke_rank_06 & R=$!
b10 06 1 1 smoke_b10_06 & G=$!
wait $R; say "smoke rank rc $? $(tail -c 700 smoke_rank_06.out) $(tail -n 2 smoke_rank_06.err)"
wait $G; say "smoke b10 rc $? $(tail -c 1500 smoke_b10_06.out) $(tail -n 3 smoke_b10_06.err)"
grep -q '"status": "pass"' smoke_rank_06.out && grep -q '"status": "\(pass\|over_line\)"' smoke_b10_06.out || { say "SMOKE_FAILED, chain ends"; exit 3; }
for s in 06 07; do for k in formal certificate; do index $s $k & done; done
rank 06 10 0 rank_s06.json & R6=$!
rank 07 10 0 rank_s07.json & R7=$!
( for s in 06 07; do
    FREE=$(nvidia-smi -i $CARD --query-gpu=memory.free --format=csv,noheader,nounits)
    if [ "$FREE" -lt 9216 ]; then say "b10 $s not started: card free $FREE MiB"; continue; fi
    say "b10 $s start, card free $FREE MiB"; b10 $s 8 0 b10_s$s; say "b10 $s rc $?"
  done ) & G=$!
wait $R6; say "rank 06 rc $?"
wait $R7; say "rank 07 rc $?"
wait $G
wait
for f in index_*.out index_*.err; do say "$f $(tail -n 1 $f)"; done
ID() { sed -n 's/^INDEX \([0-9a-f]*\) .*/\1/p' index_$1_s$2.out; }
packing 06 "$(ID formal 06)" "$(ID certificate 06)" & A=$!
packing 07 "$(ID formal 07)" "$(ID certificate 07)" & Z=$!
for s in 06 07; do
  env $(envv $s) CUDA_VISIBLE_DEVICES= $PY -B make_receipts_mtr.py $W/bundle view/prod_formal_s$s/index "$(ID formal $s)" rank_s$s.json b10_s$s receipts_s$s > receipts_s$s.out 2>&1
  say "receipts $s rc $? $(tail -n 1 receipts_s$s.out)"
done
wait $A; say "packing 06 rc $? $(tail -n 1 packing_s06.out) $(tail -n 1 packing_s06.err)"
wait $Z; say "packing 07 rc $? $(tail -n 1 packing_s07.out) $(tail -n 1 packing_s07.err)"
say CHAIN_END
