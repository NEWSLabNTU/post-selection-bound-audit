nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader
set -eu
P=/home/thsxw/mtr_eval_118_20261212/prod_r1
CARD=GPU-911e7491-9515-5b40-860a-2a3e24c60be8
date -Is
APPS=$(nvidia-smi -i $CARD --query-compute-apps=pid --format=csv,noheader)
echo "CARD_APPS [$APPS]"
test -z "$APPS"
test ! -e $P/log/prod_s06_gpu1
cd $P
sha256sum -c --quiet SUMS.sha256 && echo PACKAGE_OK
df -BG --output=avail /home/thsxw/labdrive_home $P
mkdir -p $P/release $P/log/prod_s06_gpu1
mkdir $P/jobs/prod_s06_gpu1
test ! -e $P/jobs/prod_s06_gpu1/ORDER.txt
cat > $P/jobs/prod_s06_gpu1/ORDER.txt <<'EOF_0'
prod_formal_s06 5b5df7aa1ac101d9fccd70902bf6077ca9667d07002c58bf151417bdb75e8f06 7a21ebc900d823465db1ca8b9748754092f5619222f19ad313498cdf7efba4aa
prod_certificate_s06 357fd910a195f742b03536760add5edfcdb741e07edb708bf57c0925d76423ed 2e42eacd7ea78d0a8406faef1c29c2c8abd705a8239be3916886b1016ba0ff01
EOF_0
echo '65c5f2ba5996f7fab707f393a8f10c8ebc97ea4164aa6f6b0c877524b964a143  jobs/prod_s06_gpu1/ORDER.txt' | sha256sum -c
test ! -e $P/jobs/prod_s06_gpu1/prod_certificate_s06.json
cat > $P/jobs/prod_s06_gpu1/prod_certificate_s06.json <<'EOF_1'
{
 "batch": 1,
 "build_module": "formal_model_118",
 "checkpoint_sha256": "d9e2072724b38cfa60d8e09f66b83d848a566330365f6f08d28764d5880338bb",
 "ctl": "/home/thsxw/mtr_eval_118_20261212/prod_r1/ctl/prod_certificate_s06",
 "entry_dir": "/home/thsxw/mtr_formal_118/smoke_v1/entry",
 "formal_config": "/home/thsxw/mtr_eval_118_20261212/prod_r1/payload/EVAL_FORMAL_118_GPU1.json",
 "formal_config_sha256": "d0373c3cc703d9b4bb5bb94881fe95c037cbc3a283035169a791b483ef2745a0",
 "gpu_name": "NVIDIA GeForce RTX 4090",
 "gpu_uuid": "GPU-911e7491-9515-5b40-860a-2a3e24c60be8",
 "input_producer": "build_dev_inputs.py 5287d048, 241 all_01",
 "inputs_root": "/home/thsxw/labdrive_home/mtr_formal/nuplan/dev_input_20261212/windows",
 "kind": "ledger",
 "lab_drive_wait_s": 1800,
 "lineage": "/home/thsxw/mtr_eval_118_20261212/payload/WEIGHTS_06_E40.json",
 "local_free_min": 40000000000,
 "mode": "real",
 "name": "prod_certificate_s06",
 "order": "natural",
 "out": "/home/thsxw/labdrive_home/mtr_formal/nuplan/ledgers_4090_20261212/prod_certificate_s06",
 "out_free_min": 500000000000,
 "packing": "certificate",
 "purpose": "production",
 "r4_dir": "/home/thsxw/mtr_eval_118_20261212/tree/label_free_entry/throughput",
 "release": "/home/thsxw/mtr_eval_118_20261212/prod_r1/release/prod_certificate_s06.json",
 "schema": "cl829-mtr-ledger-job-v1",
 "seed": 20261006,
 "selection": "all",
 "spool": "/home/thsxw/mtr_eval_118_20261212/prod_r1/spool/prod_certificate_s06",
 "status_s": 300,
 "strict": false,
 "tools_dir": "/home/thsxw/mtr_eval_118_20261212/tools",
 "windows_jsonl": "/home/thsxw/labdrive_home/mtr_formal/nuplan/dev_input_20261212/WINDOWS.jsonl",
 "windows_jsonl_sha256": "9f42cd5859dbb137eee35a75ce68f9ff6f0a2d90a4201452594b32a3429ea931",
 "windows_total": 2915,
 "workers": 8
}
EOF_1
echo '357fd910a195f742b03536760add5edfcdb741e07edb708bf57c0925d76423ed  jobs/prod_s06_gpu1/prod_certificate_s06.json' | sha256sum -c
test ! -e $P/jobs/prod_s06_gpu1/prod_formal_s06.json
cat > $P/jobs/prod_s06_gpu1/prod_formal_s06.json <<'EOF_2'
{
 "batch": 128,
 "build_module": "formal_model_118",
 "checkpoint_sha256": "d9e2072724b38cfa60d8e09f66b83d848a566330365f6f08d28764d5880338bb",
 "ctl": "/home/thsxw/mtr_eval_118_20261212/prod_r1/ctl/prod_formal_s06",
 "entry_dir": "/home/thsxw/mtr_formal_118/smoke_v1/entry",
 "formal_config": "/home/thsxw/mtr_eval_118_20261212/prod_r1/payload/EVAL_FORMAL_118_GPU1.json",
 "formal_config_sha256": "d0373c3cc703d9b4bb5bb94881fe95c037cbc3a283035169a791b483ef2745a0",
 "gpu_name": "NVIDIA GeForce RTX 4090",
 "gpu_uuid": "GPU-911e7491-9515-5b40-860a-2a3e24c60be8",
 "input_producer": "build_dev_inputs.py 5287d048, 241 all_01",
 "inputs_root": "/home/thsxw/labdrive_home/mtr_formal/nuplan/dev_input_20261212/windows",
 "kind": "ledger",
 "lab_drive_wait_s": 1800,
 "lineage": "/home/thsxw/mtr_eval_118_20261212/payload/WEIGHTS_06_E40.json",
 "local_free_min": 40000000000,
 "mode": "real",
 "name": "prod_formal_s06",
 "order": "natural",
 "out": "/home/thsxw/labdrive_home/mtr_formal/nuplan/ledgers_4090_20261212/prod_formal_s06",
 "out_free_min": 500000000000,
 "packing": "formal",
 "purpose": "production",
 "r4_dir": "/home/thsxw/mtr_eval_118_20261212/tree/label_free_entry/throughput",
 "release": "/home/thsxw/mtr_eval_118_20261212/prod_r1/release/prod_formal_s06.json",
 "schema": "cl829-mtr-ledger-job-v1",
 "seed": 20261006,
 "selection": "all",
 "spool": "/home/thsxw/mtr_eval_118_20261212/prod_r1/spool/prod_formal_s06",
 "status_s": 300,
 "strict": false,
 "tools_dir": "/home/thsxw/mtr_eval_118_20261212/tools",
 "windows_jsonl": "/home/thsxw/labdrive_home/mtr_formal/nuplan/dev_input_20261212/WINDOWS.jsonl",
 "windows_jsonl_sha256": "9f42cd5859dbb137eee35a75ce68f9ff6f0a2d90a4201452594b32a3429ea931",
 "windows_total": 2915,
 "workers": 3
}
EOF_2
echo '5b5df7aa1ac101d9fccd70902bf6077ca9667d07002c58bf151417bdb75e8f06  jobs/prod_s06_gpu1/prod_formal_s06.json' | sha256sum -c
test ! -e $P/release/prod_certificate_s06.json
cat > $P/release/prod_certificate_s06.json <<'EOF_3'
{
 "job_core_sha256": "2e42eacd7ea78d0a8406faef1c29c2c8abd705a8239be3916886b1016ba0ff01",
 "release_doc_sha256": "5f4bbc7c3e8237d1bed07bce04c2fc4cc592dc727a4585bfbcd4d4f14222170b",
 "schema": "cl829-mtr-ledger-release-v1",
 "seed": 20261006
}
EOF_3
echo '5651c164f0e8c25c2644025084017ec61789c9fa6bc06643ea511fd46d0f6814  release/prod_certificate_s06.json' | sha256sum -c
test ! -e $P/release/prod_formal_s06.json
cat > $P/release/prod_formal_s06.json <<'EOF_4'
{
 "job_core_sha256": "7a21ebc900d823465db1ca8b9748754092f5619222f19ad313498cdf7efba4aa",
 "release_doc_sha256": "5f4bbc7c3e8237d1bed07bce04c2fc4cc592dc727a4585bfbcd4d4f14222170b",
 "schema": "cl829-mtr-ledger-release-v1",
 "seed": 20261006
}
EOF_4
echo '2a874f7535a1f584cdadb378a490bb1387804786515d7a6f5941f080bc324954  release/prod_formal_s06.json' | sha256sum -c
test ! -e $P/tools/chain_prod.sh
cat > $P/tools/chain_prod.sh <<'EOF_5'
# usage: bash chain_prod.sh SET CARD_UUID     Runs the production jobs of jobs/SET/ORDER.txt one after another on one card of 118.
# A job that ends with a failed worker (3) is continued with the same command, at most twice: the program keeps every shard whose digest is right.
# A busy card (4) is waited for, 120 s at a time, at most a day; nothing is started beside another process.  Any other end stops the chain.
set -u
P=/home/thsxw/mtr_eval_118_20261212/prod_r1
E=/home/thsxw/mtr_eval_118_20261212
PY=/home/thsxw/cl820/cl823/venv/bin/python
PAUSE=120
SET=$1
CARD=$2
L=$P/log/$SET
ENVV="CUBLAS_WORKSPACE_CONFIG=:4096:8 CUDA_DEVICE_ORDER=PCI_BUS_ID PYTHONHASHSEED=20261006 PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True HOME=$E/home TMPDIR=$E/tmp XDG_CACHE_HOME=$E/cache MPLCONFIGDIR=$E/cache TORCH_HOME=$E/cache OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 WANDB_MODE=disabled PYTHONDONTWRITEBYTECODE=1"
cd "$P" || exit 2
while read -r JOB SHA CORE; do
  WAITS=0
  FAILS=0
  while :; do
    echo "$(date -Is) start $JOB waits $WAITS failures $FAILS"
    env $ENVV CUDA_VISIBLE_DEVICES=$CARD $PY -B -u tools/ledger_4090_r2.py supervise --job "jobs/$SET/$JOB.json" --job-sha256 "$SHA" >> "$L/$JOB.out" 2>> "$L/$JOB.err" < /dev/null
    RC=$?
    if [ $RC -eq 4 ] && [ $WAITS -lt 720 ]; then WAITS=$((WAITS+1)); sleep $PAUSE; continue; fi
    if [ $RC -eq 3 ] && [ $FAILS -lt 2 ]; then FAILS=$((FAILS+1)); sleep 10; continue; fi
    break
  done
  echo "$RC" > "$L/$JOB.rc"
  echo "$(date -Is) end $JOB rc $RC"
  if [ $RC -ne 0 ]; then echo "$(date -Is) CHAIN_STOPPED at $JOB"; exit 1; fi
done < "$P/jobs/$SET/ORDER.txt"
echo "$(date -Is) CHAIN_COMPLETE"
EOF_5
echo '92e586371b317c4368acac9fcdf7dc7be3305b91971b117e55e3adbb1c2444ee  tools/chain_prod.sh' | sha256sum -c
setsid nohup bash $P/tools/chain_prod.sh prod_s06_gpu1 $CARD > $P/log/prod_s06_gpu1/chain.log 2>&1 < /dev/null &
echo "CHAIN_PID $!"
sleep 100
cat $P/log/prod_s06_gpu1/chain.log
tail -n 4 $P/log/prod_s06_gpu1/*.out | cut -c1-500
tail -c 600 $P/log/prod_s06_gpu1/*.err
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
echo START_DONE
